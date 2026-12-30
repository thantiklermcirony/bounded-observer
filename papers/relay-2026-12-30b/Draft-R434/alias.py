"""Finite swap check of Alias.md. Synthetic, Python 3.11.9 with NumPy."""
import math
from fractions import Fraction
import numpy as np


def U(h, t):
    e, u = np.linalg.eigh(h)
    return (u * np.exp(-1j * t * e)) @ u.conj().T


def norm2(x):
    return np.vdot(x, x).real / len(x)


def checked(A, J, theta):
    # g=1. Direct joint evolution and projection on pointer -X.
    t = theta / 2
    I = np.eye(len(A))
    Z = np.diag([1., -1.])
    p = 0.
    for s in (-1, 1):
        P = (I+s*J)/2
        G = np.kron(np.eye(2), A) + np.kron(Z, J-s*I)
        launch = np.vstack([P, P])/np.sqrt(2)
        read = np.hstack([I, -I])/np.sqrt(2)
        p += norm2(read @ U(G, t) @ launch)
    echo = U(A-J, -t) @ U(A+J, t)
    assert abs(p - norm2(echo-U(J, theta))/4) < 1e-12
    # Column vectorization of L(X) = ((A+J)X - X(A-J))/2.
    L = (np.kron(I, A+J)-np.kron((A-J).T, I))/2
    x, Q = np.linalg.eigh(L)
    mu = np.abs(Q.conj().T @ I.ravel(order="F"))**2 / len(A)
    eta2 = mu @ ((x*x-1)**2/(1+x*x))
    ps = mu @ np.abs(np.exp(-1j*theta*x)-np.cos(theta)+1j*x*np.sin(theta))**2/4
    assert abs(ps-p) < 1e-12
    c = abs(math.cos(theta))
    factor = (1-c)**2/4 if c >= .5 else (1-2*c*c)/8
    assert p+1e-12 >= eta2*factor >= eta2*math.sin(theta)**4/16 - 1e-12
    return eta2, p


def main():
    J = np.eye(4)[[0, 2, 1, 3]]
    Z = np.diag([1., -1.])
    X = np.array([[0., 1.], [1., 0.]])
    r = 1.5
    a = math.sqrt(r*r-1)
    A = np.kron(a*Z, np.eye(2))
    node = 4*math.pi
    assert checked(A, J, node)[1] < 1e-25
    V = U(a*Z, math.pi/(2*a))
    assert abs(norm2(V.conj().T @ X @ V-X)-4) < 1e-12
    print("Exact blind-time example, free X error 2")
    b, c = Fraction(14142, 10000), Fraction(17320, 10000)
    assert b*b < 2 and c*c < 3
    assert 2-c*(5+2*b)/9-b/3 < Fraction(5, 208)
    eta2, p = checked(A, J, node+math.pi/6)
    assert abs(eta2-5/13) < 1e-12 and 8*p < eta2/16
    print(f"At 4pi+pi/6, p {p:.9f}, rejected 1/8 floor {eta2/128:.9f}")
    print("offset     p/(eta^2 sin^4)     predicted limit")
    for offset in (.2, .1, .05, .025, .0125):
        eta2, p = checked(A, J, node+offset)
        ratio = p/(eta2*math.sin(offset)**4)
        print(f"{offset:6.4f}     {ratio:.8f}            {(1+r*r)/32:.8f}")
    assert abs(ratio-(1+r*r)/32) < 1e-5

    rng = np.random.default_rng(434)
    for _ in range(100):
        R = rng.standard_normal((4, 4)) + 1j*rng.standard_normal((4, 4))
        checked((R+R.conj().T)/2, J, rng.uniform(.01, 20))
    print("100 additional complex Hermitian cases passed")


if __name__ == "__main__":
    main()
