"""Exact coefficient certificate and floating point audit of the signed clock.
Run with Python 3 and NumPy. No data, fitting or random seed required.
"""
from fractions import Fraction as Q
from itertools import combinations_with_replacement
from math import isqrt

import numpy as np


def interval_product(x, y):
    values = [a * b for a in x for b in y]
    return min(values), max(values)


def certify():
    # cos(theta_i+theta_j) has numerator
    # (2-i^2)(2-j^2) - 4 sqrt((i^2-1)(j^2-1)).
    # Bound the square root by exact integer arithmetic, then use
    # inclusion-preserving interval multiplication throughout.
    scale = 10**9
    one = (Q(1), Q(1))
    p = [one]
    roots = []
    for i, j in combinations_with_replacement((2, 3, 4), 2):
        h = isqrt((i*i-1)*(j*j-1)*scale**2)
        c = tuple(Q((2-i*i)*(2-j*j)*scale-4*t, i*i*j*j*scale)
                  for t in (h+1, h))
        assert -1 < c[0] <= c[1] < 1
        assert all(u[1] < c[0] or c[1] < u[0] for u in roots)
        roots.append(c)
        out = [(Q(0), Q(0)) for _ in range(len(p)+2)]
        for a, x in enumerate(p):
            for b, y in enumerate((one, (-2*c[1], -2*c[0]), one)):
                lo, hi = interval_product(x, y)
                l, u = out[a+b]
                out[a+b] = l+lo, u+hi
        p = out
    assert p[1][1] < Q(-96, 100)
    print("6 distinct cosines in (-1,1). Degree-12 linear coefficient < -0.96.")
    # Multiply by 1+z to make every coefficient strictly positive.
    zero = (Q(0), Q(0))
    q = [(x[0]+y[0], x[1]+y[1]) for x, y in zip([zero]+p, p+[zero])]
    assert len(q) == 14 and all(x > Q(39, 1000) for x, y in q)
    assert q == q[::-1]
    print("Exact interval arithmetic: all 14 coefficients > 0.039.")
    return q


def select(n, powers):
    # Chronological sequence B,A,B,A,... . Negative powers start at slot 2.
    a = 1/n
    v = np.array([a, np.sqrt(1-a*a)])
    A = np.diag([1., -1.])
    B = 2*np.outer(v, v)-np.eye(2)
    out = np.zeros((2*len(powers), 2*len(powers)))
    for i, k in enumerate(powers):
        M = np.eye(2)
        for t in range(14):
            if (k >= 0 and t < 2*k) or (k < 0 and 1 <= t <= -2*k):
                M = (B if t % 2 == 0 else A) @ M
        assert np.linalg.norm(M - np.linalg.matrix_power(A@B, k)) < 1e-12
        out[2*i:2*i+2, 2*i:2*i+2] = M
    return out


def main():
    q = certify()
    theta = 2*np.arccos(1/np.array([2., 3., 4.]))
    coeff = [1., 1.]
    for x, y in combinations_with_replacement(theta, 2):
        coeff = np.convolve(coeff, [1., -2*np.cos(x+y), 1.])
    assert all(float(l)-1e-12 <= v <= float(u)+1e-12
               for (l, u), v in zip(q, coeff))
    print("Unnormalized coefficients, first half (symmetric):")
    print(" ".join(f"{v:.8f}" for v in coeff[:7]))
    powers = np.arange(-6, 8)
    clock = np.sqrt(coeff/coeff.sum())
    plus = clock[:, None]*np.exp(1j*np.outer(powers, theta))
    assert np.linalg.norm(plus.T @ plus) < 1e-12
    basis = np.linalg.qr(plus)[0]
    P = basis @ basis.conj().T
    F = 1j*(P-P.conj()) + np.eye(14)-P-P.conj()
    assert np.linalg.norm(F.conj().T @ F - np.eye(14)) < 1e-12
    # Householder gate prepares the clock from its first label.
    w = np.eye(14)[0]-clock
    prep = np.eye(14)-2*np.outer(w, w)/(w@w)
    J = np.array([[0., 1.], [-1., 0.]])
    init = np.eye(28)[:, :2]
    print("14 forward + 14 inverse controlled reflections, 14 clock levels")
    print("n  Frobenius error vs clean J   P(source U | input D')   P(clean U | D')")
    for n in [2, 3, 4, 5, 10, 100]:
        T = select(n, powers) @ np.kron(prep, np.eye(2))
        actual = T.T @ np.kron(F, np.eye(2)) @ T @ init
        err = np.linalg.norm(actual - init@J)
        u = np.linalg.norm(actual[::2, 1])**2
        clean = abs(actual[0, 1])**2
        print(f"{n:3d}  {err:14.6e}            {u:.12f}             {clean:.12f}")
        if n in (2, 3, 4):
            assert err < 1e-11
        else:
            assert clean < 0.999
    eta = np.exp(1j*np.pi/3)
    source = np.diag([1, eta])
    target = np.diag([eta, 1])
    for n in range(2, 101):
        a = 1/n
        b = np.sqrt(1-a*a)
        T = np.array([[a, b], [b, -a]])
        for j in range(3):
            assert abs(abs(T[1, 1])-a**(3**j)) < 1e-12
            T = T @ source @ T.conj().T @ target @ T
    print("Swap variant n=2..100: failure amplitudes verified after 1, 3, 9 swaps.")


if __name__ == "__main__":
    main()
