"""Minimal parity-symmetric bath in a full physical spin basis."""
import numpy as np
from chain import X,Y,Z

def test(t,p):
    n=len(t)
    d=np.diag(t)
    I=np.eye(n)
    v=t@p
    psi=np.sqrt(p)
    w=(1+t)*psi
    P=np.outer(w,w)/(1+v)-I
    F=d-P/2
    A=(F+P@F@P)/2
    B=(P@F@P-F)/2
    H=np.kron(np.eye(2),A)-np.kron(X,B)-np.kron(Z,I)/2
    S=np.kron(Z,P)
    x,y=np.kron(X,I),np.kron(Y,I)
    assert np.linalg.norm(S@S-np.eye(2*n))<1.e-10
    assert np.linalg.norm(H@S-S@H)<1.e-10
    assert np.linalg.matrix_rank(B,tol=1.e-10)<=2
    assert np.linalg.norm(H@x-x@H+1j*y)<1.e-10
    E,V=np.linalg.eigh(H)
    assert abs(E[0])<1.e-10 and E[1]>1.e-8
    assert np.linalg.norm(S@V[:,0]-V[:,0])<1.e-8
    weights=abs(V.T@x@V[:,0])**2
    for a,b in zip(t,p):
        assert abs(weights[abs(E-a)<1.e-8].sum()-b)<1.e-8

if __name__=='__main__':
    rng=np.random.default_rng(23256)
    for n in range(1,13):
        for _ in range(40):
            p=rng.uniform(.1,1,n);p/=sum(p)
            t=np.arange(n)+rng.uniform(.2,1,n)
            test(t/np.sqrt(p@t**2),p)
    print('480 full spin-bath spectra. Bath dimensions 1 through 12.')
    print('Parity, commutator, rank, unique vacuum and all visible weights passed.')
