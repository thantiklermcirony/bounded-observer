"""Independent checks in the full physical active basis, with a hidden reference."""
from itertools import product
from math import sqrt
import numpy as np
from scipy.linalg import expm,solve_continuous_lyapunov

def kron(*ops):
    from functools import reduce
    return reduce(np.kron,ops)
def check(x,y,tol=2e-10):
    assert np.max(np.abs(x-y))<tol
s=1/sqrt(2)
plus=np.array([s,s])
minus=np.array([s,-s])
I=np.eye(2)
X=np.array([[0,1],[1,0]])
Z=np.diag([1,-1])
J=np.eye(4)
F=kron(plus,plus)
A=np.diag([-3.,3.])/2
B=np.diag([-1.,2.])/2
v=kron(minus,minus)
P=np.outer(v,v)
def physical(alt):
    S=kron(Z,I)
    T=kron(X,I) if alt else kron(I,Z)
    H=s*(kron(Z,I,S+T,J)+kron(I,Z,S-T,J))
    H+=kron(X-I,I,J,A,I)+kron(I,X-I,J,I,B)
    return 1j*H-2*kron(J,J,P),S,T

def interval():
    rng=np.random.default_rng(4402)
    psi=rng.normal(size=(4,4))+1j*rng.normal(size=(4,4))
    psi/=np.linalg.norm(psi)
    initial=np.einsum('a,bc,d->abdc',F,psi,F).reshape(64,4)
    Q=kron(J,J,P)
    for alt in (False,True):
        K,S,T=physical(alt)
        check(K+K.conj().T,-4*Q)
        for t in [0,.01,.1,.5,1,2,4,10,20]:
            y=expm(t*K)@initial
            z=np.linalg.norm(y)**2
            if alt:
                U,W=(S+T)*s,(S-T)*s
                states=[(F,psi),(kron(minus,plus),U@psi),(kron(plus,minus),W@psi),
                        (v,W@U@psi)]
                base=np.column_stack([np.einsum('a,bc,d->abdc',u,h,l).ravel()
                                      for l in J for u,h in states])
                check(base.conj().T@base,np.eye(16))
                D=np.kron(J,np.array([[0,1,1,0],[1,0,0,1],[1,0,0,-1],[0,1,-1,0]]))
                D+=np.diag([q for a,b in product((-3,3),(-1,2)) for q in (0,-a,-b,-a-b)])
                G=1j*D-2*kron(P,J)
                check(kron(K,J)@base,base@G)
                small=expm(t*G)@kron(F,J[0])
                check(y.ravel(),base@small)
                check(y.T@y.conj(),z*(psi.T@psi.conj()))
            else:
                check(z,1)
                check(Q@y,0)
    print('Physical generators 64 by 64, coherent hidden reference dimension four.')
    print('Nine times per device checked against the dark subspace or reduced dynamics.')
    # Terminal populations from integrating the no-event survival against
    # an Erlang density. Here Y_{n+1} is the integrated nth moment / n!.
    for r,n in [(.006,1),(1,30),(1,100)]:
        L=G-r/2*np.eye(16)
        Y=np.eye(16)
        for _ in range(n):
            Y=solve_continuous_lyapunov(L.conj().T,-Y)
        p=r**n*np.real(kron(F,J[0])@Y@kron(F,J[0]))
        assert 0<p<2.243*(r/(r+.2))**n
        print('Rate %.3f   stages %3d   numerical Q miss %.10g'%(r,n,p))
if __name__=='__main__':
    if not __debug__:raise RuntimeError('Enable assertions')
    interval()
