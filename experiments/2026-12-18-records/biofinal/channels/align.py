"""Exact finite test for translations of one decreasing profile on a shared sampling grid."""
import numpy as np
import pandas as pd
import json
from pathlib import Path
root=Path(__file__).resolve().parent
def prepare(x):
    n,r=x.shape
    # Max over comparisons with t_j-t_i = d.
    A=np.stack([(x[:,None,max(0,-d):min(r,r-d)]-x[None,:,max(0,d):min(r,r+d)]).max(2) for d in range(1-r,r)])
    A=np.maximum.accumulate(A,axis=0)
    return A
def weight(A,k):
    n=A.shape[1];r=(len(A)+1)//2
    mask=A>k
    D=mask.argmax(axis=0)+1-r
    D[~mask[-1]]=100000
    return D
def tight(A,k,kind):
    D=weight(A,k)
    if np.any(D.diagonal()<=0):return False
    if kind==0:return True
    if np.any(D+D.T<=0):return False
    if kind==1:return True
    # Strict difference constraints. No nonpositive simple cycle permitted.
    n=len(D)
    for j in range(n):
        D=np.minimum(D,D[:,[j]]+D[[j],:])
        if np.any(D.diagonal()<=0):return False
    return True
def optimum(A,k0,kind):
    left=k0-1;right=max(k0,int(A.max()))
    while right-left>1:
        k=(right+left)//2
        if tight(A,k,kind):right=k
        else:left=k
    assert tight(A,right,kind) and (right==0 or not tight(A,right-1,kind))
    return int(right)
def validate_at(x,w,proof=False):
    # Independent raw-sample constraints and constructive solution, integer arithmetic.
    n,r=x.shape; D=np.full((n,n),100000,dtype=np.int64)
    for t in range(r):
        valid=(x[:,t,None,None]-x[None,:,:]>w)
        pos=valid.argmax(2)
        D=np.minimum(D,np.where(valid.any(2),pos-t,100000))
    W=(n+1)*D-1
    cost=np.zeros(n,dtype=np.int64)
    parent=np.full(n,-1)
    for _ in range(n):
        C=cost[None,:]+W; new=C.min(1)
        ch=new<cost
        if not ch.any():
            # Verify an actual common curve at the translated sample times.
            t=cost[:,None]+(n+1)*np.arange(r)
            u,k=np.unique(t.ravel(),return_inverse=True)
            k=k.ravel()
            labels=np.full(len(u),100000000000,dtype=np.int64)
            np.minimum.at(labels,k,2*x.ravel()+w)
            labels=np.minimum.accumulate(labels)
            assert np.all(np.abs(labels[k]-2*x.ravel())<=w)
            return True,dict(ticks_per_bin=n+1,shift_ticks=cost.tolist())
        ix=np.where(ch)[0]
        parent[ix]=C[ix].argmin(1)
        cost=np.minimum(new,cost)
    # Synchronous predecessor links may lag, so use in-place Bellman-Ford for a short witness.
    for _ in range(n):
        end=None
        for j in range(n):
            cand=cost[j]+W[:,j]
            ix=np.where(cand<cost)[0]
            if len(ix):cost[ix]=cand[ix];parent[ix]=j;end=ix[0]
    assert end is not None
    for _ in range(n):end=parent[end]
    u=end;edges=[]
    while True:
        v=parent[u];d=D[u,v]
        T=next(t for t in range(max(0,-d),min(r,r-d)) if x[u,t]-x[v,t+d]>w)
        edges.append([int(u),int(v),int(T),int(T+d),int(x[u,T]-x[v,T+d])])
        u=v
        if u==end:break
    assert sum(b[3]-b[2] for b in edges)<=0 and all(b[4]>w for b in edges)
    return False,edges
def audit(x):
    A=prepare(x)
    mono=optimum(A,0,0); pair=optimum(A,mono,1); joint=optimum(A,pair,2)
    assert mono==max(0,int((x-np.minimum.accumulate(x,axis=1)).max()))
    fit,shifts=validate_at(x,joint)
    assert fit
    fail=[]
    if joint:
        fit,fail=validate_at(x,joint-1)
        assert not fit
    return (mono,pair,joint),dict(lower=fail,upper=shifts)
def run():
    d=pd.read_csv(root/'currents.csv')
    allrows=[];proofs={}
    for key,g in d.groupby('cell'):
        for p in [0,1,2,3,4]:
            b=g if p==0 else g[g.protocol==p]
            for first in [5,10,30]:
                x=b[[f'y{k}' for k in range(first,200,5)]].values.astype('int64')
                (w0,w1,w2),cert=audit(x)
                r=np.ptp(x)
                allrows.append(dict(cell=key,protocol=p,first_ms=first,n=len(b),mono_pA=w0/2000,pair_pA=w1/2000,joint_pA=w2/2000,
                     excess_pA=(w2-w0)/2000,penalty_pA=(w2-w1)/2000,span_pA=r/1000,relative=50*w2/r,cycle=len(cert['lower'])))
                proofs[f'{key}/{p}/{first}']=cert
    df=pd.DataFrame(allrows);df.to_csv(root/'scores.csv',index=False)
    (root/'certificates.json').write_text(json.dumps(proofs,separators=(',',':'))+'\n')
    print(df.query('protocol==0 and first_ms==10').round(4).to_string(index=False))
    print(df.groupby(['protocol','first_ms'])[['mono_pA','pair_pA','joint_pA','excess_pA','penalty_pA','relative']].median().round(4))
if __name__=='__main__':run()
