"""Heterogeneous lifts and limiting price with equal slopes and a quarter tick."""
from math import comb,log,cosh,pi
import numpy as np
from ticks import cut


def counts(n):
    return [comb(n,k) for k in range(n+1)]


def joint(n,G):
    # Units beta=1. Base spacing d=2G. Use integer multipliers for huge phases.
    d=2*G
    weights=counts(n)
    p=np.array([k/2**n for k in weights])
    prev=counts(n-1)
    levels=[-(k%4) for k in range(n+1)]
    levels[0]+=4*sum(prev[3::4])
    gaps=[a-b for a,b in zip(levels,levels[1:])]
    assert all(k%4==1 for k in gaps)
    assert sum(a*b for a,b in zip(gaps,prev))==2**(n-1)
    z=d*np.array(levels,dtype=float)
    C=p@z+log(p@np.exp(-z))
    L=max(1+4*d,.5*log(n))
    low=G+cut(n,d)[0]-1/n-L/np.sqrt(n)-np.log1p(np.exp(-L))
    assert low<=C+1e-11
    return low,C


def robustness():
    rng=np.random.default_rng(2392)
    # Rearrange the phase lifts very far apart. There can be huge log ratios.
    for n in range(1,8):
        for _ in range(60):
            b=rng.uniform(.08,1.7)
            L=1+4*b+np.log(n)
            z=np.array([j.bit_count() for j in range(2**n)],float)%4
            z+=4*rng.integers(-2,4,len(z))
            z[0]+=4*10**8
            z*=b
            z+=np.log(np.exp(-z).mean())
            # Relative log probabilities z=log(P/T), without forming tiny T.
            clip=np.clip(z,-L,L)
            assert clip.mean()>=cut(n,b)[0]-1e-10
            prime=np.array([2*j.bit_count()/n for j in range(2**n)],float)
            D=np.mean(prime*z)+np.mean(prime[1:]*np.log(prime[1:]))*(len(z)-1)/len(z)
            assert D>=cut(n,b)[0]-L/np.sqrt(n)-np.log1p(np.exp(-L))-1e-10
    print("420 randomly lifted phase groups passed the bounded logarithm checks.")


if __name__=='__main__':
    robustness()
    G=.25
    limit=G+log(cosh(G))+log(cosh(2*G))
    print("Negative lower estimates are vacuous. This bound is asymptotic.")
    print("G=1/4. n, finite lower estimate, attainable cost, predicted limit")
    for n in [4,8,16,32,64,128,256,512]:
        low,up=joint(n,G)
        print("%3d % .9f %.9f %.9f"%(n,low,up,limit))
        if n>=64:assert abs(up-limit)<1e-8
