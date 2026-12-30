"""Exact basis sums in floating point, comparison step only, no localization claim."""
import numpy as np
from math import exp
rng=np.random.default_rng(426)

def compare(m,K,active):
    n=2*m+1
    s=((np.arange(2**n)[:,None] >> np.arange(n)) & 1)
    nreg=n if active else 1
    tot=s.sum(1)
    left=s[:,:m].sum(1)
    right=s[:,m+1:].sum(1)
    final=s[:,m+2:].sum(1)
    enabled=s[:,m]==1
    event=final[None,:]>right[:,None]
    # Each row label is an eigenstate of that configuration's controller.
    mix=rng.dirichlet(np.ones(K),size=len(s))
    mix[0,:]=1/K
    prob=np.zeros((nreg,len(s),K,len(s)))
    for rank in range(nreg):
        for k in range(n+1):
            a=np.flatnonzero(tot==k)
            N=len(a)*K
            if active and rank>=k:U=np.eye(N)
            else:
                z=rng.normal(size=(N,N))+1j*rng.normal(size=(N,N))
                U=np.linalg.qr(z)[0]
            b=abs(U.T.reshape(len(a),K,len(a),K))**2
            prob[rank][np.ix_(a,np.arange(K),a)]=b.sum(axis=-1)
    assert abs(prob.sum(axis=-1)-1).max()<1e-12
    ev=np.sum(prob*event[None,:,None,:],axis=-1)
    for q,p in [(.25,.25),(.25,.5),(.35,.75),(.5,.5),(.5,.75),(.75,.75)]:
        ref=q**tot*(1-q)**(n-tot)
        actual=p**left*(1-p)**(m-left)*enabled*q**right*(1-q)**(m-right)
        assert np.max(abs(ref@prob.mean(axis=(0,2))-ref))<1e-11
        # r-1 equals the number initially to the right when zero is occupied.
        idx=right if active else np.zeros(len(s),dtype=int)
        B=ev[idx,np.arange(len(s)),:]
        p1=np.sum(actual[:,None]*mix*B)
        p0=np.sum(ref*ev.mean(axis=(0,2)))
        lr2=nreg*K*np.sum((actual**2/ref)*(mix**2).sum(axis=1))
        R=K*(mix**2).sum(axis=1)[enabled].max()
        cap=nreg*R/q*(1+(p-q)**2/(q*(1-q)))**m
        assert p1*p1<=p0*lr2+1e-12
        assert lr2<=cap+1e-11
        assert p0<=2*exp(-q*q/(2*m))
    return 6

n=sum(compare(m,k,r) for m in (2,3) for k in (1,2,3) for r in (False,True))
for _ in range(64):
    z=rng.normal(size=(12,12))+1j*rng.normal(size=(12,12))
    x=z@z.conj().T
    x=x/x.trace()
    y=np.trace(x.reshape(3,4,3,4),axis1=1,axis2=3)
    assert 3*np.vdot(y,y).real<=12*np.vdot(x,x).real+1e-12
print(n,'stationarity, controller and likelihood comparisons including rank-dependent blocks')
print('64 dimension-times-purity comparisons after partial trace')
print('No local speed or sharpness claim inferred from these checks.')
