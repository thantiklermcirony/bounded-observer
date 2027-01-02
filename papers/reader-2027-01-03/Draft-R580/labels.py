"""Label-only dynamics comparison with no lattice. NumPy and exact binary control."""
from itertools import product
from fractions import Fraction
import numpy as np
from numpy.linalg import norm, eigvalsh, svd
rng=np.random.default_rng(58073)
def dag(A):return A.conj().T
def unit(n):
    U,R=np.linalg.qr(rng.normal(size=(n,n))+1j*rng.normal(size=(n,n)))
    return U@np.diag(np.diag(R)/abs(np.diag(R)))
def data(n,sizes):
    labs=np.repeat(np.arange(len(sizes)),sizes)
    assert len(labs)==n
    return np.equal.outer(labs,labs).ravel()
def best(S,W,allowed,J):
    # Row-major T: K -> W^* K S.
    T=np.kron(dag(W),S.T)
    A=np.vstack([np.linalg.matrix_power(T,j)[allowed,:] for j in J])
    return eigvalsh(dag(A)@A)[-1]/len(J)
def common(W,allowed,h):
    T=np.kron(dag(W),W.T)
    V=np.vstack([np.linalg.matrix_power(T,j)[~allowed,:][:,allowed] for j in range(1,h+1)])
    return V.shape[1]-np.linalg.matrix_rank(V,tol=1.e-9)
H=np.array([[1.,1.],[1.,-1.]])/np.sqrt(2)
Z=np.diag([1.,-1.]);X=np.eye(2)[::-1]
S=H@Z;W=H
b=data(2,[1,1])
assert common(W,b,1)==1
for J,goal in [([0,1],1),([0,1,2],2/3),([0,2],1/2)]:
    val=best(S,W,b,J);assert abs(val-goal)<1e-12
    print('Two labels, delays',J,'maximum conditional return %.9f'%val)
# Remove the two exact sqrt(2) factors by using unnormalized integer H.
A=np.array([[1,1],[1,-1]],dtype=int)
assert np.array_equal(A@A,2*np.eye(2,dtype=int))
assert np.array_equal(A@Z.astype(int)@A@Z.astype(int),2*X@Z)
assert Fraction(1,2)**7<Fraction(1,100)
# No fixed pair of delays can characterize agreement over all models.
P=np.array([[.75,np.sqrt(3)/4],[np.sqrt(3)/4,.25]])
for g in range(2,25):
    W=P+np.exp(2j*np.pi/g)*(np.eye(2)-P)
    assert common(W,b,1)==1 and norm(np.linalg.matrix_power(W,g)-np.eye(2))<1e-12
    assert abs(best(np.eye(2),W,b,[0,g])-1)<1.e-12
print('All 23 separated delay-pair controls passed')
for sizes in ([1,1,1,1,1],[2,2,2],[2,1,3],[4,1]):
    n=sum(sizes)
    allowed=data(n,sizes)
    W=unit(n)
    h=next(j for j in range(1,n*n+1) if common(W,allowed,j)==1)
    K=np.zeros_like(W)
    i=0
    for w in sizes:K[i:i+w,i:i+w]=unit(w);i+=w
    S=np.exp(.8j)*dag(K)@W@K
    J=list(range(h+2))
    assert abs(best(S,W,allowed,J)-1)<1.e-11
    alt=unit(n)
    score=best(alt,W,allowed,J)
    assert score<1-1.e-8
    print('label dimensions',sizes,'mixing length',h,'matched 1, other %.8f'%score)
# If links do not transmit phases between components the test can be blind.
S=np.diag([1,1j]);W=np.eye(2)
assert common(W,b,1)==2 and best(S,W,b,range(10))==1
print("Disconnected control passes despite different spectra")
