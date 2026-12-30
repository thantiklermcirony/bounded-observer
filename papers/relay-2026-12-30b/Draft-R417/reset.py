"""R417. Finite unobserved alternatives and a shared reversible reset."""
import numpy as np
from itertools import product

def check(paths,E,expect):
    P=E@E.conj().T
    m=E.shape[1]
    D=[]
    for a,b in product(paths,repeat=2):
        X=P@a.conj().T@b@P
        c=np.trace(X)/m
        defect=np.trace(X.conj().T@X)-c*np.trace(X.conj().T@P)-c.conjugate()*(
            np.trace(P@X)-c*np.trace(P))
        assert abs(defect-np.linalg.norm(X-c*P)**2)<1e-12
        D.append(defect.real)
    assert (max(D)<1e-12)==expect
    if expect:
        Y=np.column_stack([a@E for a in paths])
        C=np.array([[np.trace(E.conj().T@a.conj().T@b@E)/m for b in paths] for a in paths])
        assert np.allclose(Y.conj().T@Y,np.kron(C,np.eye(m)))
        r=np.linalg.matrix_rank(C,tol=1e-10)
        assert r*m==np.linalg.matrix_rank(Y,tol=1e-10)
        return r

I=np.eye(2)
Z=np.diag([1,-1])
assert check([I,Z],I,False) is None
print('Hidden I and Z have identical single-path norms and no common two-state reset.')
a=np.eye(6)
move=np.roll(a,2,axis=0)
E=a[:,:2]
assert check([a,move,move@move,(a+1j*move)/np.sqrt(2)],E,True)==3
print('Four successful alternatives on a two-state code require three archive states.')
trials=0
for N in range(2,13):
    I=np.eye(N)
    for m in range(2,N+1):
        for step in range(1,N):
            u=np.roll(I,step,axis=0)
            E=I[:,:m]
            W=I
            L=N*N-m*m+1
            out=[]
            for j in range(1,N+1):
                W=W@u
                X=E.T@W@E
                out.append(np.array_equal(X,np.eye(m)*np.trace(X)/m))
            if all(out[:L]):
                assert all(out)
            trials+=1
    for j in range(1,N):
        E=I[:,[0,j]]
        u=np.roll(I,1,axis=0)
        for k in range(1,min(j,N-j)+1):
            check([I,np.linalg.matrix_power(u,k)],E,k<min(j,N-j))
print(trials,'cyclic families checked against a complete period.')
print('First failure for a unit shift and code {0,j} is min(j,N-j).')
