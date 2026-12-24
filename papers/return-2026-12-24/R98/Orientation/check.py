"""Exact linear tests on generators. Float controls on interaction and sign."""
from pathlib import Path
from itertools import combinations,product
import runpy
import numpy as np
from flint import fmpz_mat

if not __debug__: raise RuntimeError('Enable assertions')
sc=runpy.run_path(str(Path(__file__).resolve().parents[1]/'Scale/check.py'))
same,action,basis,gates=[sc[s] for s in ('same','action','basis','gate_set')]

def integer_tests(d):
    I=np.eye(d,dtype=np.int64)
    q=d*d-1
    B=[np.diag(v-I[-1]) for v in I[:-1]]
    for i,j in combinations(range(d),2):
        E=np.outer(I[i],I[j])
        B.extend([E+E.T,1j*(E-E.T)])
    B=np.array(B)
    assert np.max(abs(B))<=1
    def coords(x):
        r=list(np.diag(x).real[:-1])
        for i,j in combinations(range(d),2): r.extend([x[i,j].real,x[i,j].imag])
        assert all(z==int(z) for z in r)
        assert np.array_equal(np.einsum('i,ijk->jk',r,B),x)
        return [int(z) for z in r]
    controls=gates(d)
    pair=list(combinations(range(q),2))
    wedge=len(pair)
    A,C=[],[]
    J=np.eye(q,dtype=np.int64)
    for g in controls:
        M=np.rint(g.real*5)+1j*np.rint(g.imag*5)
        assert np.array_equal(M@M.conj().T,25*I)
        R=np.array([coords(M@x@M.conj().T) for x in B],dtype=np.int64).T
        W=np.array([[R[i,a]*R[j,b]-R[j,a]*R[i,b] for a,b in pair] for i,j in pair],dtype=np.int64)
        A.append(np.kron(R,J)-np.kron(J,R.T))
        C.append(25*np.kron(R,np.eye(wedge,dtype=np.int64))-np.kron(J,W.T))
    rank=lambda rows:fmpz_mat(np.vstack(rows).tolist()).rank()
    assert rank(A)==q*q-1
    assert rank(C)==q*wedge-1
    print(f'd={d} exact commutant nullity 1 of {q*q}, bracket nullity 1 of {q*wedge}')

def orientation(d):
    m=d*d
    b=basis(d)
    bb=np.array([np.kron(x,y) for x in b for y in b])
    # minus the sign reflection on the traceless space, and fix identity.
    sign=np.array([1 if (i==0)==(j==0) else -1 for i,j in product(range(m),repeat=2)])
    rng=np.random.default_rng(6842+d)
    for index in range(12):
        U=sc['random_gate'](rng,m)
        W=action(U,bb)
        candidate=sign[:,None]*W*sign[None,:]
        same(candidate.T@candidate,np.eye(m*m))
        if d==2:
            Y=np.array([[0,-1j],[1j,0]])
            Z=np.kron(Y,Y)
            same(candidate,action(Z@U.conj()@Z,bb))
        else:
            # Multiplication must be preserved by every unitary conjugation.
            def transform(x):
                t=m*np.einsum('ijk,kj->i',bb,x)
                return np.einsum('i,ijk->jk',candidate@t,bb)
            X=bb[1]
            assert np.linalg.norm(transform(X@X)-transform(X)@transform(X))>1.e-5
    A=np.diag([1,-1]+[0]*(d-2))
    Z=np.zeros((d,d))
    Z[0,1]=Z[1,0]=1
    T=A@A-np.trace(A@A)/d*np.eye(d)
    defect=np.kron(T,A@Z-Z@A)
    assert (np.linalg.norm(defect)>1.e-6)==(d>=3)
    print(f'd={d} 12 sign tests passed, correlation commutator norm {np.linalg.norm(defect):.6f}')

for dim in (2,3):
    integer_tests(dim)
    orientation(dim)
