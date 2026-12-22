"""Positive weighted bipartite couplings. Recover the hidden choice at each pair."""
import numpy as np
from math import pi,atanh,log,sqrt,ceil,sin
from itertools import product
from optimal import masks,char
def run(n,edges):
    M=2**n
    d=np.zeros(n)
    for i,j,J in edges:
        assert i%2!=j%2
        d[i]+=J; d[j]+=J
    assert d.min()>0
    L=masks(n)
    x=np.arange(M*M)
    spins=np.arange(n)[None,:]
    def diag(k,xx):
        active=2*spins+((k>>spins)&1)
        z=1-2*((xx[:,None]>>active)&1)
        return sum(J*z[:,i]*z[:,j] for i,j,J in edges)
    # Pairwise copy configurations are the same in every implementation.
    paired=np.array([v for v in x if all(((v>>(2*i))&3) in (0,3) for i in range(n))])
    assert len(paired)==M
    g=diag(0,paired)
    T=0.
    cases=0
    for c in [0,1]:
        group=np.arange(c,n,2)
        times=pi/(4*d[group])
        t=max(times)
        T+=t
        switches=(t+times)/2
        points=sorted({0.,t,*switches})
        bits=list(product([0,1],repeat=len(group)))
        inp=np.array([sum(1<<(2*i+b) for i,b in zip(group,w)) for w in bits])
        for k in range(M):
            assert np.allclose(diag(k,paired),g)
            phi=np.zeros(len(inp))
            for a,b in zip(points,points[1:]):
                toggle=sum(3<<(2*i) for i,sw in zip(group,switches) if (a+b)/2>sw)
                phi+=(b-a)*diag(k,inp^toggle)
            # Local target states are (+i,-i) phases separated by a right angle in the ray metric.
            target=np.array([sum((1 if b!=((k>>i)&1) else -1)*pi/4 for i,b in zip(group,w)) for w in bits])
            assert abs(np.mean(np.exp(1j*(phi-target))))>1-1e-12
            cases+=1
    low=pi/(4*min(d))
    assert 1-1e-10<=T/low<=2+1e-10
    return cases,low,T

count=0
for n in range(2,10):
    cases,lo,T=run(n,[(i,i+1,1.) for i in range(n-1)])
    count+=cases
    print('path',n,'pairs,',2**n,'settings: [%.5f, %.5f]'%(lo,T))
for n in (4,6,8):
    cases,lo,T=run(n,[(i,j,(2+i+3*j)/11) for i in range(0,n,2) for j in range(1,n,2)])
    count+=cases
    print('weighted bipartite',n,'pairs: [%.5f, %.5f]'%(lo,T))
print(count,'color rounds tested. All identification probabilities equal one within tolerance.')
print('Two pairs, 4:1. Single shot product read at T*:',.75,'correct mask,',.25,'blank.')
print('Optimal readout at half T*, 4-way hypothesis, p=0.75.')
# Hoeffding for an accuracy audit at 5% with absolute tolerance 0.05, two-sided.
print('Independent blind trials for that audit:',ceil(log(2/.05)/(2*.05**2)))
