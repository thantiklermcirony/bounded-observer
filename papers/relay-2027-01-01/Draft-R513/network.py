"""Deterministic tests of the written network and capacity results in R513."""
from math import cos,pi
from itertools import combinations,product
from fractions import Fraction as F
import numpy as np

if not __debug__:
    raise RuntimeError('Enable assertions.')

def check(x,y):
    np.testing.assert_allclose(x,y,atol=1e-11,rtol=0)


I=np.eye(2,dtype=complex)
X=I[::-1]
Y=np.array([[0,-1j],[1j,0]])
Z=np.diag([1.,-1.])
B=[I,X,Y,Z]


def kron(seq):
    x=np.ones((1,1))
    for g in seq:
        x=np.kron(x,g)
    return x


def clifford(d):
    # d generators on ceil(d/2) two-level factors.
    k=(d+1)//2
    G=[]
    for i in range(k):
        for m in [X,Y]:
            G.append(kron([Z]*i+[m]+[I]*(k-i-1)))
    return np.stack(G[:d])


rng=np.random.default_rng(513)
for d in range(1,10):
    g=clifford(d)
    v=rng.normal(size=(11,d))
    v/=np.linalg.norm(v,axis=1)[:,None]
    H=np.einsum('ij,jab->iab',v,g)
    for h in H:
        check(h,h.conj().T)
        check(h@h,np.eye(len(h)))
    check(np.einsum('iab,jba->ij',H,H)/H.shape[-1],v@v.T)
print('Clifford Gram realization, ranks 1 to 9, eleven directions per rank.')

# Use a common neutral and X,Z axes. Compare actual endpoint Pauli
# matrices restricted to the site and ancilla. Other sites are identities.
def cost(A,B):
    left=[np.kron(I,np.eye(len(A))),np.kron(X,np.eye(len(A))),
          np.kron(Y,A),np.kron(Z,np.eye(len(A)))]
    right=[left[0],left[1],np.kron(Y,B),left[3]]
    q=[1-np.trace(a@b).real/len(a) for a,b in zip(left,right)]
    return sum(q[1:])-2*q[0]


V=np.array([[1,1,1],[1,-1,-1],[-1,1,-1],[-1,-1,1]])/np.sqrt(3.)
h=np.einsum('ij,jab->iab',V,np.stack([X,Y,Z]))
for i,j in combinations(range(4),2):
    check(cost(h[i],h[i]),0)
    check(cost(h[i],-h[j]),2/3)
print('Subdivided K4: six simultaneous costs exactly 2/3 to numerical tolerance.')
# Every original triangle or square has an individual solution.
# Fix the first point to count each undirected cycle once.
from itertools import permutations
for m in [3,4]:
    angles=np.arange(m)*(2*pi/3 if m==3 else pi)
    h=[np.cos(t)*Z+np.sin(t)*X for t in angles]
    count=0
    for cycle in permutations(range(4),m):
        if cycle[0]!=min(cycle) or cycle[1]>cycle[-1]:
            continue
        count+=1
        a=dict(zip(cycle,h))
        for i,j in zip(cycle,cycle[1:]+cycle[:1]):
            check(cost(a[i],-a[j]),.5 if m==3 else 0)
    assert count==(4 if m==3 else 3)
    print('Individual cycles:',count,'of length',m,'maximum cost',.5 if m==3 else 0)

for n in range(2,33):
    b=F(n-2,n-1)
    # Gram of the normalized centered simplex, exact row sum.
    assert 1+(n-1)*(b-1)==0 and 2-b>0
    if n>=4:assert n+n*(n-1)*(F(1,2)-1)<0
print('Simplex equality and infeasibility certificates through n=32.')

# Compare generated spans for k distinct, mutually orthogonal spectator
# blocks. Pauli words furnish orthogonal coordinates. Powers of the
# common neutral isolate blocks, and products on disjoint sites add letters.
for n in range(2,6):
    N=2**n
    words=list(product(range(4),repeat=n))
    local={w for w in words if sum(i!=0 for i in w)<=2}
    masks=set(local)
    for w in sorted(words,key=lambda row:sum(i!=0 for i in row)):
        T=kron([B[i] for i in w])
        check(T@T,np.eye(N))
        if w not in masks:
            i=next(i for i,a in enumerate(w) if a)
            u=tuple(a if j==i else 0 for j,a in enumerate(w))
            v=tuple(0 if j==i else a for j,a in enumerate(w))
            assert u in masks and v in masks
            A=kron([B[a] for a in u])
            C=kron([B[a] for a in v])
            check((A@C+C@A)/2,T)
            masks.add(w)
    assert len(masks)==4**n
    assert len(local)==1+3*n+9*n*(n-1)//2
    # Normalized full-basis preparations, concentrated and nonflat weights.
    for k in range(1,5):
        p=np.arange(1,k+1,dtype=float);p/=p.sum()
        assert np.linalg.matrix_rank(np.vander(p,N=k)*p[:,None])==k
        w=np.kron(np.diag(p),np.eye(N)/N)
        states=np.kron(p[:,None],np.eye(N)).T
        check(states.mean(axis=0),w.diagonal())
        check(states@states.T,(p@p)*np.eye(N))
        check(N*np.trace(w@w),p@p)
        assert N*np.trace(w@w)<=1+1e-12
    print('Sites',n,'pair span',len(local),'generated per block',len(masks),'spectral counts 1 to 4.')
# Path 0-1-2 can reuse 0 as 2 on two physical qubits.
for a,b in product(B[1:],repeat=2):
    left=np.kron(a,I)
    middle=np.kron(I,b)
    right=np.kron(a,I)
    check(left@middle,middle@left)
    check(right@middle,middle@right)
check(np.linalg.norm(np.kron(X,I)@np.kron(Z,I)-np.kron(Z,I)@np.kron(X,I)),4)
print('Sparse path: outer labels can reuse the same qubit. Endpoint commutation fails.')
print('Synthetic network tests passed.')
