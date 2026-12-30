"""A finite static phase register versus independent Z flips on the same grid."""
from math import exp, ceil, pi
import numpy as np


def gate(n, lam):
    coefficient = exp(-2*lam/n)
    index = np.arange(n+1)
    G = coefficient**abs(index[:,None]-index[None,:])
    V = np.linalg.cholesky(G).T
    A, B = V[:,:n], V[:,1:]
    # Isometry B A^+ on the first span, completed on two orthogonal lines.
    def last(T):
        return np.linalg.qr(T, mode="complete")[0][:,-1]
    U = B@np.linalg.pinv(A)+np.outer(last(B),last(A))
    assert np.max(abs(U.T@U-np.eye(n+1))) < 1.e-11
    assert np.max(abs(U@A-B)) < 1.e-11
    return coefficient, V[:,0], U


def run(n,lam):
    rho,v,U = gate(n,lam)
    p = (1-rho)/2
    X = np.array([[0.,1.],[1.,0.]])
    Z = np.diag([1.,-1.])
    plus = np.array([1.,1.])/np.sqrt(2)
    minus = Z@plus
    for control in [np.eye(2), X]:
        fresh = np.outer(plus,plus)
        joint = np.outer(plus,v)
        for j in range(1,n+1):
            R = control@fresh@control.T
            fresh = (1-p)*R+p*(Z@R@Z)
            joint = control@joint
            joint[1] = U@joint[1]
            static = joint@joint.T
            a = minus@fresh@minus
            b = minus@static@minus
            if np.array_equal(control,X):
                assert abs(b-(1-rho**(j%2))/2)<1.e-11
            else:
                assert np.max(abs(static-fresh))<1.e-11
            assert abs(a-(1-rho**j)/2)<1.e-11
    assert n%2==0
    print(f"{n:3d} {n+1:3d} {2**n:23d} {abs(b):.9f} {a:.9f}")


if __name__ == "__main__":
    assert __debug__
    print("lambda = 1. All free prefixes and intervened prefixes matched the formulas.")
    print("N, static rank, fresh rank, static echo minus, fresh echo minus")
    for n in [2,4,8,16,32,64]:
        run(n,1.)
    print("Static upper dimension for 1% error over all controls:",1+ceil(16/(pi*.01**2)))
