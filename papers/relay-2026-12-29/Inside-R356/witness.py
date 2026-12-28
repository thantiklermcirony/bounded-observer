"""Exact probability separation for four observable histories. No packages."""
from fractions import Fraction as F
from itertools import product
from math import exp


def inverse(M):
    n=len(M)
    A=[list(row)+[F(i==j) for j in range(n)] for i,row in enumerate(M)]
    for j in range(n):
        p=next(i for i in range(j,n) if A[i][j])
        A[j],A[p]=A[p],A[j]
        A[j]=[a/A[j][j] for a in A[j]]
        for i in range(n):
            if i!=j:
                k=A[i][j]
                A[i]=[a-k*b for a,b in zip(A[i],A[j])]
    return [row[n:] for row in A]


def mv(M,v):
    return [sum(a*b for a,b in zip(row,v)) for row in M]


def emit(blocks,v):
    for k,m in enumerate(blocks):
        if k:v=[-v[0],-v[1],v[2]]
        for _ in range(m):v=mv(W,v)
    return v


def probability(p,s):
    v=emit(p,[0,0,1])
    return (1+emit(s[::-1],v)[2])*F(1,2)


if __name__=='__main__':
    # Bloch generator for H=Y+Z/2, in units with hbar=1.
    A=[[0,-1,2],[1,0,0],[-2,0,0]]
    W=inverse([[F(i==j)-F(a,20) for j,a in enumerate(row)]
               for i,row in enumerate(A)])
    choices=[(),(2,37),(23,2),(9,25)]
    M=[[probability(p,s) for p in choices] for s in choices]
    for row in M:
        assert all(0<=x<=1 for x in row)
        print(' '.join('%.7f'%float(a) for a in row))
    N=inverse(M)
    rho=1/max(sum(map(abs,mv(N,v))) for v in product((-1,1),repeat=4))
    assert F(1536,10000)<rho<F(1537,10000)
    print('Entrywise singularity radius %.8f'%float(rho))
    # A rank-three boundary at that radius.
    z=max((mv(N,v) for v in product((-1,1),repeat=4)),key=lambda u:sum(map(abs,u)))
    v=mv(M,z)
    boundary=[[a-rho*b*((x>0)-(x<0)) for a,x in zip(row,z)]
              for row,b in zip(M,v)]
    assert mv(boundary,z)==[0]*4
    samples=640
    error=F(75,1000)
    assert 2*error<rho
    print('Two-sided union bound %.7f'%(32*exp(-2*samples*float(error)**2)))
    print('Total trials',16*samples,'events',8*sum(sum(p) for p in choices)*samples)
