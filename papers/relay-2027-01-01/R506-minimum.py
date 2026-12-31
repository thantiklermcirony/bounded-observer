"""Checks for the minimal memory supplement. Requires NumPy."""
from math import sqrt
import numpy as np
rng=np.random.default_rng(271506)
def check(a,b):
    np.testing.assert_allclose(a,b,rtol=1e-9,atol=1e-11)
I=np.eye(2)
X=I[::-1]
Z=np.diag([1.,-1.])
R=X@Z
H=(X+Z)/sqrt(2)
def rates(K):
    check(sum(V.T@V for V in K),I)
    def failures(B):
        A=B.T@K@B
        return np.sum(A[:,1,0]**2),np.sum(A[:,0,1]**2)
    p,q=failures(I)
    s,t=failures(H)
    eta=(p+s)/2
    eps=(p+s+q+t)/4
    assert eps<=eta+2*sqrt(eta)+1e-12
    return eta,eps
for _ in range(1000):
    rates(np.linalg.qr(rng.normal(size=(10,2)))[0].reshape(5,2,2))
print("1,000 real channels passed the two-ray bound.")
print("h             mean on two rays     mean on four rays    ratio")
for h in [.1,.01,1e-3,1e-4,1e-5,1e-6]:
    a=sqrt((1-3*h+sqrt((1-3*h)**2-8*h*h))/2)
    b=sqrt(2)*h/a
    K=np.array([a*I+b*(X+Z)/sqrt(2),sqrt(h)*(R-X+Z)])
    eta,eps=rates(K)
    check([eta,eps],[h*h/a**2,2*h+h*h/a**2])
    print("%-11.6f   %16.11g     %16.11g    %10.7f"%(h,eta,eps,eps/sqrt(eta)))
assert abs(eps/sqrt(eta)-2)<3e-6
for d in range(3,9):
    basis=np.eye(d)
    rays=[basis[0]]+[(basis[0]+e)/sqrt(2) for e in basis[1:]]
    assert np.linalg.matrix_rank(np.stack(rays))==d
    assert min(abs(r@basis[0]) for r in rays)>0
    for m in range(2,d):
        for i in range(12):
            psi=rng.normal(size=(d,m))
            psi/=np.linalg.norm(psi)
            state=(m*np.kron(np.eye(d),psi.T@psi)-np.outer(psi,psi))/(m*d-1)
            assert np.linalg.eigvalsh(state).min()>-1e-12
            check(np.trace(state),1)
        psi=np.eye(d)/sqrt(d)
        enlarged=(m*np.kron(np.eye(d),psi.T@psi)-np.outer(psi,psi))/(m*d-1)
        assert np.linalg.eigvalsh(enlarged).min()<-1e-5
print("21 dimension pairs checked on 252 inputs and 21 larger-memory witnesses.")
