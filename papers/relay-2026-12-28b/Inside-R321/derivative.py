"""Check the stencil identities of Derivative.md. Python 3 and NumPy, no data files."""
from fractions import Fraction as Q
from itertools import product
from math import comb, factorial

import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")


def c(j):
    return Q(comb(2*j, j), (2*j + 1) * 4**j)


def alpha(r):
    return c(r + 1) / 4**(r + 1)


def multiply(x, y):
    out = {}
    for i, u in x.items():
        for j, v in y.items():
            out[i + j] = out.get(i + j, 0) + u*v
    return out


def check_stencil(r):
    # Laurent stencil, with z = exp(iq) and s = (2 - z - z^-1)/4.
    s = {0: Q(1, 2), 1: Q(-1, 4), -1: Q(-1, 4)}
    a = {0: c(r)}
    for j in range(r - 1, -1, -1):
        a = multiply(a, s)
        a[0] += c(j)
    d = multiply(a, {0: -1, 1: 1})
    assert len(d) == 2*r + 2
    assert all(d[j] == -d[1-j] for j in d)
    for power in range(2*r + 4):
        moment = sum(v * (Q(j) - Q(1, 2))**power for j, v in d.items())
        if power <= 2*r + 2:
            assert moment == int(power == 1)
        else:
            assert (-1)**(r + 1) * moment / factorial(power) == -alpha(r)


def cross(p):
    x, y, z = p
    return np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]])


def symbols(r, q):
    p = 2*np.sin(q/2)
    a = sum(float(c(j)) * (p*p/4)**j for j in range(r+1))
    degree = 2*((r+1)//2)
    scalar = np.prod(sum(comb(2*j, j) * ((1-a)/4)**j for j in range(degree+1)))
    rho = np.prod(a)
    assert np.all(a >= 1) and np.all(a <= np.pi/2)
    assert 1 - 1e-13 <= scalar**2 * rho and scalar <= 1 + 1e-13
    return p, a*p, scalar*rho/a, scalar**2*rho


def check_grid(r, size):
    count = 0
    for index in product(range(-size//2, size//2), repeat=3):
        q = (2*np.pi/size)*np.array(index)
        p, w, f, factor = symbols(r, q)
        fmat = np.diag(f)
        curl = 1j*fmat @ cross(p) @ fmat
        assert np.linalg.norm(curl - 1j*factor*cross(w)) < 1e-12
        assert np.linalg.norm(curl @ w) < 1e-12
        active = np.flatnonzero(p)
        if len(active):
            ratios = (w*f)[active]/p[active]
            assert np.ptp(ratios) < 1e-12
            assert np.linalg.norm(w) >= np.linalg.norm(p) - 1e-12
            assert np.linalg.matrix_rank(curl, tol=1e-10) == 2
            count += 1
        else:
            assert np.array_equal(curl, np.zeros((3, 3)))
    assert count == size**3 - 1
    return count


def transverse(r):
    n = np.array([1., 2., 0.])/np.sqrt(5.)
    b = np.array([2., -1., 0.])/np.sqrt(5.)
    exact = alpha(r)**2 * Q((2 - 2**(2*r+3))**2, 5**(2*r+4))
    ratios = []
    for size in (64, 128, 256):
        t = (2*np.pi/size)*np.sqrt(5.)
        _, w, _, _ = symbols(r, t*n)
        loss = (b @ w / np.linalg.norm(w))**2
        ratios.append(loss/t**(4*r+4)/float(exact))
    assert abs(ratios[-1] - 1) < .005
    return exact, ratios


if __name__ == "__main__":
    print("Exact Laurent moments and full staggered grid with side 8")
    print("r   taps   alpha_r       nonzero rank-two curls")
    for r in range(6):
        check_stencil(r)
        count = check_grid(r, 8)
        print(f"{r}   {2*r+2:4d}   {str(alpha(r)):13s} {count}")
    print("Transverse projector alone, q = (2 pi/L) (1,2,0)")
    print("r   leading power   coefficient      actual / leading for L = 64, 128, 256")
    for r in range(3):
        exact, ratios = transverse(r)
        fmt = "  ".join(f"{ratio:.4f}" for ratio in ratios)
        print(f"{r}   {4*r+4:13d}   {str(exact):16s} {fmt}")
