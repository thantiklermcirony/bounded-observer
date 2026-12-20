"""Recreate all cohort counts from pinned public files. GPL-3.0-only."""
from pathlib import Path
import pandas as pd, numpy as np, json, warnings, hashlib
from urllib.request import urlopen
import rdata
BASE=Path(__file__).resolve().parent
RAW=BASE/'raw';RAW.mkdir(exist_ok=True)
def source(k):
    url,digest=json.loads((BASE/'sources.json').read_text())[k]
    f=RAW/k
    data=f.read_bytes() if f.exists() else urlopen(url,timeout=90).read()
    assert hashlib.sha256(data).hexdigest()==digest
    if not f.exists():f.write_bytes(data)
    return f
def aggregate(k,d,loc,interval):
    t=pd.DataFrame(dict(location=loc,interval=np.asarray(interval,dtype=int),one=d.one.astype(int),outcome=d.outcome.astype(int)))
    t['wins1']=t.one*t.outcome
    r=t.groupby(['location','interval']).agg(n=('one','size'),n1=('one','sum'),y=('outcome','sum'),y1=('wins1','sum')).reset_index()
    assert r.n.sum()==len(d)
    r.insert(0,'dataset',k)
    return r
def forest():
    def read(i):
        with warnings.catch_warnings():
            warnings.filterwarnings('ignore',message='Missing constructor for R class.*')
            f=next(iter(rdata.read_rda(source(f'luquillo_tree{i}_random.rda')).values()))
        assert f.treeID.is_unique and f.shape==(1000,19)
        return f.set_index('treeID')
    x=read(5);y=read(6)
    assert set(x.index)==set(y.index)
    print('Luquillo baseline stage',x.status.value_counts().to_dict())
    z=x[x.status.eq('A')&x.dbh.notna()&x.gx.notna()&x.gy.notna()].copy()
    print('Luquillo complete baseline',len(z))
    z['next']=y.status.reindex(z.index)
    z=z[z.next.isin(['A','D'])].copy()
    z['outcome']=z.next=='A';z['one']=z.dbh<100
    return [aggregate(tag,z,(z.gx//w).astype(int).astype(str)+'_'+(z.gy//w).astype(int).astype(str),5) for tag,w in [('Luquillo',100),('Luquillo50',50)]]
def portal():
    s=pd.read_csv(source('Portal_rodent_species.csv'),keep_default_na=False)
    targets=s[(s.rodent==1)&(s.censustarget==1)].speciescode
    m=pd.read_csv(source('Portal_rodent_trapping.csv'))
    m['d']=pd.to_datetime(m[['year','month','day']],errors='coerce')
    eligible={}
    for p,h in m[m.period.gt(0)&m.year.between(2001,2024)].groupby('period'):
        if len(h)==24 and h['plot'].nunique()==24 and h.qcflag.eq(1).all() and h.sampled.eq(1).all() and h.effort.ge(45).all() and h.d.notna().all():
            eligible[p]=h.d.median()
    baselines={p for p in eligible if p%2==0 and p+1 in eligible and 20<=(eligible[p+1]-eligible[p])/pd.Timedelta('1 day')<=40}
    raw=pd.read_csv(source('Portal_rodent.csv'),dtype=str,keep_default_na=False)
    for k in ['plot','period','recordID','year','note1']:
        raw[k]=pd.to_numeric(raw[k],errors='coerce')
    allow=(raw.pit_tag=='TRUE')&raw.id.ne('')&raw.species.isin(targets)&raw.period.gt(0)&raw['plot'].isin(range(1,25))&~raw.note1.isin([2,4,5,7,8,9,11,13,15])
    normal=raw[allow].copy()
    normal['one']=normal.period.eq(normal.groupby('id').period.transform('min'))
    starts=normal[normal.period.isin(baselines)].sort_values(['period','recordID']).drop_duplicates('id').copy()
    assert starts.id.is_unique
    after=set(zip(normal.id,normal.period))
    starts['outcome']=[(uid,p+1) in after for uid,p in zip(starts.id,starts.period)]
    print('Portal eligible baseline sessions',len(baselines),'first eligible per tag',len(starts),'first year',starts.year.min(),'last year',starts.year.max())
    effort=pd.DataFrame([dict(period=p,baseline=eligible[p],followup=eligible[p+1],n=int(starts.period.eq(p).sum())) for p in sorted(baselines)])
    effort.to_csv(BASE/'effort.csv',index=False)
    # Exploratory checks. These were added after viewing annual scores.
    design=pd.read_csv(source('Portal_plots.csv')).query('2001<=year<=2024')
    by=design.groupby('plot').treatment
    stable=by.apply(lambda s: len(s)==288 and s.eq('control').all())
    removal=by.apply(lambda s: len(s)==288 and s.eq('removal').all())
    design=design.set_index(['plot','year','month']).treatment.to_dict()
    e=m.set_index(['period','plot']).d.to_dict()
    def is_control(p,k):
        t=e[p,k]
        return design[k,t.year,t.month]=='control'
    retained=starts[~starts['plot'].isin(removal[removal].index)]
    clean=starts[starts['plot'].isin(stable[stable].index)]
    control=starts[[is_control(p,k) and is_control(p+1,k) for p,k in zip(starts.period,starts['plot'])]]
    return [aggregate(key,frame,frame['plot'].astype(int),frame.year) for key,frame in [('NoConstantRemoval',retained),('AlwaysControl',clean),('PeriodControl',control)]]+[aggregate('Portal',starts,starts['plot'].astype(int),starts.year),aggregate('PortalSession',starts,starts['plot'].astype(int),starts.period)]
if __name__=='__main__':
    d=pd.concat(forest()+portal(),ignore_index=True)
    d.to_csv(BASE/'counts.csv',index=False)
    print(d.groupby('dataset').agg(dict(location='nunique',interval='count',n='sum',n1='sum')))
