"""Shared qubit notation. Wire order B,D,R."""
import numpy as np
from math import sqrt
dag=lambda x:x.conj().T
norm=np.linalg.norm
def close(x,y,tol=2e-10):
    assert norm(np.asarray(x)-np.asarray(y))<tol,(x,y)
def ket(n,i):return np.eye(n,dtype=complex)[:,i]
def outer(x):return np.outer(x,x.conj())
I=np.eye(2)
s=[I,np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.diag([1,-1])]
C=(I-1j*sum(s[1:]))/2
def phi(U):return U.T.reshape(-1)/sqrt(2)
def basis(U):return np.stack([phi(U@a) for a in s],axis=1)
def actions(U):
    P=[outer(v) for v in basis(U).T]
    O=[np.kron(a.conj(),U@a@dag(U)) for a in s]
    close(sum(np.kron(p.conj(),p) for p in P),sum(np.kron(o.conj(),o) for o in O)/4)
    return O
def rot(rng):
    w=rng.normal(size=4)
    w=w/norm(w)
    return w[0]*I-1j*sum(a*z for a,z in zip(s[1:],w[1:]))
def total(A,B):return np.kron(np.kron(A,B),np.eye(4))
def axis(j):return total(s[j].conj(),I)
def pair(i,j):return total(s[i].conj(),s[j])
def check_effect(Q):
    close(dag(Q),Q)
    close(np.trace(Q.reshape(2,8,2,8),axis1=0,axis2=2),np.eye(8)/2)
    ev=np.linalg.eigvalsh(Q)
    assert min(ev)>-1.e-10 and max(ev)<1+1.e-10
def score(Q,z):
    a=np.vdot(z,Q@z)
    assert abs(a.imag)<1.e-10
    return a.real
def source(p):
    return sqrt(p)*np.kron(phi(I),ket(4,0))+sqrt((1-p)/3)*sum(np.kron(phi(s[j]),ket(4,j)) for j in range(1,4))
def expand_effect(Q):
    """Produce Kraus blocks DR -> N."""
    check_effect(Q)
    lam,V=np.linalg.eigh(Q)
    ks=[(np.sqrt(2*d)*v.conj()).reshape(2,8) for d,v in zip(lam,V.T) if d>1e-12]
    close(sum(dag(k)@k for k in ks),np.eye(8))
    close(sum(outer(np.kron(I,dag(k))@phi(I)) for k in ks),Q)
    return ks
