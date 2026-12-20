"""Temporal and spatial holdouts. Run offline from 01-WH7618.zip."""
from pathlib import Path
from zipfile import ZipFile
from hashlib import sha256
import numpy as np, pandas as pd
from io import BytesIO
from collections import Counter
root=Path(__file__).resolve().parent
def inputs():
    f=root/'01-WH7618.zip'
    assert sha256(f.read_bytes()).hexdigest()=='9bd18343f17936af3aafe48777870a7e2f6c9e53467c0ec6f9a7fafb90311bd1'
    with ZipFile(f) as z:raw=z.read('01-WRN3-WH7618/crop_data.csv')
    assert sha256(raw).hexdigest()=='7cb8103b2fdbb34d33111afe2ea62d902dde202647a2e80a263609eb0aa83097'
    a=pd.read_csv(BytesIO(raw))
    r=a.rotation_factor_level
    v=a[r.isin(['Lc3','Ln3','LLc_Lc3','LLn_Ln3'])].copy()
    v['group']=np.where(v.rotation_factor_level.str.startswith('LL'),'converted','continuing')
    v['type']=np.where(v.rotation_factor_level.str.endswith('c3'),'clover','grass')
    v['fym']=v.previous_FYM_factor_level.str.lower()
    v['level']=v.N_factor_level.str[-1].astype(int)
    v['yield_t']=pd.to_numeric(v.grain_yield.replace('*',np.nan))
    assert len(v)==800 and v.year.min()==1978
    assert v.groupby('year').block.nunique().max()==1
    assert v.groupby(['group','year','type','level','fym']).size().eq(1).all()
    assert set(v.level)=={0,1,2,3}
    assert v.groupby('main_plot').fym.nunique().max()==1
    cols=['year','group','block','level','fym']
    mat=['N_factor_code','N_fertilizer_amount','number_of_N_applications','cultivar']
    w=v[v.type=='clover'].merge(v[v.type=='grass'],on=cols,suffixes=('_c','_g'),validate='1:1')
    w['reason']='ok'
    for k in mat:
        w.loc[w[k+'_c']!=w[k+'_g'],'reason']='different_'+k
    w.loc[w.yield_t_c.isna()|w.yield_t_g.isna(),'reason']='missing_yield'
    out=w[cols+['reason','main_plot_c','main_plot_g','plot_code_c','plot_code_g','yield_t_c','yield_t_g','note_id_c','note_id_g']+[m+t for m in mat for t in ['_c','_g']]].sort_values(cols).copy()
    out.to_csv(root/'pairs.csv',index=False)
    print('all paired cells',len(out),'missing or unmatched',Counter(out.reason))
    x=out[out.reason=='ok'].copy()
    x['gap']=x.yield_t_c-x.yield_t_g
    x['mid']=(x.yield_t_c+x.yield_t_g)/2
    return x
def fit_pair(whole,p):
    # Access predictors only. No test yield, midpoint or gap enters.
    a=whole[whole.block!=p.block]
    assert a.year.max()<=2000 and p.year>2000 and p.block not in a.block.unique()
    assert set(a.main_plot_c)|set(a.main_plot_g) == (set(a.main_plot_c)|set(a.main_plot_g))-{p.main_plot_c,p.main_plot_g}
    u=a[a.level==p.level]
    b=u[u.fym==p.fym]
    w=whole[(whole.level==p.level)&(whole.fym==p.fym)]
    h=w[w.block==p.block]
    result={'baseline':(b.mid.mean(),0.0),'candidate':(b.mid.mean(),b.gap.mean()),
            'rank_only':(u.mid.mean(),0.0),'rotation_rank':(u.mid.mean(),u.gap.mean()),
            'common_gap':(b.mid.mean(),a.gap.mean()),'same_rank_gap':(b.mid.mean(),u.gap.mean()),
            'all_baseline':(w.mid.mean(),0.),'all_candidate':(w.mid.mean(),w.gap.mean())}
    if p.group=='continuing':
        assert h.main_plot_c.eq(p.main_plot_c).all() and h.main_plot_g.eq(p.main_plot_g).all() and len(h)>0
        result['plot_mean']=(h.mid.mean(),h.gap.mean())
    return result
