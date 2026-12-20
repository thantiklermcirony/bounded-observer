"""Separate historical checks at Broadbalk and Hoosfield. See EXTENSION.md."""
from pathlib import Path
import csv, hashlib
import numpy as np,pandas as pd
root=Path(__file__).resolve().parent
def broadbalk():
    p=root/'broadbalk.wheat.txt'
    assert hashlib.sha256(p.read_bytes()).hexdigest()=='7995a88a01b43201e9eac691f1c5a07718c5396ba2894710d56b418b3246651d'
    raw=pd.read_csv(p,sep='\t')
    d=raw[raw['plot'].isin(['P05','P10','P17','P18'])].copy()
    assert not d.isna().any().any() and len(d)==296
    d['N']=((d['plot']=='P10')|((d['plot']=='P17')&(d.year%2==0))|((d['plot']=='P18')&(d.year%2==1))).astype(int)
    d['alt']=d['plot'].isin(['P17','P18']).astype(int)
    d=d.sort_values(['year','N','alt'])
    assert d.groupby(['year','N','alt']).size().eq(1).all()
    fit=d[d.year<=1888];check=d[d.year>1888].copy()
    # Reference strip 5. Current recipe and three strip indicators are identified
    # because strips 17 and 18 switch during training. A full strip by current
    # interaction would be redundant with a historical mean per observed cell.
    def design(v):
        return np.column_stack([np.ones(len(v)),v.N,*[v['plot'].eq(k) for k in ['P10','P17','P18']]])
    A=design(fit);B=design(check)
    assert np.linalg.matrix_rank(A)==5
    records=[];d1=[];d2=[]
    for target in ['grain','straw']:
        x=check[['year','plot','N','alt',target]].copy()
        x['current']=x.N.map(fit.groupby('N')[target].mean())
        x['history']=[fit.groupby(['N','alt'])[target].mean().loc[k] for k in zip(x.N,x.alt)]
        x['plot_only']=x['plot'].map(fit.groupby('plot')[target].mean())
        x['plot_current']=B@np.linalg.lstsq(A,fit[target].values,rcond=None)[0]
        x['target']=target
        d1.append(x.rename(columns={target:'actual'}))
        for name in ['current','history','plot_only','plot_current']:
            loss=abs(x[name]-x[target]).groupby(x.year).mean()
            ref=abs(x.current-x[target]).groupby(x.year).mean()
            records.append([target,'yield',name,len(loss),loss.mean(),ref.mean(),100*(1-loss.mean()/ref.mean()),sum(loss+1e-10<ref)])
        wide=d.pivot(index=['year','N'],columns='alt',values=target)
        gap=(wide[1]-wide[0]).rename('actual').reset_index()
        gap['last']=gap.groupby('N').actual.shift()
        g=gap[gap.year>1888].copy()
        g['history']=g.N.map(gap[gap.year<=1888].groupby('N').actual.mean())
        g['zero']=0.0
        g['target']=target
        d2.append(g)
        for name in ['zero','history','last']:
            loss=abs(g[name]-g.actual).groupby(g.year).mean()
            ref=abs(g.actual).groupby(g.year).mean()
            records.append([target,'gap',name,len(loss),loss.mean(),ref.mean(),100*(1-loss.mean()/ref.mean()),sum(loss+1e-10<ref)])
    r=pd.DataFrame(records,columns='target task rule years mae reference gain year_wins'.split())
    r.to_csv(root/'broadbalk_results.csv',index=False)
    pd.concat(d1).to_csv(root/'broadbalk_yields.csv',index=False)
    pd.concat(d2).to_csv(root/'broadbalk_gaps.csv',index=False)
    print(r.round(4).to_string(index=False))
    print(pd.concat(d2).groupby(['target','N']).agg(observed=('actual','mean'),fitted=('history','mean'),positive=('actual',lambda x:sum(x>1e-9))).round(3))
def hoosfield():
    p=root/'01-HB-YieldsJune2017.csv'
    assert hashlib.sha256(p.read_bytes()).hexdigest()=='fbabf6d029595a897677d25640b8ebfd3cbaeb8c86d1c62b331a641d88f3223d'
    with p.open(encoding='latin1') as f:r=list(csv.reader(f))
    a=[]
    for row in r[7:23]:
        start,end=map(int,row[1].split('-'))
        if end<100:
            end+=100*(start//100)
            if end<start:end+=100
        assert 0<end-start<=9
        a.append((row[1],start,end,(start+end)/2,float(row[2]),float(row[5])))
    d=pd.DataFrame(a,columns='period start end mid reference former'.split())
    d['gap']=d.former-d.reference
    assert len(d)==16 and d.start.min()==1872 and d.end.max()==2015
    d.to_csv(root/'hoosfield_periods.csv',index=False)
    checks=[];est=[]
    for stop,last in [(1911,1961),(1961,2015)]:
        train=d[d.end<=stop];test=d[(d.start>stop)&(d.end<=last)].copy()
        test['zero']=0.0;test['mean']=train.gap.mean();test['last_gap']=train.gap.iloc[-1]
        test['trend']=np.polyval(np.polyfit(train.mid,train.gap,1),test.mid)
        est.append(test.assign(cutoff=stop))
        for name in ['zero','mean','last_gap','trend']:
            loss=abs(test[name]-test.gap)
            ref=abs(test.gap)
            checks.append([stop,last,len(test),name,loss.mean(),ref.mean(),100*(1-loss.mean()/ref.mean()),sum(loss+1e-10<ref)])
    pd.concat(est).to_csv(root/'hoosfield_predictions.csv',index=False)
    t=pd.DataFrame(checks,columns='train_through test_through periods rule mae reference gain wins'.split())
    t.to_csv(root/'hoosfield_results.csv',index=False)
    print(t.round(4).to_string(index=False))
if __name__=='__main__':
    broadbalk();hoosfield()
