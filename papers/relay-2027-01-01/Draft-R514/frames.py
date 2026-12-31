"""R514. Synthetic checks of the frame extension, only on generated examples."""
import numpy as np
from fractions import Fraction as F
from itertools import combinations
from math import comb
if not __debug__:
    raise RuntimeError('Enable assertions.')

def norm(a):return np.linalg.norm(a)
def eye(n):return np.eye(n)
def j(a,b):return (a@b+b@a)/2
def support(a):
    x,u=np.linalg.eigh(a)
    return (u*(x>1e-9))@u.conj().T
def near(a,b):np.testing.assert_allclose(a,b,atol=1e-9,rtol=0)

# Exact reconstruction of a single coordinate from fixed-size sums.
# An r-subset containing the target is averaged with coefficient +1,
# one avoiding it with coefficient -(r-1)/r.
for n in range(3,66):
    for r in range(1,(n-1)//2+1):
        for size in [n-r,n-1]:
            assert r<size
            b=F(r-1,r)
            assert F(comb(size-2,r-2) if r>1 else 0,comb(size-1,r-1))==b*F(comb(size-2,r-1),comb(size-1,r))
print('Exact subset coefficients verified through 65 indices.')
for n,r in [(4,1),(5,2),(6,2),(7,3),(8,2),(9,4)]:
    columns=list(combinations(range(n),2))
    # Capture all unordered disjoint products once per rectangle.
    rows=[]
    for S in combinations(range(n),r):
        for T in combinations(set(range(n))-set(S),r):
            if S<T:
                rows.append([int((i in S and k in T) or (i in T and k in S)) for i,k in columns])
    rank=np.linalg.matrix_rank(np.array(rows,dtype=float))
    print('N',n,'r',r,'disjoint tests',len(rows),'off-diagonal rank',rank)
    if n>2*r:assert rank==len(columns)
    else:assert rank<len(columns)
rng=np.random.default_rng(514)
for n in [8,16,32]:
    r=n//4
    R=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
    U=np.linalg.qr(R)[0]
    for spec in [[1],[.5,.5],[.6,.3,.1]]:
        # A_i images of a rotated frame, carrying an arbitrary spectator.
        A=np.stack([np.kron(np.outer(u,u.conj()),np.diag(spec)) for u in U.T])
        M=A.sum(axis=0)
        N=len(M)
        b=np.trace(M@M).real/n**2
        near(n*b,sum(p*p for p in spec))
        for i in range(n):
            near(A[i]@A[i],j(M,A[i]))
        S=A[:r].sum(axis=0)
        T=A[r:2*r].sum(axis=0)
        near(j(S,T),0)
        # The two subsets now meet only at 0.
        H=support(S)
        K=support(A[[0]+list(range(r,2*r-1))].sum(axis=0))
        E=eye(N)-support(2*eye(N)-H-K)
        near(E,support(A[0]))
        # Recover A0 by positive upper spectral projections of M + 2E.
        B=M+2*E
        x,V=np.linalg.eigh(B)
        prev=0.
        rec=0*B
        for value in sorted(set(spec)):
            rec+=(value-prev)*((V*(x>=2+value-1e-9))@V.conj().T)
            prev=value
        near(rec,A[0])
        print('N',n,'physical matrix size',N,'spectral blocks',len(set(spec)),'N*b',f'{n*b:.4f}')
print('All lifted frame and spectral isolation checks passed.')
