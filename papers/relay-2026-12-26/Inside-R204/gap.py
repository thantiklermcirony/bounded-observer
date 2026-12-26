"""Exact integer spectral certificates for the three-motion test.
All characteristic identities below use arbitrary-precision integer arrays.
"""
from fractions import Fraction as F
from math import prod, factorial
import numpy as np

K=[np.zeros((4,4), dtype=object) for i in range(3)]
for i,k in enumerate(K):
    k[0,i+1]=k[i+1,0]=1

def ad(x):
    eye=np.eye(len(x),dtype=object)
    return np.kron(x,eye)-np.kron(eye,x.T)

def lap(ds):
    assert all(np.array_equal(t,t.T) for t in ds)
    return sum(t@t for t in ds)

def left_sparse(A,B):
    out=np.zeros_like(B)
    for i,j in zip(*np.nonzero(A)):
        out[i,:]+=A[i,j]*B[j,:]
    return out

def certificate(A,values,expected,expected_sym):
    """L p(L) = 0 and trace of the exact zero-space projection."""
    size=len(A)
    n=int(size**.5)
    assert n*n==size
    assert A.dtype==object and all(type(k) is int for k in A.flatten())
    assert np.array_equal(A,A.T)
    trans=np.arange(size).reshape(n,n).T.ravel()
    assert np.array_equal(A[trans,:][:,trans],A)
    p=np.eye(size,dtype=object)
    for a in values:
        p=a*p-left_sparse(A,p)
    assert not np.any(left_sparse(A,p))
    total=F(np.trace(p),prod(values))
    sym=(total+F(np.trace(p[trans,:]),prod(values)))/2
    assert total==expected and sym==expected_sym
    print('Matrix',size,'x',size,'annihilating roots',0,*values)
    print('Full kernel',total,'symmetric kernel',sym,'lower gap',min(values))

D=list(map(ad,K))
certificate(lap(D),[2,6,8],1,1)
certificate(lap(list(map(ad,D))),[2,4,6,8,10,12,14,18,22,24],4,3)

# Exact Frobenius-orthogonal splitting of the sixteen-dimensional space.
I=np.eye(16,dtype=object)
v=np.eye(4,dtype=object).ravel()
J=np.diag([1,-1,-1,-1]).astype(object)
flip=np.kron(J,J)[np.arange(16).reshape(4,4).T.ravel(),:]
P0=np.outer(v,v)*F(1,4)
P6=(I-flip)*F(1,2)
P9=I-P0-P6
for P,n in ((P0,1),(P6,6),(P9,9)):
    assert np.trace(P)==n and np.array_equal(P,P.T) and np.array_equal(P@P,P)
    assert all(np.array_equal(X@P,P@X) for X in D)
    assert all(not np.any(P@Q) for Q in (P0,P6,P9) if Q is not P)
print('Three commuting orthogonal projections of ranks 1, 6, 9.')

t,err,r=F(1,5),F(3,200),F(1,4)
upper=sum(t**k/factorial(k) for k in range(5))+t**5/factorial(5)/(1-t/6)
assert upper-1+err<r
delta=err/(1-r)/t
assert delta==F(1,10)
assert 2*r/(1-r)**2==F(8,9)
assert (1-r)**(-2)<2
assert 12*delta**2<2
for d in range(1,6):
    assert 24*delta**2*d < 2*(d-F(d*d,6))
print('Step',t,'error',err,'normalized log error <=',delta)
print('Commutator contraction <=',2*r/(1-r)**2)
print('Per rank cost <=',24*delta**2,'required for ranks 1 to 5 >=',F(1,3))
print('Squared relative form error <=',6*delta**2)
print('All checks exact. No claim of measured symmetry.')
