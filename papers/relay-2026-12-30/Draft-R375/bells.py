"""Two unrecorded waits and a binary reading. Synthetic, no fitted data."""
import numpy as np
from itertools import product
from math import exp, sqrt
rng=np.random.default_rng(375)


def norm(A):
    return np.linalg.norm(A,ord=2)


def wait(H,X,rate):
    e,U = np.linalg.eigh(H)
    return U@((U.conj().T@X@U)*(rate/(rate-1j*(e[:,None]-e[None,:]))))@U.conj().T


def correlation(H,A,l,m):
    B=wait(H,A,m)
    P=(np.eye(len(A))+A)/2
    Q=np.eye(len(A))-P
    actual=wait(H,P@B@P-Q@B@Q,l)
    expected=(l*(B@B)+(2*m-l)*wait(H,B@B,l))/(2*m)
    assert norm(expected-actual)<1.e-11
    if l<=2*m:
        assert min(np.linalg.eigvalsh(actual))>=-1.e-11
    return actual


def random_tests():
    for d in range(2,9):
        for _ in range(10):
            z=lambda: rng.normal(size=(d,d))+1j*rng.normal(size=(d,d))
            T=z()
            H=T+T.conj().T
            U=np.linalg.qr(z())[0]
            A=(U*np.where(np.arange(d)<d//2,1,-1))@U.conj().T
            for l,m in [(1.,1.),(2.,1.),(.05,3.),(7.,1.)]:
                C=correlation(H,A,l,m)
                if d==2:
                    assert min(np.linalg.eigvalsh(C))>=-1.e-11
    print("280 random examples at dimensions 2 to 8. Identity and sign checks passed.")


def three():
    p=np.array([1/2,1/3,1/6])
    b=1-2*p
    A=np.eye(3)-2*np.outer(np.sqrt(p),np.sqrt(p))
    H=np.zeros((3,3),complex)
    for i,j in product(range(3),repeat=2):
        if i!=j:
            H[i,j]=1j*A[i,j]/(b[j]-b[i])
    assert norm(A@A-np.eye(3))<1.e-12 and norm(H-H.conj().T)<1.e-12
    assert norm(wait(H,A,1)-np.diag(b))<1.e-12
    print("Three levels, second rate 1, launch in the null direction.")
    for l in (0.5,1.0,1.99,2.,2.01,3.,6.,10.):
        a=correlation(H,A,l,1)[0,0].real
        assert abs(a)<1.e-12 if l==2 else a*(2-l)>0
        print("first rate %5.2f   agreement %.8f"%(l,(1+a)/2))


def trials():
    X=np.array([[0,1],[1,0]])
    A=np.diag([1.,-1.])
    H=sqrt(3)*X/2
    B=wait(H,wait(H,A,1),1)
    assert norm((A@B+B@A)/2+np.eye(2)/8)<1.e-12
    # Any state at the first read gives a sign pair with this same mean.
    print("Two levels, every second ring. Agreement = 7/16 for all inputs.")
    N=2400
    tail=exp(-2*N/32**2)
    assert tail<.01
    print("2400 pairs, reject below 1125 matches. Either error <= %.8f"%tail)


if __name__=="__main__":
    random_tests()
    three()
    trials()
