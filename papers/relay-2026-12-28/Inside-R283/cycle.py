"""Stationary finite memory for the phase-averaged block.
Bit 0 and bit 1 of a copy record the pair occupations A0 B1 and A1 B0.
A pair costs charge one. Each fresh input supplies exactly one charge.
"""
from math import comb,sqrt
from fractions import Fraction as F
from itertools import product
import numpy as np

def dist(n):
    # return i given k and final j at the end of one block
    return [(k//2,n-(k+1)//2,F(comb(2*n,k),4**n)) for k in range(2*n+1)]

def kernel(n):
    d=dist(n)
    p=[F(0)]*(n+1)
    q=p.copy()
    T=[[F(0)]*(n+1) for _ in p]
    for k,(i,j,w) in enumerate(d):
        assert k-n==i-j and (j,i,w)==d[2*n-k]
        p[i]+=w
        q[j]+=w
        T[i][j]+=w
    assert p==q and sum(p)==1
    a=F(2*n-1,2*n+1)
    for i,row in enumerate(T):
        assert p[i]==F(comb(2*n+1,2*i+1),4**n)
        assert sum(j*w for j,w in enumerate(row))==p[i]*a*(n-i)
        T[i]=[w/p[i] for w in row]
    # Sequential block count covariance, checked by exact summation
    var=sum(w*(i-j)**2 for i,j,w in d)
    cov=sum(w*(i-j)*(j-b)*v for i,j,w in d for b,v in enumerate(T[j]) if v)
    assert var==F(n,2) and cov==-var*(1+a)/2
    return p,T,cov/var

def options(n,r,A,u):
    # r completed copies. A current energy, u neutral memory.
    R=2*(n-r)
    h=A+u-r
    assert 0<=h<=R
    for x,y in product(range(2),repeat=2):
        l=x+y
        if 0<=h-l<=R-2:
            B=A+1-l
            assert 0<=B<=n
            if r+1==n:assert u==n-B
            yield (x,y),B,F(comb(R-2,h-l),comb(R,h))

def emit(n):
    p,T,_=kernel(n)
    # W columns include the whole output history and only the final ladder.
    W=np.zeros((4**n,n+1,n+1))
    seen=set()
    for k,(i,j,w) in enumerate(dist(n)):
        u=n-j
        state=[(0,i,w/p[i])]
        for r in range(n):
            new=[]
            for code,A,mass in state:
                terms=list(options(n,r,A,u))
                assert sum(a for _,_,a in terms)==1
                seen.add((r,A,u))
                for (x,y),B,a in terms:
                    new.append((4*code+2*x+y,B,mass*a))
            state=new
        assert len(state)==comb(2*n,k)
        for code,A,mass in state:
            assert A==j and code.bit_count()==k
            assert mass*p[i]==F(1,4**n)
            W[code,j,i]=sqrt(float(mass))
    V=W.reshape(-1,n+1)
    assert np.max(abs(V.T@V-np.eye(n+1)))<1.e-12
    bath=np.einsum('aji,i,aki->jk',W,np.array(p,float),W,optimize=True)
    assert np.max(abs(bath-np.diag(np.array(p,float))))<1.e-12
    # Compress to symmetric output basis. Each column within a count is constant.
    C=np.zeros((2*n+1,n+1,n+1))
    weights=np.array([i.bit_count() for i in range(4**n)])
    for k in range(2*n+1):
        sub=W[weights==k]
        assert np.all(sub==sub[0])
        C[k]=sub[0]*sqrt(len(sub))
    output=np.einsum('aji,i,bji->ab',C,np.array(p,float),C,optimize=True)
    target=np.diag([float(w) for _,_,w in dist(n)])
    assert np.max(abs(output-target))<1.e-12
    return len(seen)

def main():
    print('N  initial levels  visited (time,charge,tag)  adjacent correlation')
    for n in range(1,8):
        print(n,n+1,emit(n),kernel(n)[2])
    for n in range(8,65):kernel(n)
    print('Exact stationarity, reversal and covariance through 64 outputs per block.')
    print('Independent-block probability of an impossible displacement after b blocks')
    for n in [1,2,4,10]:
        for b in [2,5,20]:
            prob=sum(w for i,j,w in dist(n*b) if abs(i-j)>n)
            print(n,b,f'{float(prob):.8f}')
if __name__=='__main__':main()
