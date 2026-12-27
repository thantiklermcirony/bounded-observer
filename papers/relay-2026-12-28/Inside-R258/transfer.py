"""Exact two-particle blocks for the model with a uniform charge gap."""
import numpy as np
from itertools import combinations,product
from graph import star

def exterior(h):
    i,j=np.array(list(combinations(range(len(h)),2))).T
    eye=np.eye(len(h))
    def tensor(a,b):
        return a[np.ix_(i,i)]*b[np.ix_(j,j)]-a[np.ix_(i,j)]*b[np.ix_(j,i)]
    return tensor(h,eye)+tensor(eye,h)

def check(t):
    h=star(t,True);e,V=np.linalg.eigh(h)
    w=abs(np.linalg.det(V[:2,:2]))**2
    assert e[0]>=-.11 and e[1]<.055 and e[2]>=1-1.e-10 and w>1/16
    n2=exterior(h)
    assert np.max(abs(n2-n2.conj().T))<1.e-10
    assert abs(np.linalg.eigvalsh(n2)[0]-sum(e[:2]))<1.e-9
    n2[0,0]+=1
    excess=np.linalg.eigvalsh(n2)[0]-e[0]
    assert excess>=w/2-1.e-9
    mu=1/64
    return [w,excess-mu,mu-e[0]]

if __name__=='__main__':
    rng=np.random.default_rng(257)
    results=np.array([check(np.pi*np.array(t)) for t in product(range(2),repeat=3)]
                     +[check(t) for t in rng.uniform(-np.pi,np.pi,(64,3))])
    print("72 full two-fermion blocks, including the eight nodes. Orbital count 16. Dimension 120.")
    print("Observed minima for squared overlap, addition gap and removal gap")
    print(*(f'{r:.8f}' for r in results.min(axis=0)))
    print("Analytic lower bounds 1/16, 1/64 and 1/64.")
