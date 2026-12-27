"""Two stay clocks at first contact. Direct propagation and angular predictions."""

from math import asin, cos, pi, sin, sqrt
import os

if __name__ == "__main__":
    for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
        os.environ[key] = "1"

import numpy as np


A, B = .6, .8
H1, H2 = pi/2, pi/3


def coin(c):
    s = sqrt(1-c*c)
    return np.array([[c, s], [s, -c]])


def one_arm(L, wide):
    """Both controls positive. Physical phase is i**((i%2)+(j%2))."""
    T = 3*L
    lam, mu = H1/(2*L), H2/(2*L)
    C = np.kron(coin(A), coin(B))
    parity = 1 - 2*(np.arange(2*T+1) % 2)
    a, b = cos(lam), cos(mu)
    sx, sy = sin(lam)*parity, sin(mu)*parity
    # x1=-L-t+i, x2=L-t+j. Separate the two shifts after the joint coin.
    state = np.zeros((4, 1, 1))
    state[0] = 1.
    out, columns = [], []
    for t in range(1, T+1):
        n = 2*t-1
        z = (C @ state.reshape(4, -1)).reshape(4, n, n)
        half = np.zeros((4, n+2, n))
        for r in range(4):
            i = 2 if r < 2 else 0
            half[r, i:i+n] = a*z[r]
            half[r, 1:n+1] += sx[:n, None]*z[r ^ 2]
        state = np.zeros((4, n+2, n+2))
        for r in range(4):
            j = 2 if r % 2 == 0 else 0
            state[r, :, j:j+n] = b*half[r]
            state[r, :, 1:n+1] += sy[None, :n]*half[r ^ 1]
        if t < L:
            continue
        for d in range(1+int(wide)):
            j = np.arange(2*(t-L)+d+1)
            i = 2*L+j-d
            m = L-t+j
            assert np.all(m-(-L-t+i) == d)
            h = state[:, i, j]
            if wide:
                assert not h[2].any()
                if d == 0:
                    assert not h[[0, 3]].any()
            out.append(h*(1j**(i % 2 + j % 2)))
            columns.append(np.array([np.full(j.size, t), m, np.full(j.size, d), i, j]))
            state[:, i, j] = 0.
    amplitudes = np.concatenate(out, axis=1)
    assert abs(np.sum(abs(amplitudes)**2) + np.sum(state*state) - 1.) < 5e-12
    return amplitudes, np.concatenate(columns, axis=1)


def complex_arm(L, wide, sign1, sign2):
    """Independent small calculation with three explicit shift blocks per walker."""
    def blocks(c, lam):
        r, l = coin(c)
        return ((1, cos(lam)*np.outer([1, 0], r)),
                (0, 1j*sin(lam)*np.array([l, r])),
                (-1, cos(lam)*np.outer([0, 1], l)))

    steps = [(u, v, np.kron(x, y))
             for u, x in blocks(A, sign1*H1/(2*L))
             for v, y in blocks(B, sign2*H2/(2*L))]
    state = {(-L, L): np.array([1., 0., 0., 0.])}
    result = {}
    for t in range(1, 3*L+1):
        next_state = {}
        for (x, y), vector in state.items():
            for u, v, step in steps:
                key = (x+u, y+v)
                next_state.setdefault(key, np.zeros(4, complex))[:] += step @ vector
        state = {}
        for (x, y), vector in next_state.items():
            if y == x or (wide and y == x+1):
                result[t, y, y-x] = vector
            else:
                state[x, y] = vector
    return result


