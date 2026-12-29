"""A common energy operator need not give a static random rate."""
from math import pi,sin,sqrt
import numpy as np
from scipy.linalg import expm

def comm(A,B):
    return A@B-B@A
def norm2(A):
    return np.linalg.norm(A)**2
def test(K,T,a,b,t,sigma):
    Ea,Eb=K+a*T,K+b*T
    Va,Vb=expm(-1j*t*Ea),expm(-1j*t*Eb)
    for E in [Ea,Eb]:
        assert t*np.ptp(np.linalg.eigvalsh(E))<=pi
    M=comm(Va,Vb)
    p=np.trace(M@sigma@M.conj().T).real/4
    d=len(K)
    I=np.eye(d)
    z=np.zeros_like(I)
    W=np.block([[Va,z],[z,Vb]])
    F=np.block([[z,I],[I,z]])
    r=np.kron(np.ones((2,2))/2,sigma)
    D=np.kron(np.array([[1.,-1.],[-1.,1.]])/2,I)
    U=W@F@W
    assert abs(np.trace(D@U@r@U.conj().T)-p)<1.e-10
    l,h=np.linalg.eigvalsh(sigma)[[0,-1]]
    c=t**4*(a-b)**2*norm2(comm(K,T))/4
    assert p>=l*(2/pi)**4*c-1.e-10 and p<=h*c+1.e-10
    return p

if __name__=="__main__":
    X=np.array([[0.,1.],[1.,0.]])
    Z=np.diag([1.,-1.])
    print("One fixed controller operator T=X, K_k=(k-1)(k-2) Z/2. t=0.8.")
    for k in [1,2,3]:
        p=test((k-1)*(k-2)*Z/2,X,.5,-.5,.8,np.eye(2)/2)
        expect=0 if k<3 else sin(.8*sqrt(1.25))**4/1.25**2
        assert abs(p-expect)<1e-10
        print(f"k={k} antisymmetric outcome {p:.8f}")
    rng=np.random.default_rng(573)
    for n in range(2,7):
        for _ in range(50):
            def rand():
                A=rng.normal(size=(n,n))+1j*rng.normal(size=(n,n))
                return .5*(A+A.conj().T)
            K,T,Q=rand(),rand(),rand()
            sigma=Q@Q/np.trace(Q@Q)
            a,b=rng.normal(size=2)
            t=2.8/max(np.ptp(np.linalg.eigvalsh(K+x*T)) for x in [a,b])
            test(K,T,a,b,t,sigma)
    print("250 further echo probabilities matched their full matrix evolutions and bounds.")
