"""Finite trace calibration and the restricted-control countermodel."""
from itertools import product
import numpy as np
dag=lambda a:a.conj().T
eye=lambda d:np.eye(d,dtype=complex)
norm=np.linalg.norm
def basis(d):
    if d==3:
        X=np.roll(eye(3),1,axis=0)
        Z=np.diag(np.exp(2j*np.pi*np.arange(3)/3))
        return [np.linalg.matrix_power(X,i)@np.linalg.matrix_power(Z,j) for i,j in product(range(3),repeat=2)]
    X=np.array([[0,1],[1,0]])
    Z=np.diag([1,-1])
    one=[eye(2),X,Z,X@Z]
    return [np.kron(a,b) for a,b in product(one,repeat=2)]

rng=np.random.default_rng(96)
for d in (3,4):
    B=basis(d)
    R=np.stack([U.reshape(-1) for U in B])
    assert norm(R@dag(R)-d*eye(d*d))<1e-12
    for U in B:
        assert abs(np.linalg.det(U)-1)<1e-12
        assert norm(U@dag(U)-eye(d))<1e-12
        if d==4: assert norm(U.imag)<1e-12
    assert all(abs(np.trace(U))<1e-12 for U in B[1:])
    for i in range(100):
        A=rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
        D=A@dag(A);D/=np.trace(D)
        nulls=np.array([abs(np.trace(D@U))**2 for U in B[1:]])
        assert abs(sum(nulls)/d-norm(D-eye(d)/d)**2)<1e-13
        assert np.linalg.norm(D-eye(d)/d,2)<=np.sqrt((d*d-1)*max(nulls)/d)+1.e-12
    F=np.diag([-1,-1,1]) if d==3 else 1j*np.kron(np.array([[0,-1],[1,0]]),eye(2))
    Y=lambda M:(M+F@M@F)/2
    retained=[Y(U) for U in B]
    r=np.linalg.matrix_rank(np.stack([U.reshape(-1) for U in retained]))
    assert r=={4:8,3:5}[d]
    _,V=np.linalg.eigh(F)
    e=np.outer(V[:,0],V[:,-1].conj())
    D=(eye(d)+e+dag(e))/d
    assert np.linalg.eigvalsh(D).min()>-1e-12
    assert abs(norm(D-eye(d)/d)**2-2/d**2)<1e-13
    assert max(abs(np.trace((D-eye(d)/d)@U)) for U in retained)<1e-14
    assert max(abs(np.trace(D@U)) for U in B[1:])>.1
    print('d',d,'ambient dimension',len(B),'restricted',r,'null probes',len(B)-1,'blind excess purity',f'{2/d**2:.6f}')
print('PASS span, trace calibration, 200 random density operators, two restricted countermodels')
