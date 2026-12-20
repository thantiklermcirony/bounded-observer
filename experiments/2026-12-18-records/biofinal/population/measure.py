"""Spatial holdouts and nested attenuation, from cohort counts. GPL-3.0-only."""
from pathlib import Path
import pandas as pd, numpy as np
ROOT=Path(__file__).resolve().parent
arrays=['n','n1','y','y1']
def rates(a):
    n,n1,y,y1=a
    if n1==0 or n1==n:raise ValueError('Training lacks group')
    return y/n,y1/n1,(y-y1)/(n-n1)
def moments(t,v):
    n,k,y,x=t.T;p,a,b=v
    q=k/n;z=y/n;r=x/n
    u=a-p;w=b-p
    h=q*u+(1-q)*w
    return np.array([u*(r-q*p)+w*(z-r-(1-q)*p),q*u*u+(1-q)*w*w,(z-p)*h,h*h])
def fit_nested(sums,tables,excluded):
    totals=sums.sum(0)-sums[excluded]
    stats=np.zeros(4)
    for j in range(len(sums)):
        if j==excluded or not len(tables[j]):continue
        fit=rates(totals-sums[j])
        stats+=moments(tables[j],fit).mean(1)
    def bounded(a,b):return min(1,max(0,a/b)) if b>1e-24 else 0.
    return bounded(*stats[:2]),bounded(*stats[2:])
def run_one(d,tag,future=False):
    groups=sorted(d.location.unique())
    train=d[d.interval<2014] if future else d
    test=d[d.interval>=2014] if future else d
    tables=[train[train.location.eq(g)][arrays].to_numpy(float) for g in groups]
    sums=np.array([t.sum(0) for t in tables])
    outs=[]; params=[]
    for i,c in enumerate(groups):
        z=test[test.location.eq(c)].copy()
        if not len(z):continue
        row=sums.sum(0)-sums[i]
        fit=rates(row)
        ai,ac=fit_nested(sums,tables,i)
        p,a,b=fit
        params.append(dict(dataset=tag,location=c,train_n=int(row[0]),p=p,a=a,b=b,lambda_i=ai,lambda_c=ac))
        n,k,y,x=z[arrays].to_numpy(float).T
        q=k/n;r=y/n
        uno,dos,tres,cuatro=moments(z[arrays].to_numpy(float),fit)
        for name,lam in [('common',0.),('stage',1.),('tuned_individual',ai),('tuned_cohort',ac)]:
            prediction=p+lam*((a-b)*q+b-p)
            first=p+lam*(a-p);other=p+lam*(b-p)
            loss1=(x*(1-first)**2+(k-x)*first**2+(y-x)*(1-other)**2+(n-k-y+x)*other**2)/n
            lossn=(prediction-r)**2
            gain1=2*lam*uno-lam*lam*dos;gainn=2*lam*tres-lam*lam*cuatro
            assert np.max(np.abs(loss1+gain1-(r*(1-p)**2+(1-r)*p**2)))<1e-12
            assert np.max(np.abs(lossn+gainn-(p-r)**2))<1e-12
            out=z.assign(dataset=tag,method=name,attenuation=lam,p=p,a=first,b=other,pred=prediction,obs=r,individual_loss=loss1,cohort_loss=lossn,individual_gain=gain1,cohort_gain=gainn,cohort_ae=abs(prediction-r))
            outs.append(out)
    return pd.concat(outs,ignore_index=True),params

def reversal(gi,gc):
    def sign(x):return '+' if x>1e-14 else ('-' if x< -1e-14 else '0')
    return [sign(a)+sign(b) for a,b in zip(gi,gc)]
def main():
    d=pd.read_csv(ROOT/'counts.csv',dtype={'location':str})
    assert d.n.gt(0).all() and d.n1.between(0,d.n).all() and d.y1.between(0,d.n1).all() and (d.y-d.y1).between(0,d.n-d.n1).all()
    out=[];pars=[]
    for tag,g in d.groupby('dataset'):
        z,p=run_one(g,tag);out.append(z);pars.extend(p)
        if tag=='Portal':
            z,p=run_one(g,'PortalFuture',True);out.append(z);pars.extend(p)
    z=pd.concat(out,ignore_index=True)
    z['signs']=reversal(z.individual_gain,z.cohort_gain)
    z.to_csv(ROOT/'predictions.csv',index=False)
    params=pd.DataFrame(pars);params.to_csv(ROOT/'parameters.csv',index=False)
    cols=['individual_loss','cohort_loss','individual_gain','cohort_gain','cohort_ae','attenuation']
    sites=z.groupby(['dataset','method','location'])[cols].mean().reset_index()
    sites.to_csv(ROOT/'sites.csv',index=False)
    summary=[];sgn=[]
    for (tag,method),g in z.groupby(['dataset','method']):
        t=sites[(sites.dataset==tag)&(sites.method==method)]
        s=t[cols].mean()
        base=sites[(sites.dataset==tag)&(sites.method=='common')][cols].mean()
        summary.append(dict(dataset=tag,method=method,n=g.n.sum(),cells=len(g),sites=len(t),individual=s.individual_loss,cohort=s.cohort_loss,mae=s.cohort_ae,individual_pct=100*(1-s.individual_loss/base.individual_loss),cohort_pct=100*(1-s.cohort_loss/base.cohort_loss),mae_pct=100*(1-s.cohort_ae/base.cohort_ae),mean_lambda=s.attenuation,iwins=sum(t.individual_gain>1e-14),cwins=sum(t.cohort_gain>1e-14)))
        if method!='stage':continue
        for name,u in [('all',g),('atleast2',g[g.n>=2]),('mixed',g[(g.n1>0)&(g.n1<g.n)])]:
            counts=u.signs.value_counts()
            sgn.append(dict(dataset=tag,coverage=name,n=len(u),**{a+b:int(counts.get(a+b,0)) for a in '+-0' for b in '+-0'}))
    summary=pd.DataFrame(summary)
    summary.to_csv(ROOT/'scores.csv',index=False)
    sgn=pd.DataFrame(sgn);sgn.to_csv(ROOT/'signs.csv',index=False)
    print(summary.round(5).to_string(index=False))
    print(sgn.to_string(index=False))
if __name__=='__main__':main()
