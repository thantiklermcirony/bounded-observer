"""Timing, terminal-sample rivals and spatial gains in released CAPPIMU walking streams."""
import os
for name in ['OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS']: os.environ[name]='1'
from pathlib import Path
import hashlib
import numpy as np
from scipy import signal,linalg
from scipy.spatial.distance import cdist
import pandas as pd
B,A=signal.butter(1,9,fs=50)
decay=-A[1]
impulse_future=(1-B[0])/2
def forecast(X,f,y,w,knn=False):
    m=len(y)
    # Distances shared by baseline, front and left/right comparisons.
    dist=cdist(X,X[:m],metric='sqeuclidean')
    S=np.square(X[:m]).sum()/m
    u=y.mean(axis=0)
    results={}
    for extra,feature in {'base':None,**f}.items():
        d=dist if feature is None else dist+(feature[:,None]-feature[None,:m])**2
        if knn:
            nn=np.argsort(d[m:],axis=1,kind='stable')[:,:10]
            pred=y[nn].mean(1)
        else:
            k=np.exp(-d/(2*S))
            coef=linalg.solve(k[:m]+.01*np.eye(m),y-u,assume_a='pos')
            pred=u+k[m:]@coef
        results[extra]=100*np.mean(abs(w-pred),axis=0)
    return results
def block(x,end):
    sums=np.cumsum(np.vstack([np.zeros((1,x.shape[1])),x]),axis=0)
    counts=np.diff(end)
    return np.where(counts[:,None]>0,np.diff(sums[end],axis=0)/counts.clip(1)[:,None],x[end[1:]-1])
def score(walk,a,rows,checks):
    t=a[:,0];x=a[:,1:]
    v=signal.lfilter(B,A,x,axis=0,zi=signal.lfilter_zi(B,A)[:,None]*x[0])[0]
    z=signal.filtfilt(B,A,x,axis=0)
    for clock,end in [('ms',np.searchsorted(t,100*np.arange(1801))),('5frames',np.arange(1801)*5)]:
        assert end[1]>0
        idx=end[1:]-1
        counts=np.diff(end)
        T=block(x,end)[:,0]
        scale=T[:100].mean()
        half=T[:900]
        p=max(range(3,9),key=lambda k:np.corrcoef(half[k:],half[:-k])[0,1])
        weight=np.full(20,.25);weight[[0,1,p-1]]=1
        def usable(i):return i[(counts[i+1]>0)&(counts[i+10]>0)]
        train,test=usable(np.arange(120,890)),usable(np.arange(920,1790))
        orig=np.r_[train,test]
        truth=T[orig[:,None]+np.array([1,10])]/scale
        m=len(train)
        assert m>50 and len(test)>100 and train[-1]+10<test[0]-20
        assert np.all(t[idx[test]]<(test+1)*100) if clock=='ms' else True
        def std(q):
            return (q-q[:m].mean(0))/q[:m].std(0).clip(1e-12)
        if clock=='ms':
            tau=t[:end[-1]];dt=np.diff(tau)
            delay=100*(test+1)-t[idx[test]]
            nominal=t[4:9000:5]-100*np.arange(1,1801)
            # Infinite hold after the endpoint yields (forward + raw)/2 for this filter.
            forward=signal.lfilter(B,A,x,axis=0,zi=signal.lfilter_zi(B,A)[:,None]*x[0])[0]
            # Use the same left pad as scipy filtfilt for the analytic hold.
            pre=2*x[:1]-x[6:0:-1]
            fw=signal.lfilter(B,A,np.r_[pre,x],axis=0,zi=signal.lfilter_zi(B,A)[:,None]*pre[0])[0][6:]
            counter=(fw+x)/2
            delta=z[idx[test],0]-counter[idx[test],0]
            for i in idx[test[::170]]:
                alt=x[:i+1,0].tolist()+[x[i,0]]*100
                assert abs(signal.filtfilt(B,A,alt)[i]-counter[i,0])<1e-10
                assert abs(signal.lfilter(B,A,alt,zi=signal.lfilter_zi(B,A)*alt[0])[0][i]-forward[i,0])<1e-10
            checks.append(dict(walk=walk,frames=len(tau),tied=int(sum(dt==0)),empty=int(sum(counts==0)),
                       median_ms=np.median(dt),max_gap_ms=dt.max(),n_train=m,n_test=len(test),lag=p,
                       last_age_ms=np.median(delay),p95_age_ms=np.quantile(delay,.95),
                       p95_absolute_nominal_error_ms=np.quantile(abs(nominal),.95),
                       after_boundary=int(sum(nominal>=0)),after_next_boundary=int(sum(nominal>=100)),
                       mean_endpoint_change=100*np.mean(abs(delta))/scale,
                       mean_future_mass_pct=100*impulse_future,
                       held_mass_pct=100*impulse_future*(decay**counts[test]).mean(),zero_embargo_frames=sum(counts[test]==0)))
        def evaluate(name,design,f,knn=False):
            for ext,mae in forecast(design,f,truth[:m],truth[m:],knn).items():
                rows.append(dict(walk=walk,clock=clock,filter=method,delay_bins=gap,
                                 forecast=name,extra=ext,mae_100ms=mae[0],mae_1000ms=mae[1]))
        for method,r in [('released',x),('forward',v),('two_way',z)]:
            if clock!='ms' and method!='released':continue
            data=block(r,end)
            for gap in ([0,1] if clock=='ms' else [0]):
                q=orig-gap;at=idx[q]
                assert np.all(at>=99) and np.all(at<end[orig+1])
                H=weight*std(data[q[:,None]-np.arange(20),0])
                V=std(r[at,0]);D=std(r[at,0]-r[at-2,0]);F=std(data[q,1]);L=std(data[q,2])
                primary=clock=='ms' and method=='released' and gap==0
                evaluate('edge',np.c_[H,V,D],{'front':2*F,**({'side':2*L} if primary else {})})
                if primary:
                    evaluate('knn_H',H,{'front':F,'last':V},True)
                    evaluate('knn_HV',np.c_[H,V],{'front':F},True)
                    raw=std(r[at[:,None]-np.arange(100),0])*np.repeat(weight,5)/np.sqrt(5)
                    evaluate('full',raw,{'front':2*F})