def predict(pairs):
    train=pairs.query("group=='continuing' and year<=2000")
    assert len(train)==184
    future=pairs.query("year>=2001")
    records=[]
    for p in future.itertuples():
        fits=fit_pair(train,p)
        d=dict(group=p.group,year=p.year,block=p.block,level=p.level,fym=p.fym,amount=p.N_fertilizer_amount_c,clover=p.yield_t_c,grass=p.yield_t_g,gap=p.gap)
        for name,(m,g) in fits.items():
            d[name+'_mid']=m;d[name+'_gap']=g
            d[name+'_error']=(abs(m+g/2-p.yield_t_c)+abs(m-g/2-p.yield_t_g))/2
            d[name+'_gaperr']=abs(g-p.gap)
            d[name+'_hit']=int(g*p.gap>1e-10)
            assert abs(d[name+'_error']-max(abs(p.mid-m),abs(p.gap-g)/2))<1e-12
        records.append(d)
    pred=pd.DataFrame(records)
    pred.to_csv(root/'predictions.csv',index=False)
    return pred
def slices(x):
    yield 'all',x
    yield 'without_2007_2015',x[~x.year.isin([2007,2015])]
    for k,t in x.groupby('level'): yield 'rank'+str(k),t
    for k,t in x.groupby('block'):
        yield 'block'+str(k),t
        yield 'omit'+str(k),x[x.block!=k]
def summaries(pred):
    rows=[]
    for group,z in pred.groupby('group'):
        for which,x in slices(z):
            a=x.groupby('year').mean(numeric_only=True)
            for r in ['baseline','candidate','rank_only','rotation_rank','common_gap','same_rank_gap','all_baseline','all_candidate','plot_mean']:
                if r=='plot_mean' and group=='converted':continue
                mae=a[r+'_error'].mean();cm=a[r+'_gaperr'].mean()
                rows.append(dict(group=group,subset=which,rule=r,years=len(a),pairs=len(x),mae=mae,
                      gain=100*(1-mae/a.baseline_error.mean()),win_years=int(sum(a[r+'_error']<a.baseline_error-1e-10)),
                      gap_mae=cm,gap_gain=100*(1-cm/a.baseline_gaperr.mean()),gap_win_years=int(sum(a[r+'_gaperr']<a.baseline_gaperr-1e-10)),same=int(x[r+'_hit'].sum()),positive=sum(x.gap>1e-10),negative=sum(x.gap< -1e-10),signed_gap=a.gap.mean(),pred_gap=a[r+'_gap'].mean()))
    q=pd.DataFrame(rows)
    q.to_csv(root/'scores.csv',index=False)
    print(q.query("subset=='all' or (rule=='candidate' and subset.str.startswith('rank'))",engine='python').round(3).to_string(index=False))
    print(q.query("rule=='candidate' and subset.str.startswith('omit')",engine='python').groupby('group').gain.agg(['min','max']))
    yr=pred.groupby(['group','year','block']).mean(numeric_only=True)
    yr.to_csv(root/'by_year.csv')
def intervention(x):
    a=x[x.level==0].merge(x[x.level==3],on=['year','group','block','fym'],suffixes=('_zero','_high'))
    a['shrink']=a.gap_zero-a.gap_high
    a['abs_shrink']=a.gap_zero.abs()-a.gap_high.abs()
    # Equivalent gap shrink = high-minus-zero response after grass minus that after clover.
    assert np.allclose(a.shrink,(a.yield_t_g_high-a.yield_t_g_zero)-(a.yield_t_c_high-a.yield_t_c_zero))
    old=a.query('year<=2000')
    rec=[]
    for r in a.query('year>2000').itertuples():
        h=old[(old.block!=r.block)&(old.fym==r.fym)]
        rec.append(dict(group=r.group,year=r.year,block=r.block,fym=r.fym,zero=r.gap_zero,high=r.gap_high,shrink=r.shrink,abs_shrink=r.abs_shrink,forecast=h.shrink.mean(),mae=abs(h.shrink.mean()-r.shrink),ref=abs(r.shrink)))
    r=pd.DataFrame(rec)
    r.to_csv(root/'matched_response.csv',index=False)
    data=[]
    for group,q in r.groupby('group'):
        for name,x in slices(q.assign(level=0)):
            if name=='rank0':continue
            m=x.groupby('year').mean(numeric_only=True)
            data.append(dict(group=group,subset=name,n_years=len(m),matched=len(x),low=m.zero.mean(),high=m.high.mean(),shrink=m.shrink.mean(),shrink_years=sum(m.shrink>1e-10),abs_shrink_years=sum(m.abs_shrink>1e-10),mae=m.mae.mean(),ref=m.ref.mean(),gain=100*(1-m.mae.mean()/m.ref.mean())))
    t=pd.DataFrame(data);t.to_csv(root/'responses.csv',index=False)
    print(t.query("subset in ['all','without_2007_2015']").round(3).to_string(index=False))
if __name__=='__main__':
    z=inputs();y=predict(z);summaries(y);intervention(z)
