"""Shared motion. Exact lifts, sampling and spectral leakage. NumPy only."""
import numpy as np
from math import pi,sqrt,prod
from itertools import product
words=list(product((1,-1),repeat=3))
s=np.array(list(map(prod,words)))
def score(U,p,t):
    r=0
    for k in (0,2):
        for idle in (1,-1):
            for out in (1,-1):
                total=0j
                for i,w in enumerate(words):
                    if w[k]!=idle:continue
                    target=w[1]*w[2-k]
                    j=list(w);j[k]=out
                    total+=U[words.index(tuple(j)),i]*(p if target==1 else 1-p)*np.exp(-1j*pi*t*target/2)/2
                r+=abs(total)**2/4
    return r

def law(p,n,local):
    q=1-p
    a=p*p+2*p*q;b=q*q+2*p*q;c=4*p*q+q*q*(n!=2)
    return 1-(min(a+b,2*c) if local else 2*b)/8

def uniform(J,p,n):
    ans=np.zeros(len(J))
    for k in (0,2):
        for idle in (1,-1):
            ids=[i for i,w in enumerate(words) if w[k]==idle]
            a=s[ids]*idle
            w=np.where(a==1,p,1-p)/2
            labels=J[:,ids]-((a==1)&(idle==-1))
            for i,j in product(range(4),repeat=2):
                diff=labels[:,i]-labels[:,j]
                ans+=w[i]*w[j]*((diff%n==0) if n else (diff==0))/4
    return ans

def matrix(f,t):return np.diag(np.exp(2j*pi*f*t))
def evolve(f,t):
    e,w=np.linalg.eigh(f)
    return (w*np.exp(2j*pi*t*e))@w.conj().T

def check():
    lifts=np.array([[0,0,0,0,0,-1,0,0],[0,0,0,-1,0,-1,0,0],[0,1,-1,0,1,0,0,1]])
    assert np.array_equal(lifts@s,[-1,-2,-2])
    for n in [2,3,4,5]:
        # Fix the first of eight labels to zero (common phase).
        I=np.indices((n,)*7).reshape(7,-1).T
        J=np.column_stack([np.zeros(len(I),dtype=int),I])
        mask=(J@s+2)%n==0
        for p in [.5,.6,.75,.79,.8,.82,.95]:
            vals=uniform(J,p,n)
            assert abs(vals.max()-law(p,n,False))<1e-12
            assert abs(vals[mask].max()-law(p,n,True))<1e-12
        print("Grid",n,"free classes",len(J),"trace-compatible",int(mask.sum()))
    for n in [0,2,3,4,5,7,11,17]:
        for p in np.linspace(.5,.99,50):
            v=uniform(lifts,p,n)
            assert abs(v[0]-law(p,n,False))<1e-12 and abs(v[1:].max()-law(p,n,True))<1e-12
    for j in lifts:
        f=s/4+j
        assert np.allclose(matrix(f,1),np.diag(1j*s))
        print("At p=.75 scores at t=0,1/4,1/2,3/4,1"," ".join("%.6f"%score(matrix(f,t),.75,t) for t in [0,.25,.5,.75,1]))
    rng=np.random.default_rng(321)
    count=0
    for _ in range(80):
        j=rng.integers(-3,4,8);j[0]+=-2-j@s
        W=np.zeros((8,8),complex)
        for sign in (-1,1):
            W[np.ix_(s==sign,s==sign)]=np.linalg.qr(rng.normal(size=(4,4))+1j*rng.normal(size=(4,4)))[0]
        F=(W*(s/4+j))@W.conj().T
        assert abs(s@F.diagonal())<1e-10 and np.allclose(evolve(F,1),np.diag(1j*s))
        for n in (2,3,7):
            p=rng.uniform(.5,.99)
            assert np.mean([score(evolve(F,k/n),p,k/n) for k in range(n)])<=law(p,n,True)+1e-12
            count+=1
    print(count,"non-diagonal trace-zero score checks.")
    print("Fast two-site approximations. N, final process infidelity, halfway score, quarter score")
    x,y,z=np.array(words).T
    D=np.diag(s/4+lifts[0]-s/8)
    X=np.kron([[0.,1.],[1.,0.]],np.eye(4))
    for N in [1,10,100,1000,10000]:
        F=D+np.diag((2*N-1/8)*x)+sqrt(N)/2*X@np.diag(y+z)
        assert abs(s@F.diagonal())<1e-10
        eps=1-abs(np.vdot(1j*s,evolve(F,1).diagonal())/8)**2
        half=score(evolve(F,.5),.75,.5)
        print(N,"%.5g %.8f %.8f"%(eps,half,score(evolve(F,.25),.75,.25)))
    assert eps<2e-5 and abs(half-25/32)<.0001
if __name__=="__main__":
    if not __debug__:raise RuntimeError("Enable assertions")
    check()