def summarize(frame):
    results=[]
    idx=np.random.default_rng(18120).integers(0,30,(10000,30))
    for keys,d in frame.groupby(['clock','filter','delay_bins','forecast'],sort=False):
        for h in [100,1000]:
            e=d.pivot(index='walk',columns='extra',values='mae_%dms'%h)
            assert len(e)==30 and not e.isna().any().any()
            for ref,alt in [('base',s) for s in e if s!='base']+([('front','last')] if 'last' in e else []):
                a=e[ref].to_numpy();b=e[alt].to_numpy()
                level=97.5 if keys==('ms','released',0,'edge') and alt=='front' else 95.
                lower=(100-level)/200
                lo,hi=np.quantile(100*(1-b[idx].mean(1)/a[idx].mean(1)),[lower,1-lower])
                results.append([*keys,h,ref,alt,a.mean(),b.mean(),100*(1-b.mean()/a.mean()),
                                int(sum(b<a)),level,lo,hi])
    return pd.DataFrame(results,columns='clock filter delay_bins model horizon_ms reference addition errors_ref errors_new gain_pct wins interval_pct low high'.split())
def main():
    assert hashlib.sha256(Path('LOCK.md').read_bytes()).hexdigest()==Path('LOCK.sha256').read_text().split()[0]
    records=[];checks=[]
    with np.load('derived.npz',allow_pickle=False) as d:
        for item in pd.read_csv('sources.csv').itertuples():
            a=d[item.walk]
            assert hashlib.sha256(a.tobytes()).hexdigest()==item.derived_sha256
            score(item.walk,a,records,checks)
    df=pd.DataFrame(records)
    df.to_csv('scores.csv',index=False)
    pd.DataFrame(checks).to_csv('timing.csv',index=False)
    out=summarize(df)
    out.to_csv('comparisons.csv',index=False)
    print(out.round(3).to_string(index=False))
if __name__=='__main__':main()