def finite(L, wide):
    y, (t, m, d, i, j) = one_arm(L, wide)
    # Outcome index 0,1,2,3 for ++,+-,-+,-- in the joint X basis.
    index = 2*(i % 2) + j % 2
    assert np.array_equal((-1)**(i % 2+j % 2), (-1)**d)
    p = np.sum(abs(y)**2, axis=0)
    if L <= 4:
        transformed = np.zeros((4, *y.shape), complex)
        for s in (1, -1):
            for r in (1, -1):
                direct = complex_arm(L, wide, s, r)
                assert len(direct) == len(t)
                actual = np.stack([direct[key] for key in zip(t, m, d)], axis=1)
                predicted = y * (s**(i % 2) * r**(j % 2))
                np.testing.assert_allclose(actual, predicted, atol=1e-13, rtol=0)
                # Sign ordering (+,-) on each control before the Hadamards.
                for k, coeff in enumerate((1, r, s, r*s)):
                    transformed[k] += coeff*actual/4
        for k in range(4):
            np.testing.assert_allclose(transformed[k], y*(index == k), atol=1e-13, rtol=0)
        if not wide:
            assert np.sum(abs(y[2])**2) > 1e-12  # returns from reversed order
    moments = np.array([np.ones_like(p), t/L, m/L])
    result = np.array([moments @ (p*(index == k)) for k in range(4)])
    if not wide:
        assert not result[[1, 2]].any()
    return result


def integral(n):
    """Use u=a sin(alpha), v=b sin(beta) for the two R263 scalar densities."""
    x, w = np.polynomial.legendre.leggauss(n)
    x, w = (x+1)/2, w/2
    lower = asin((2/3-B)/A)
    width = pi/2-lower
    alpha = (lower+width*x*x)[:, None]
    u = A*np.sin(alpha)
    span = pi/2+np.arcsin((u-2/3)/B)
    beta = -pi/2 + span*x
    v = B*np.sin(beta)
    assert (u-v > 2/3).all()
    tau, site = 2/(u-v), (u+v)/(u-v)
    base = (2*width*x*w)[:, None]*span*w*sqrt((1-A*A)*(1-B*B))/pi**2
    density = base*(1+u)*(1+v)/((1-u*u)*(1-v*v))
    mass = density*2*(u-v)/((1+u)*(1-v))
    p = np.cos(.5*H1*tau*np.sqrt(1-u*u))**2
    q = np.cos(.5*H2*tau*np.sqrt(1-v*v))**2
    f = np.array([np.ones_like(tau), tau, site])
    result = np.array([np.sum(f*mass*h, axis=(1, 2))
                       for h in (p*q, p*(1-q), (1-p)*q, (1-p)*(1-q))])
    np.testing.assert_allclose(result.sum(axis=0), np.sum(f*mass, axis=(1, 2)),
                               atol=1e-14, rtol=0)
    return result


def show(label, values, target):
    mass = values[:, 0]
    err = np.max(abs(values-target), axis=0)
    print(f"{label:12s}", *(f"{v:11.8f}" for v in (*mass, mass.sum(), *err)))


def main():
    wide = integral(80)
    np.testing.assert_allclose(wide, integral(48), atol=2e-12, rtol=0)
    vertex = wide.copy()
    vertex[[1, 2]] = 0.
    print("Two stay clocks, RR at (-L,L), coins .6 and .8, T=3L, h1=pi/2, h2=pi/3")
    print("Wide removes gaps 0 and 1. Vertex removes only gap 0 and retains crossings.")
    print("Masses per launch. Last three columns are maximum absolute discrepancies")
    print("over the four outcomes for mass, t/L and x2/L unnormalized moments.")
    print("L detector            ++          +-          -+          --       total"
          "      err[1]    err[t/L]   err[x2/L]")
    for L in (4, 8, 16, 32, 48, 64, 96):
        for flag, name, goal in ((True, "wide", wide), (False, "vertex", vertex)):
            result = finite(L, flag)
            show(f"{L:2d} {name}", result, goal)
            if L >= 64:
                assert np.max(abs(result-goal)) < .002
    show("target wide", wide, wide)
    show("target vtx", vertex, vertex)
    print("PASS  norm, exact parity, small four-arm amplitudes and joint X projection")
    print("Targets are predictions for the scaled limit, not finite equalities.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    main()
