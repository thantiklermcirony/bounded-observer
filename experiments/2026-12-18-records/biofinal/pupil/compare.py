from pathlib import Path
import pandas as pd,numpy as np
from itertools import product
root=Path(__file__).resolve().parent
archive=np.load(root/'medians.npz')
v,t=archive['v'],archive['t']
idx=pd.read_csv(root/'index.csv')
assert len(idx)==len(v)
units=sorted(idx.unit.unique())
lookup={(r.unit,r.session,r.prior,r.final):v[i] for i,r in idx.iterrows() if r.n>=3}
base={(r.unit,r.session,r.prior):r.base for _,r in pd.read_csv(root/'baselines.csv').iterrows() if r.n>=3}
def start(x):return np.median(x[(t>=-200)&(t<0)])
def end(x):return np.median(x[(t>=4500)&(t<=5100)])
def cross(x,y,d):
    diff=(x-y)*d
    eligible=np.flatnonzero((t[1:]>=100)&(diff[:-1]<0)&(diff[1:]>=0))
    if not len(eligible):return np.nan
    k=eligible[0];return t[k]-(t[k+1]-t[k])*diff[k]/(diff[k+1]-diff[k])
def rate(u,a,b,p):
    x=lookup.get((u,1,a,b))
    if x is None:return np.nan
    y,z=start(x),end(x)
    d=np.sign(a-b)
    if (z-y)*d<=0:return np.nan
    c1=cross(x,y+p*(z-y),d);c2=cross(x,y+(1+p)*.5*(z-y),d)
    if c2>c1:return np.log(2)/(c2-c1)
    return np.nan
def arrival(u,a,b,m):
    x=lookup.get((u,2,a,b))
    if x is None or not np.isfinite(m):return np.nan
    d=np.sign(a-b)
    if (m-start(x))*d<=0:return np.nan
    return cross(x,m,d)
def evaluate():
    rows=[];allrates=[]
    for u,p in product(units,[.5,.25]):
        R={}
        for a in [8,15,22,29,36]:
            r=[rate(u,a+d,a,p) for d in [-7,7]]
            R[a]=float(np.nanmedian(r)) if np.isfinite(r).any() else np.nan
            allrates.append((u,p,a,*r,R[a]))
        for final,frac in product([43,1],[.5,1/3,2/3]):
            A=[8,15,22] if final==43 else [36,29,22]
            r=np.array([R[a] for a in A])
            B,T=[base.get((u,2,a),np.nan) for a in (22,final)]
            mark=(1-frac)*B+frac*T if (B-T)*(final-22)>0 else np.nan
            h,j=[arrival(u,a,final,mark) for a in [A[0],22]]
            preds={}
            for log in (False,True):
                dist=np.abs(np.log(A)-np.log(final)) if log else abs(np.array(A)-final)
                w=-np.diff(np.log(dist))
                lbl='log' if log else 'linear'
                preds[lbl]=float(np.sum(.5*(1/r[1:]+1/r[:-1])*w))
                preds[lbl+'_flat']=float(w.sum()/np.median(r)) if np.isfinite(r).all() else np.nan
            rows.append(dict(unit=u,final=final,p=p,mark_fraction=frac,b22=B,bfinal=T,mark=mark,far=h,near=j,delay=h-j,**preds))
    pd.DataFrame(allrates,columns=['unit','p','level','from_lower','from_higher','rate_per_ms']).to_csv(root/'training_rates.csv',index=False)
    df=pd.DataFrame(rows);df.to_csv(root/'timings.csv',index=False)
    print(df[(df.mark_fraction==.5)&(df.p==.5)][['unit','final','far','near','delay','linear','linear_flat','log']].round(1).to_string(index=False))
    scores=[]
    for (p,m,f),g in df.groupby(['p','mark_fraction','final']):
        a=g.dropna(subset=['delay','linear']).copy()
        a['zero']=0
        for k in ['zero','linear','linear_flat','log','log_flat']:
            e=abs(a[k]-a.delay)
            scores.append(dict(p=p,mark=m,final=f,predictor=k,available=g.delay.count(),eligible=len(a),positive=int((a.delay>0).sum()),mae=e.mean(),medae=e.median(),wins0=int((e<a.delay.abs()).sum()),obs=a.delay.median(),pred=a[k].median()))
    s=pd.DataFrame(scores);s.to_csv(root/'scores.csv',index=False)
    print(s[(s.mark==.5)&(s.p==.5)].round(3).to_string(index=False))
if __name__=='__main__':evaluate()
