"""Offline recomputation checks independent of the study module."""
import os
for k in ['OPENBLAS_NUM_THREADS','MKL_NUM_THREADS','OMP_NUM_THREADS']: os.environ[k]='1'
from pathlib import Path
import hashlib
import numpy as np,pandas as pd
from scipy.linalg import cho_solve,cho_factor
from scipy.spatial import cKDTree
from scipy.signal import butter,filtfilt
for n in ['LOCK','EXTRA']:
    assert hashlib.sha256(Path(n+'.md').read_bytes()).hexdigest()==Path(n+'.sha256').read_text().split()[0]
sources=pd.read_csv('sources.csv')
sc=pd.read_csv('scores.csv')
ext=pd.read_csv('extra_scores.csv')
tim=pd.read_csv('timing.csv')
assert len(sources)==sources.sha256.nunique()==sources.derived_sha256.nunique()==30
assert len(sc)==660 and len(ext)==60 and len(tim)==30
assert tim.n_test.sum()==25937 and tim.n_train.sum()==22990
d=np.load('derived.npz',allow_pickle=False)
predictions=0;future=0;worst=0
for row in sources.itertuples():
    a=d[row.walk];assert hashlib.sha256(a.tobytes()).hexdigest()==row.derived_sha256
    T=a[:,1];F=a[:,2];t=a[:,0]
    assert np.isfinite(a).all() and np.all(np.diff(t)>=0)
    b=np.floor(t/100).astype(int)
    n=np.bincount(b,minlength=1800)[:1800]
    last=np.cumsum(n)-1
    def averages(v):
        ag=np.bincount(b,weights=v,minlength=1800)[:1800]/np.maximum(n,1)
        ag[n==0]=v[last[n==0]]
        return ag
    Y=averages(T);P=averages(F)
    q=Y[:100].mean()
    origins=np.array([j for j in [*range(120,890),*range(920,1790)] if n[j+1] and n[j+10]])
    m=np.sum(origins<900)
    assert m==tim.set_index('walk').loc[row.walk,'n_train']
    target=np.array([[Y[j+1],Y[j+10]] for j in origins])/q
    r=last[origins]
    assert np.all(t[r]<(origins+1)*100) and np.all(t[r+1]>=(origins+1)*100)
    for j in origins[m::150]:
        s=t<(j+1)*100
        x=T[s]
        assert x[-1]==T[last[j]] and x[-3]==T[last[j]-2]
        for i in range(j-19,j+1):
            h=x[(t[s]>=100*i)&(t[s]<100*(i+1))]
            assert np.isclose(h.mean() if len(h) else x[t[s]<100*(i+1)][-1],Y[i],rtol=1e-11)
        future+=1
    lag=max(range(3,9),key=lambda k:np.corrcoef(Y[:900-k],Y[k:900])[0,1])
    def norm(v):return (v-v[:m].mean(0))/v[:m].std(0).clip(1e-12)
    H=norm(np.array([Y[j-19:j+1][::-1] for j in origins]))
    sw=np.full(20,.25);sw[[0,1,lag-1]]=1;H*=sw
    V=norm(T[r]);D=norm(T[r]-T[r-2]);A=norm(P[origins])
    HV=np.column_stack((H,V));X=np.column_stack((HV,D))
    y=target[:m];u=y.mean(0)
    S=np.mean(np.sum(X[:m]**2,axis=1))
    check=sc.loc[(sc.walk==row.walk)&(sc['filter']=='released')&(sc.delay_bins==0)&(sc.clock=='ms')]
    for model,extra,Z in [('edge','base',X),('edge','front',np.column_stack((X,2*A))),
                           ('knn_H','base',H),('knn_H','last',HV),('knn_H','front',np.c_[H,A]),
                           ('knn_HV','front',np.c_[HV,A])]:
        if model=='edge':
            v=np.sum(Z**2,axis=1)
            K=np.exp(-(v[:,None]+v[:m][None,:]-2*Z@Z[:m].T)/(2*S))
            pred=u+K[m:]@cho_solve(cho_factor(K[:m]+np.eye(m)*.01),y-u)
        else:
            dist,ii=cKDTree(Z[:m]).query(Z[m:],k=11)
            assert np.min(dist[:,10]-dist[:,9])>1e-10
            pred=y[ii[:,:10]].mean(axis=1)
        truth=check.loc[(check.forecast==model)&(check.extra==extra),['mae_100ms','mae_1000ms']].to_numpy()[0]
        worst=max(worst,np.max(abs(100*abs(pred-target[m:]).mean(0)-truth)))
        predictions+=2
assert worst<1e-8
imp=np.zeros(3001);imp[1500]=1
h=filtfilt(*butter(1,9,fs=50),imp)
assert abs(h[1501:].sum()*100-tim.mean_future_mass_pct.mean())<1e-9
assert abs(h.sum()-1)<1e-12
print(f'Checked {len(sources)} source identifiers, {predictions} record-model-horizon MAEs, {future} prefix boundaries.')
print('Maximum independent MAE discrepancy',worst)
print('Deliberate two-way future endpoint coefficient mass',h[1501:].sum())
