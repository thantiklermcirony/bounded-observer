"""Finite projections compared with a commutator estimate on a small line."""
from itertools import combinations
import numpy as np
from scipy.linalg import eigh
from scipy.integrate import quad

h = .125
sites = list(combinations(range(-3,4),4))
lookup = {x:i for i,x in enumerate(sites)}
def count(x,D):
    return sum(j>=D for j in x)

def test(d,D,q):
    A=np.zeros((len(sites),len(sites)))
    for i,x in enumerate(sites):
        A[i,i]=d*(0 in x)
        for k,j in enumerate(x):
            for u in (j-1,j+1):
                if u in x or abs(u)>3:continue
                A[lookup[x[:k]+(u,)+x[k+1:]],i]=h
    pos=np.array([count(x,D)>=q for x in sites])
    P=pos if d<=.125 else ~pos
    B=np.array([count(x,D+1)==q-1 and ((D in x) != (D-1 in x)) for x in sites])
    C=P[:,None]*A-A*P
    assert np.array_equal(C.T@C,np.diag(B*h*h))
    e,V=eigh(A)
    def vec(t):
        return V@(np.exp(-1j*e*t)*V[0])
    def integrand(t):
        return np.linalg.norm(C@vec(t))
    tight=0.
    for start,width in ((0.,5.), (15.,3.), (35.,.5)):
        init=vec(start)
        first=np.linalg.norm(init[~P])**2
        bound=quad(integrand,start,start+width,epsabs=1.e-10)[0]**2
        for gaps in (1,2,4,10,100,1000):
            U=(V*np.exp(-1j*e*width/gaps))@V.T
            v=init*P
            later=0.
            for _ in range(gaps):
                v=U@v
                later+=np.linalg.norm(v[~P])**2
                v[~P]=0
            assert abs(first+later+np.linalg.norm(v)**2-1)<1.e-9
            assert later<=bound+1.e-11
            if bound>1.e-10:tight=max(tight,later/bound)
    return tight

results=[test(d,D,q) for d in (-.125,0,.125,.875,1.,1.125)
         for D in (1,2) for q in (1,2)]
print(len(results),'exact commutator support comparisons in 35 configurations')
print(18*len(results),'projection schedules checked, up to 1001 reads')
print('Largest later-failure probability / non-tiny squared integral %.6f'%max(results))
print('Numerical quadrature check only. The written argument covers all finite schedules.')
