"""Exact set logic for first hits on binned profiles under amplitude error. See AMPLITUDE.md."""
from pathlib import Path
import numpy as np,pandas as pd
out=Path(__file__).resolve().parent/'results'
def hitsets(Y,M,eps,above=False):
    before=np.maximum.accumulate(np.c_[np.full(len(Y),-np.inf),Y[:,:-1]],axis=1)
    accessible=M[None,:,None]-Y[:,None,:]<=eps
    u=before[:,None,:]-M[None,:,None]
    return accessible & ((u<=eps)if above else(u<eps))
def shared(H):
    n=H.shape[-1]
    ok=[(1<<n)-1]*n
    for a,b,c in H:
        pairs=[0]*n
        mask=sum(1<<int(k)for k in np.where(c)[0])
        for p in np.where(a)[0].tolist():
            q=mask>>p
            for j in np.where(b[p:])[0].tolist():
                pairs[j]|=q&(-1<<j)
        ok=[x&y for x,y in zip(ok,pairs)]
        if not any(ok):return None
    d2=next(j for j,v in enumerate(ok)if v)
    d3=(ok[d2]&-ok[d2]).bit_length()-1
    lags=np.array([0,d2,d3])
    return np.array([lags+np.flatnonzero(np.all(row[np.arange(3)[:,None],lags[:,None]+np.arange(n-d3)],axis=0))[0]for row in H])
def brute(H):
    n=H.shape[-1]
    possible=np.triu(np.ones((n,n),dtype=bool))
    for a,b,c in H:
        row=np.zeros((n,n),dtype=bool)
        for j in np.where(a)[0]:row[:n-j,:n-j]|=np.outer(b[j:],c[j:])
        possible &= row
    return np.any(possible)
def minimum(Y,M):
    assert np.all(np.diff(M)>0)
    grid=np.unique(np.r_[0,abs(Y[:,None,:]-M[None,:,None]).ravel()])
    l=-1;h=len(grid)-1
    while h>l+1:
        mid=(h+l)//2
        if shared(hitsets(Y,M,grid[mid],True)) is not None:h=mid
        else:l=mid
    if l>=0:assert not brute(hitsets(Y,M,grid[l],True))
    bound=grid[h];feas=shared(hitsets(Y,M,bound))is not None
    assert feas==brute(hitsets(Y,M,bound))
    e=bound+1e-6
    chosen=shared(hitsets(Y,M,e))
    assert chosen is not None and np.all(np.diff(chosen,axis=1)>=0) and not np.any(np.ptp(np.diff(chosen,axis=1),axis=0))
    W=Y-e
    for i,row in enumerate(chosen):
        for j,k in enumerate(row):W[i,k]=max(W[i,k],M[j])
    assert np.max(abs(W-Y))<=e+1e-12
    for row,idx in zip(W,chosen):
        assert all(np.flatnonzero(row>=mark)[0]==k for k,mark in zip(idx,M))
    return bound,feas,chosen
def read_cases():
    d=pd.read_csv(out/'durations.csv',float_precision='round_trip').query("variant=='main' and status=='complete'")
    y=pd.read_csv(out/'median_profiles.csv',float_precision='round_trip')
    for a in d.itertuples():
        rows=y[(y.unit==a.unit)&(y.final==a.final)]
        s=1 if a.final==1 else -1
        assert list(rows.prior)==([43,36,29]if s==1 else [1,8,15])
        Y=s*rows.filter(regex='^ms_').dropna(axis=1).values
        M=s*np.array([a.mark1_mm,a.mark2_mm,a.mark3_mm])
        yield a,Y,M
def run():
    outrows=[]
    for a,Y,M in read_cases():
        e,ok,chosen=minimum(Y,M)
        eps=[.005,.01,.02,.05,.10,.20]
        flags=[shared(hitsets(Y,M,v))is not None for v in eps]
        assert flags==[brute(hitsets(Y,M,v))for v in eps]
        outrows.append([a.unit,a.final,a.emin,e,ok,e/a.span_mm,*flags,*(chosen.ravel()*20+9)])
    r=pd.DataFrame(outrows,columns=['unit','final','e_time_ms','infimum_mm','attained','fraction_of_span']+[f'feasible_{e:.3f}mm'for e in eps]+[f'witness_{start}_{mark}'for start in ['large','mid','small']for mark in [1,2,3]])
    r.to_csv(out/'amplitude.csv',index=False)
    print(r.iloc[:,:6].round(5).to_string(index=False))
    print(r.groupby('final').infimum_mm.agg(['min','median','max']))
    print(r.groupby('final').sum().filter(regex='^feasible').to_string())
if __name__=='__main__':run()
