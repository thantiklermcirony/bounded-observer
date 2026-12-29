"""R364. Two correlated response channels, identification audit. Python 3.11 + NumPy."""
from fractions import Fraction as F
import numpy as np


def separation(M):
    """Rows are block count, excess degree, K times volume, K times excess degree.
    Concatenate all webs horizontally with common centering and original weights.
    Complex inputs are realified here. Pass weighted columns, not a Gram matrix.
    """
    X = np.c_[M.real, M.imag].T
    Z, T = X[:, [0, 3]], X[:, [1, 2]]
    D = T-Z @ np.linalg.lstsq(Z, T, rcond=None)[0]
    norms = np.linalg.norm(D, axis=0)
    if np.min(norms) <= 1.e-12*np.linalg.norm(T):
        return norms, 0., 0.
    corr = (D[:, 0] @ D[:, 1])/np.prod(norms)
    return norms, np.sqrt(max(0., 1-abs(corr))), np.linalg.svd(D, compute_uv=False)[-1]


def response(x, rho, y):
    return (1+rho*x)/(1+2*rho*x+x*x+y)


def audit():
    # A constructed singular design. Degree and volume are freely chosen fields.
    n = 17
    k = np.arange(1, 6)**2
    z = np.exp(-2j*np.pi*np.outer(np.arange(n), np.arange(1, 6))/n)
    d = np.zeros(n)
    d[0], d[1] = 1, -1
    # Invert the multiplier on all fitted modes. Add positive DC volume.
    r = 2 + 2/n*np.real(z.conj() @ ((d @ z)/k))
    assert np.min(r)>0
    # The DC component vanishes exactly on these modes. Remove before the transform.
    M = np.array([np.zeros(len(k)), d @ z, k*((r-2) @ z), k*(d @ z)])
    assert np.max(abs(M[1]-M[2])) < 2.e-13
    norms, a, s = separation(M)
    assert min(norms) > .1 and s < 1.e-12
    print("17 positions, 5 retained frequencies, positive volume. Two fitted columns coincide.")
    # Test correlated response directly by solving the 3-variable constrained problem.
    count = 0
    for x in (F(-2), F(-1,2), F(0), F(1,2), F(2)):
        for rho in (F(-3,4), F(0), F(3,4)):
            for y in (F(0), F(1,3), F(2)):
                Q = np.array([[1,rho,0],[rho,1,0],[0,0,1]],float)
                f = np.array([float(x),1,np.sqrt(float(y))])
                B = np.block([[np.linalg.inv(Q), -f[:,None]], [f[None,:], np.zeros((1,1))]])
                sol = np.linalg.solve(B, [0,0,0,1])
                assert abs(sol[1]-float(response(x,rho,y))) < 1.e-12
                count += 1
    print(count, "strict and soft correlated responses agreed with constrained minimization.")
    assert response(F(-1,2),F(1,2),F(0)) == 1
    assert response(F(-2),F(3,4),F(0)) == F(-1,4)
    print("A mixed cancellation gives share 1. A positive definite example gives share -1/4.")


if __name__ == "__main__":
    audit()
