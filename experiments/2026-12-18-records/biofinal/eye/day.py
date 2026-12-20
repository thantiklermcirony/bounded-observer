"""After-the-fact sensitivity. Freeze day-one marks for day two, also reverse."""
import numpy as np,pandas as pd,sys
from pathlib import Path
from analyse import out,folder,first,summarize,discrepancy,tasks

def build(file):
    w=np.load(file)
    d=pd.DataFrame({k:w[k]for k in ['unit','session','trial','step','prior','final']})
    groups=d.groupby(['session','trial','step'])
    assert len(groups)==770 and groups.unit.nunique().eq(10).all() and groups[['prior','final']].nunique().eq(1).all().all()
    sched=d[d.unit==d.unit.min()].drop(columns='unit').sort_values(['session','trial','step'])
    assert not np.array_equal(sched[sched.session==1].prior.values,sched[sched.session==2].prior.values)
    sched['previous']=sched.groupby(['session','trial']).prior.shift()
    sched.to_csv(out/'schedule.csv',index=False)
    sched.groupby(['session','final','prior']).agg(n=('step','size'),trial_mean=('trial','mean'),step_mean=('step','mean'),previous_n=('previous','count'),previous_mean=('previous','mean')).to_csv(out/'schedule_balance.csv')
    y=(np.where(w['validL'][:,None],w['diam_L'].astype(float),0)+np.where(w['validR'][:,None],w['diam_R'].astype(float),0))/np.maximum(1,w['validL'].astype(int)+w['validR'].astype(int))[:,None]
    rows=[]
    for unit in sorted(np.unique(w['unit'])):
        for target,starts in tasks.items():
            sign=1 if target==1 else -1
            for day in [1,2]:
                for s in starts:
                    idx=(w['validL']|w['validR'])&(w['unit']==unit)&(w['final']==target)&(w['session']==day)&(w['prior']==s)
                    if not np.any(idx):continue
                    pre,yb=summarize(sign*y[idx],20,5000 if target==1 else 2000)
                    rows.append([unit,target,day,s,idx.sum(),pre*sign,*(yb*sign)])
    pd.DataFrame(rows,columns=['unit','final','day','prior','trials','pre_mm']+[f'ms_{k*20+9}'for k in range(250)]).to_csv(out/'day_profiles.csv',index=False,float_format='%.17g')
def test():
    rows=[]
    data=pd.read_csv(out/'day_profiles.csv',float_precision='round_trip')
    ds=pd.read_csv(out/'durations.csv',float_precision='round_trip')
    for a in ds[ds.variant.isin(['session1','session2'])].itertuples():
        source=int(a.variant[-1])
        s=1 if a.final==1 else -1
        sub=data[(data.unit==a.unit)&(data.final==a.final)&(data.day!=source)]
        r=dict(unit=a.unit,final=a.final,source_day=source,train_ms=a.large_minus_small)
        rows.append(r)
        if a.status!='complete':r['status']='train_'+a.status;continue
        if len(sub)<3 or sub.trials.min()<2:r['status']='test_too_few';continue
        assert tuple(sub.prior)==tasks[a.final]
        z=s*sub.filter(regex='^ms_').dropna(axis=1).values
        marks=s*np.array([a.mark1_mm,a.mark2_mm,a.mark3_mm])
        if (s*sub.pre_mm).max()>=marks[0]:r['status']='test_baseline_beyond_mark';continue
        T=np.array([first(x,marks,20)for x in z])
        if not np.isfinite(T).all():r['status']='test_not_reached';continue
        gap=T[0,2]-T[0,0]-(T[2,2]-T[2,0]);prod=gap*a.large_minus_small
        r.update(status='complete',test_ms=gap,test_emin=discrepancy(T)[-1],agreement='tie'if prod==0 else 'same' if prod>0 else 'opposite')
    df=pd.DataFrame(rows);df.to_csv(out/'day_transfer.csv',index=False)
    print(df.groupby(['source_day','final','status']).size())
    print(df.groupby(['source_day','final','agreement']).size())
if __name__=='__main__':
    build(Path(sys.argv[1])if len(sys.argv)>1 else folder/'raw/transitions.npz')
    test()
