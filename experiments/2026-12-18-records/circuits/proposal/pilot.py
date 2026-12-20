"""Randomised design and offline binary scoring only. No hardware commands.
One balanced block per job is the default design unit. See README.md before use.
"""
from itertools import product
import numpy as np,pandas as pd
from pathlib import Path
import sys
here=Path(__file__).resolve().parent
factors=['two_back','previous','target','read_previous','delay','extra_reset']
def design(blocks=12,seed=182612):
    cols=list(product([0,1],repeat=len(factors)))
    rng=np.random.default_rng(seed)
    a=pd.DataFrame([(b,i,*cols[j]) for b in range(blocks) for i,j in enumerate(rng.permutation(len(cols)))],columns=['block','slot',*factors])
    return a
def validate(d):
    if not set(['block','slot','repeat','previous_bit','target_bit','verified',*factors]).issubset(d.columns):raise ValueError('missing columns')
    if not (d.verified==1).all():raise ValueError('unverified order or timing')
    if not d.target_bit.isin([0,1]).all() or not d[factors].isin([0,1]).all().all():raise ValueError('nonbinary data')
    if d.duplicated(['block','repeat','slot']).any():raise ValueError('duplicate observation')
    if not d.loc[d.read_previous==1,'previous_bit'].isin([0,1]).all():raise ValueError('missing previous bit')
    if d.loc[d.read_previous==0,'previous_bit'].notna().any():raise ValueError('unexpected bit')
    if not (d.groupby(['block','repeat']).size()==64).all(): raise ValueError('incomplete pass')
    if d.duplicated(['block','repeat',*factors]).any():raise ValueError('unbalanced pass')
    expected=pd.read_csv(here/'design.csv')
    actual=d[['block','slot',*factors]].drop_duplicates().sort_values(['block','slot'])
    if actual.shape!=expected.shape or not np.array_equal(actual.values,expected.values):raise ValueError('wrong design')
    if d.groupby('block').repeat.nunique().nunique()!=1:raise ValueError('unequal repeats')
def score(d):
    validate(d)
    avg=d.groupby(['block',*factors]).target_bit.mean()
    cols=['block','target','read_previous','delay','extra_reset']
    gap=avg.unstack('previous')
    out=(gap[1]-gap[0]).groupby(level=cols).mean().rename('previous_shift').to_frame()
    gap=avg.unstack('two_back')
    out['two_back_shift']=(gap[1]-gap[0]).groupby(level=cols).mean()
    read=d[d.read_previous==1].groupby(['block',*factors,'previous_bit']).target_bit.agg(['mean','size']).unstack('previous_bit')
    m=read['mean'].reindex(columns=[0,1]);n=read['size'].reindex(columns=[0,1])
    # Do not pool over factors or fill in missing bit strata.
    return out.reset_index(),pd.DataFrame(dict(n0=n[0],n1=n[1],association=m[1]-m[0])).reset_index()
def test():
    # Constructed example, used only to verify the contrast code.
    a=design();r=100
    d=pd.concat([a.assign(repeat=i) for i in range(r)],ignore_index=True)
    d['verified']=1
    d['target_bit']=(d.repeat<20+40*d.target+5*d.previous+2*d.two_back).astype(int)
    d['previous_bit']=np.where(d.read_previous==1,(d.repeat%2).astype(float),np.nan)
    out,assoc=score(d)
    assert np.allclose(out.previous_shift,.05) and np.allclose(out.two_back_shift,.02)
    for wrong in [d.iloc[1:],d.assign(verified=0),d.assign(previous_bit=0),d.assign(target=0)]:
        try:score(wrong)
        except ValueError:continue
        raise AssertionError('invalid data passed')
    print('Synthetic contrast and input checks passed.')
if __name__=='__main__':
    if sys.argv[1:]==['design']:
        design().to_csv(here/'design.csv',index=False)
        test()
    else:
        data=pd.read_csv(sys.argv[1])
        out,association=score(data)
        out.to_csv('contrasts.csv',index=False);association.to_csv('associations.csv',index=False)
