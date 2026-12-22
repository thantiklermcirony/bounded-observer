"""Recover site algebras from two Hermitian matrices, in an unknown global basis."""
from itertools import combinations,product
from functools import reduce
import numpy as np
from numpy.linalg import norm,solve,eigvalsh,qr

I,X,Y,Z=[np.array(m,complex) for m in ([[1,0],[0,1]],[[0,1],[1,0]],[[0,-1j],[1j,0]],[[1,0],[0,-1]])]
pauli=[X,Y,Z]
def kron(xs):
    return reduce(np.kron,xs)
def field(M,i,n):
    return kron([M if j==i else I for j in range(n)])
def pair(P,Q):
    return np.vdot(P,Q).real/len(P)
def br(P,Q):
    return (P@Q-Q@P)/(2j)

def check(A,B,sites,tol):
    d=len(A)
    assert 2**len(sites)==d
    for F in [A,B]:
        approx=sum(pair(F,H)*H for axes in sites for H in axes)
        assert norm(approx-F)<tol
    for P,Q,R in sites:
        for F in [P,Q,R]:
            assert norm(F-F.conj().T)<tol and norm(F@F-np.eye(d))<tol
        assert norm(P@Q-1j*R)<tol
    for l,r in combinations(sites,2):
        for P,Q in product(l,r):
            assert norm(br(P,Q))<tol

def recover(A,B,tol=3e-6):
    n=len(A).bit_length()-1
    C=br(A,B)
    for u in range(n*(n-1)+1):
        S=A+u*B
        v=[C]
        for _ in range(n):
            v.append(-br(S,br(S,v[-1])))
        G=np.array([[pair(p,q) for p in v[:-1]] for q in v[:-1]])
        if eigvalsh(G)[0]<1e-10:continue
        co=solve(G,[pair(p,v[-1]) for p in v[:-1]])
        roots=np.sort(np.roots(np.r_[1,-co[::-1]]))
        if np.max(np.abs(roots.imag))>1e-8 or roots.real.min()<=0: continue
        roots=roots.real
        W=np.array([roots**k for k in range(n)])
        strips=solve(W,np.array(v[:-1]).reshape(n,-1)).reshape(n,*A.shape)
        out=[]
        for L,F in zip(roots,strips):
            y=F/pair(F,F)**.5
            z=br(S,y)/np.sqrt(L)
            out.append([br(y,z),y,z])
        check(A,B,out,tol)
        return u,roots,out
    raise ValueError('no certificate at this precision')

def hidden(A,B,rng):
    n=len(A).bit_length()-1
    U=qr(rng.normal(size=A.shape)+1j*rng.normal(size=A.shape))[0]
    u,L,axes=recover(U@A@U.conj().T,U@B@U.conj().T)
    scores=np.array([[sum(pair(F,U@field(G,i,n)@U.conj().T)**2 for F in loc for G in pauli)/3
                       for i in range(n)] for loc in axes])
    assert np.max(abs(scores-np.eye(n)))<1e-7
    return u,L

if __name__=='__main__':
    rng=np.random.default_rng(33419)
    count=0
    for n in (2,3,4):
        f=np.linspace(-.85,.85,n)
        A=sum(field(X,i,n) for i in range(n))
        B=sum(field(a*X+(1-a*a)**.5*Z,i,n) for i,a in enumerate(f))
        for _ in range(12):
            u,L=hidden(A,B,rng)
            count+=1
            assert u==1 and np.allclose(L,2+2*f)
        print(n,'sites, 12 global basis changes, first separating mixture',u)
    print('Recovered all site spans in',count,'trials.')
    A=np.kron(X,I)+np.kron(I,X)
    B=np.kron(Z,I)+np.kron(I,Z)
    try: recover(A,B)
    except ValueError: print('Equal signatures rejected.')
    else: raise AssertionError()
    SW=np.eye(4)[[0,2,1,3]]
    U=(np.eye(4)+1j*SW)/np.sqrt(2)
    assert max(norm(br(U,F)) for F in (A,B))<1e-12
    moved=U@np.kron(X,I)@U.conj().T
    two=sum(pair(moved,np.kron(P,Q))**2 for P,Q in product(pauli,repeat=2))
    assert abs(two-.5)<1e-12
    print('Unchanged controls, rotated local X has two-site squared weight',round(two,2))
    # A four-level irreducible spin-3/2. It has the right dimension, wrong local algebra.
    Jz=np.diag([3,1,-1,-3])
    Jp=np.diag(np.sqrt([3.,4.,3.]),1)
    try: recover(Jz,Jp+Jp.T)
    except ValueError: print('Spin 3/2 rejected.')
    else: raise AssertionError()
