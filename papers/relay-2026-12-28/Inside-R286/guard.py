"""The same flagged rows for an infinite benchmark and a finite one.
Conserving random gates with neutral labels. Deterministic row comparisons.
"""
from itertools import product
import numpy as np
from echo import profile,lam
from roots import counts

def paths(t):
    return np.array(list(product((-1,0,0,1),repeat=t)),dtype=int).cumsum(axis=1)

def trial(d,w,n,seed):
    rng=np.random.default_rng(seed)
    m=2*(w+1)
    q=np.repeat(np.arange(w+1),2)
    charge=np.add.outer(q,[-1,0,0,1]).ravel()
    def gate():
        G=np.zeros((4*m,4*m),complex)
        for k in set(charge):
            i=np.where(charge==k)[0]
            U=rng.normal(size=(len(i),len(i)))+1j*rng.normal(size=(len(i),len(i)))
            G[np.ix_(i,i)]=np.linalg.qr(U)[0]
        return G.reshape(m,4,m,4)
    matrices=[gate() for _ in range(n)]
    X=paths(n)
    elig=np.ptp(np.c_[np.zeros(len(X),int),X],axis=1)<=d
    H=d+w
    ref=(abs(X)<=H).all(axis=1)
    assert (elig<=ref).all()
    I=np.eye(m)
    rows=kept=fallen=0
    rms=0.
    for i,y in enumerate(product(range(4),repeat=n)):
        M=I[:,0:1]
        for U,k in zip(matrices,y):
            M=(U[:,k,:,:].reshape(m,-1)@np.kron(M,np.eye(4)))
        rms+=np.linalg.norm(M)**2
        passes=np.all((-d-w<=X[i]) & (X[i]<=d))
        for a,r in enumerate(M):
            rows+=1
            if not passes:
                assert np.max(np.abs(r[elig]))==0
                fallen+=1
                continue
            kept+=1
            if (~ref).any():assert np.max(np.abs(r[~ref]))==0
            delta=X[i,-1]+q[a]
            if abs(delta)>H:
                assert np.linalg.norm(r)==0
                continue
            finite=ref*(X[:,-1]==delta)*np.sqrt(profile(2*H)[H-delta]/profile(2*H)[H])/(2*np.sqrt(lam(2*H)))**n
            ideal=(X[:,-1]==delta)*2.**(-n)
            scale=np.sqrt(profile(2*H)[H-delta]/profile(2*H)[H]/lam(2*H)**n)
            assert abs(r@finite-scale*(r@ideal))<1.e-12
    assert abs(rms-4**n)<1.e-9
    return rows,kept,fallen

def minimum(d,h):
    A=np.eye(d+1,dtype=object)
    B=np.zeros(2*h+1,dtype=object)
    B[h]=1
    def step(p):
        q=2*p
        q[...,1:]+=p[...,:-1]
        q[...,:-1]+=p[...,1:]
        return q
    for j in range(1,1600):
        A,B=step(A),step(B)
        vals=[(A[a,b],B[h+a-b]) for a,b in product(range(d+1),repeat=2) if A[a,b]]
        if all(20*x<=y for x,y in vals):
            return j,max(x/y for x,y in vals)
    raise AssertionError("search interval")

def counter():
    # First report 11 is required. At contact two keep a charge if 11
    # arrived and output 01 on both viable inputs. At three project the
    # equal-total alternatives (0,01),(1,00) onto their difference.
    x=np.cumsum([1,0,0])
    y=np.cumsum([1,1,-1])
    assert np.ptp(np.r_[0,x])==1 and max(abs(x-y))==1 and y[-1]==x[-1]
    assert max(y)==2
    p=.5*profile(2)[0]/profile(2)[1]/(4*lam(2))**3
    return p

if __name__=='__main__':
    total=np.sum([trial(d,w,n,28600+d*20+w*5+n)
                  for d,w,n in ((1,1,4),(1,2,4),(2,1,4),(2,2,5))],axis=0)
    print("Complex reader rows / kept / removed",*total)
    print("Failed transfer at D=W=H=1: ideal false 0, finite false %.10f"%counter())
    print("D    H=2D    exact min contacts       miss")
    for d in range(1,13):
        n,p=minimum(d,2*d)
        print("%2d %7d %15d %17.10f"%(d,2*d,n,p))
