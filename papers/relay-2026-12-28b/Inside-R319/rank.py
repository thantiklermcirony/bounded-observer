"""R319 check the parity path and rank/trace bounds on exact and mixed designs."""
from math import pi
import numpy as np
from legendre import columns,kernel,comb
assert __debug__
rng=np.random.default_rng(319)
def design(d):
    x,U,_=columns(d)
    n=np.arange(1,2*d,2)
    w=np.array([comb(2*d,j) for j in range(2*d+1)])
    J=np.sqrt(w[n,None]/2**(2*d-1))*np.array(kernel(d))[n,:d]/np.sqrt(w[:d])
    a,b=(2*x,U),(n-d,J)
    return [a,b] if d%2==0 else [b,a]
def blocks(ns):
    out=[]
    d=sum(ns)
    for j in (0,1):
        rows=[]
        start=0
        for n in ns:
            x,U=design(n)[j]
            rows.append((x,np.pad(U,((0,0),(start,d-start-n)))))
            start+=n
        out.append((np.concatenate([x for x,U in rows]),np.vstack([U for x,U in rows])))
    return out*2

def check(four,d):
    D=[U.T@(x[:,None]*U) for x,U in four]
    assert all(np.linalg.norm(M-D[0])<1e-11 for M in D)
    V=sum((U.T@(x[:,None]**2*U)-M@M)/4 for (x,U),M in zip(four,D))
    X=np.concatenate([x for x,U in four])
    W=np.vstack([U for x,U in four])/2
    P=W@W.T
    B=X[:,None]*W-W@D[0]
    assert np.linalg.norm(B.T@B-V)<1e-10
    assert np.linalg.norm(W.T@W-np.eye(d))<1e-11
    assert np.linalg.norm(W.T@(((-1.)**X)[:,None]*W))<1e-11
    for t in (.17,.65,1.23,pi/2,2.75):
        ph=np.exp(1j*t*X[:,None])
        Y=ph*W
        Z=1j*ph*B
        A=Y.conj().T@P@Y
        C=P@Y-Y@A
        assert np.linalg.norm(C.conj().T@C-(A-A@A))<1e-11
        assert np.linalg.norm(Y.conj().T@Z)<1e-11
        a,Q=np.linalg.eigh(A)
        T=(C@Q)/(2*np.sqrt((a+1e-6)*(1-a+1e-6)))
        assert np.linalg.norm(T,2)<=.50000001
        assert 2*abs(np.trace(T.conj().T@Z@Q).real)<=np.linalg.svd(B,compute_uv=False).sum()+1e-9
    ev=np.linalg.eigvalsh(V)
    s=sum(ev>1e-9)
    assert s>0 and ev.min()>-1e-10
    assert np.sqrt(ev[ev>1e-9]).sum()>=d/2-1e-9
    assert np.trace(V)>=max(d/2,d*d/(4*s))-1e-9
    return s,np.trace(V)

for d in range(1,13):
    for s in range(1,d+1):
        ns=[d//s+int(j<d%s) for j in range(s)]
        four=blocks(ns)
        rank,t=check(four,d)
        assert rank==s and abs(t-sum(n*(n+1) for n in ns)/4)<1e-10
        # Mix the original designs with equally shifted copies, keeping the same mean.
        mix=[]
        for x,U in four:
            w=rng.uniform(.02,.48)
            h=2*rng.integers(1,5)
            mix.append((np.concatenate([x-h,x,x+h]),np.vstack([np.sqrt(v)*U for v in (w,1-2*w,w)])))
        assert check(mix,d)[0]==d
print('78 balanced designs and 78 widened designs passed. Dimensions 1..12.')
print('Five intermediate path checks per design plus both endpoints.')
