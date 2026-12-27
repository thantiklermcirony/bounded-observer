"""Pair overlap, weighted bounds and finite exchange probes. See Partners.md."""
import numpy as np
from math import sqrt
from itertools import product


def bell(d,m,i):
    # Isometry of the unpaired inputs into the indicated Bell subspace
    out=np.zeros((d**(m+1),d**(m-1)))
    for j,order in enumerate(product(range(d),repeat=m-1)):
        for k in range(d):
            label=(k,)+order[:i]+(k,)+order[i:]
            out[np.ravel_multi_index(label,(d,)*(m+1)),j]=1/sqrt(d)
    return out


def limit(f,d):
    return (sqrt(f)/d+sqrt((1-f)*(1-1/d**2)))**2


def pair(d):
    a,b=[bell(d,2,i) for i in range(2)]
    P,Q=a@a.T,b@b.T
    assert np.max(abs(P@Q@P-P/d**2))<1e-13
    u=a[:,0]
    v=(Q@u-u/d**2)/sqrt((1-1/d**2)/d**2)
    for f in [.90,.95,1.]:
        z=sqrt(f)*u+sqrt(1-f)*v
        assert abs(z@P@z-f)<1e-13 and abs(z@Q@z-limit(f,d))<1e-13
        print("d",d,"first %.3f second at most %.9f"%(f,limit(f,d)))


def crowd(d,w):
    m=len(w)
    w=np.array(w)
    v=[bell(d,m,i) for i in range(m)]
    y=sum(x*a@a.T for x,a in zip(w,v))
    t=np.sqrt(w)
    b=np.diag(w)*(1-1/d)+np.outer(t,t)/d
    r,u=np.linalg.eigh(b)
    z=sum(t[i]*u[i,-1]*a[:,0] for i,a in enumerate(v))
    z/=np.linalg.norm(z)
    assert abs(r[-1]-z@y@z)<1e-12 and abs(r[-1]-np.linalg.eigvalsh(y)[-1])<1e-12
    print("d",d,"weights",*w,"max %.8f"%r[-1])


def probes():
    rng=np.random.default_rng(52)
    g=rng.normal(size=(8,13))+1j*rng.normal(size=(8,13))
    rho=g@g.conj().T/np.linalg.norm(g)**2
    x,v=np.linalg.eigh(rho)
    def T(y):
        return np.kron(np.eye(2)*.5,np.trace(y.reshape(2,4,2,4),axis1=0,axis2=2))
    def mat(z):return (v*z)@v.conj().T
    root=mat(np.sqrt(x))
    P=np.linalg.norm(T(root))**2
    S=np.eye(2)
    X=S[::-1]
    Z=np.diag([1.,-1.])
    U=[np.kron(s,np.eye(4)) for s in [S,X,Z,X@Z]]
    twirl=sum(u@root@u.T for u in U)/4
    assert np.linalg.norm(twirl-T(root))<1e-13
    assert abs(P-1+sum(np.linalg.norm(root@u-u@root)**2 for u in U)/8)<1e-13
    print("exchange P %.9f"%P)
    y=x.copy()
    z=np.zeros_like(x)
    old=0
    for k in range(1,257):
        z+=y
        y*=(1-x)*(2*k-1)/(2*k)
        if k in [1,4,16,64,256]:
            p=mat(z)
            lo=np.linalg.norm(T(p))**2
            hi=min(1,sqrt(lo)+sqrt(max(0,1-z@z)))
            assert old<lo<=P+1e-13 and sqrt(P)<=hi+1e-13
            print("degree %3d  F lower %.8f upper %.8f"%(k,lo,hi))
            old=lo


if __name__=="__main__":
    pair(2)
    pair(3)
    crowd(2,[1,1,1,1,1])
    crowd(3,[1,2,4])
    probes()
