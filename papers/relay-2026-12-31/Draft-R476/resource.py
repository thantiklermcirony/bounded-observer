"""Exact rational brackets and direct small examples."""
from fractions import Fraction as F
from itertools import combinations
from math import comb
import numpy as np


def above(n,r,v):
    # v is the test probability. Check leading minors of the shifted
    # radial matrix with denominators cleared.
    z=(2*v-1)*comb(n,2)
    d=z.denominator
    b=1
    a=0
    for j in range(r%2,min(r,n)+1,2):
        k=comb(j,2)*comb(n-j+2,2) if j>=2 else 0
        a,b=b,(z.numerator-d*j*(n-j))*b-d*d*k*a
        if b<=0:
            return False
    return True


def limits(n,r,d=10**10):
    assert n>=2 and r>=0 and not above(n,r,F(1,2))
    lo,hi=d//2,d+1
    while hi-lo>1:
        v=(lo+hi)//2
        if above(n,r,F(v,d)):
            hi=v
        else:
            lo=v
    return lo


def direct(n,r):
    S=[i for i in range(2**n) if i.bit_count()<=r and (r-i.bit_count())%2==0]
    idx={x:i for i,x in enumerate(S)}
    D=[(1<<i)+(1<<j) for i,j in combinations(range(n),2)]
    A=np.zeros((len(S),len(S)))
    for x in S:
        for d in D:
            if x^d in idx:
                A[idx[x],idx[x^d]]=1
    val,vec=np.linalg.eigh(A)
    x=vec[:,-1]
    p=limits(n,r)/10**10
    for d in D:
        perf=(1+sum(x[idx[z]]*x[idx[z^d]] for z in S if z^d in idx))/2
        assert abs(p-perf)<1.1e-10
    a=np.zeros((min(n,r+1)+1,)*2)
    for k in range(a.shape[0]-1):
        a[k,k+1]=a[k+1,k]=((k+1)*(n-k))**.5
    assert abs(np.linalg.eigvalsh(a)[-1]**2-n-2*val[-1])<1.e-9


if __name__=='__main__':
    count=0
    for n in range(2,10):
        for r in range(n+2):
            direct(n,r)
            assert (limits(n,r)==10**10)==(r>=n-1)
            count+=1
    print(count,"full-sector spectra and all choices of endpoints passed")
    print("c = 35. Decimal lower endpoints, bracket width 10^-10")
    for r in range(35):
        z=limits(35,r)
        print("%2d   %d.%010d"%(r,z//10**10,z%10**10))
    print("minimum number of carriers, target 90%, 99%, 99.9%, exact")
    for n in (5,10,20,35,50,100,200):
        print(n,*(next(r for r in range(n) if limits(n,r)>=p)
                  for p in (9*10**9,99*10**8,999*10**7,10**10)))
