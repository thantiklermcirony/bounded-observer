"""First records for the stay clock. Finite evolution and candidate weak limits."""

from math import cos, pi, sin, sqrt
import os

if __name__ == "__main__":
    for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
        os.environ[key] = "1"

import numpy as np


A, B = .6, .8
DEADLINE = 3


def coin(c):
    s = sqrt(1-c*c)
    return np.array([[c, s], [s, -c]])


def hits(L, h, adjacent, real=True):
    """Evolve one arm, retaining all survivor sites including any crossings."""
    lam = h / (2*L)
    C = np.kron(coin(A), coin(B))
    dtype = float if real else complex
    T = DEADLINE*L
    # RR, RL, LR, LL. Site indices i,j give x1=-L-t+i, x2=L-t+2j.
    state = np.zeros((4, 1, 1), dtype=dtype)
    state[0] = 1.
    amp, tags = [], []
    # In real coordinates the omitted phase is i^parity of the first index.
    # A stay switches parity. The factor i of the stay then gives +1 or -1.
    odd = np.arange(2*T+1) % 2
    gain = sin(lam) * ((1-2*odd) if real else 1j*np.ones(2*T+1))
    for t in range(1, T+1):
        n = 2*t-1
        y = (C @ state.reshape(4, -1)).reshape(4, n, t)
        state = np.zeros((4, n+2, t+1), dtype=dtype)
        for r in range(4):
            di = 2 if r < 2 else 0
            dj = 1-r%2
            row = state[r, :, dj:dj+t]
            row[di:di+n] = cos(lam)*y[r]
            # The stay matrix swaps the two first-coin output rows.
            if lam:
                row[1:n+1] += gain[:n, None]*y[r ^ 2]
        if t < L:
            continue
        j = np.arange(t-L+1)
        for d in range(1+int(adjacent)):
            i = 2*(L+j)-d
            m = L-t+2*j
            assert np.array_equal(m-(-L-t+i), np.full(j.size, d))
            out = state[:, i, j].copy()
            if adjacent:
                # Survivors were at d >= 2. The second walker must step left.
                assert not out[[0, 2]].any()
                if d == 0:
                    assert not out[3].any()
            amp.append(out)
            tags.append(np.array([np.full(j.size, t), m, np.full(j.size, d)]))
            state[:, i, j] = 0.
    y = np.concatenate(amp, axis=1)
    t, m, d = np.concatenate(tags, axis=1)
    assert abs(np.sum(abs(y)**2) + np.sum(abs(state)**2) - 1.) < 3e-12
    if real:
        y = y * np.where(d == 0, 1., 1j)
    return y, t, m, d


def finite(L, h, adjacent):
    plus, t, m, d = hits(L, h, adjacent)
    # Parity gives the complete second arm, even at a later vertex hit.
    minus = (1-2*d)*plus
    if L <= 12:
        # Also propagate the two signs in ordinary complex coordinates.
        for sign, predicted in ((1, plus), (-1, minus)):
            arm, *indices = hits(L, sign*h, adjacent, real=False)
            np.testing.assert_array_equal(indices, [t, m, d])
            np.testing.assert_allclose(arm, predicted, atol=1e-13, rtol=0)
        if L == 8 and h in (pi/2, pi/4) and not adjacent:
            # An LR arrival at a vertex certifies a return from d < 0.
            assert np.sum(abs(plus[2])**2) > 1e-12
    p = .5*np.sum(abs(plus)**2 + abs(minus)**2, axis=0)
    q = np.sum(minus.conj()*plus, axis=0)
    moments = np.array([np.ones_like(t), t/L, m/L])
    P, Q, odd = moments @ p, moments @ q, moments @ (p*d)
    np.testing.assert_allclose(P - 2*odd, Q, atol=2e-14, rtol=0)
    return np.array([P, Q.real, Q.imag, odd])


def angular(h, n):
    """R263 incoming measure for RR, times the proposed stay phase weights."""
    threshold = 2/DEADLINE
    assert abs(A-B) < threshold < A+B

    def angle(c, v):
        return np.arccos(np.clip(v*sqrt(1-c*c)/(c*np.sqrt(1-v*v)), -1, 1))

    x, w = np.polynomial.legendre.leggauss(n)
    x, w = (1+x)/2, w/2
    top = angle(A, threshold-B)
    # u decreases from A, v increases from -B. Smooth the shrinking cap.
    k = top*(1-x[:, None]**2)
    u = A*np.cos(k)/np.sqrt(1-(A*np.sin(k))**2)
    cap = angle(B, threshold-u)
    l = cap*x
    v = -B*np.cos(l)/np.sqrt(1-(B*np.sin(l))**2)
    assert (u-v > threshold).all()
    tau, site = 2/(u-v), (u+v)/(u-v)
    kernel = 2*(u-v)/((1+u)*(1-v))
    weight = (2*top*x*w)[:, None]*cap*w*kernel*(1+u)*(1+v)/pi**2
    phase = np.cos(h*tau*np.sqrt(1-u*u))
    f = np.array([np.ones_like(tau), tau, site])
    P = np.sum(f*weight, axis=(1, 2))
    X = np.sum(f*weight*phase, axis=(1, 2))
    return np.array([P, X, np.zeros(3), (P-X)/2])


def show(name, values):
    p, x, y, odd = values
    row = [p[0], x[0]/p[0], y[0]/p[0], odd[0], *p[1:], *x[1:]]
    print(f"{name:12s}", *(f"{v:11.7f}" for v in row))


def main():
    print("RR at (-L,L)   a=0.6 b=0.8   T=3L   controls +/- h/(2L)")
    print("wide removes d=0,1   vertex removes d=0 only   m=x2")
    print("X|P and Y|P are conditional. Other columns are unnormalized.")
    print("Targets are integral predictions for comparison, not finite identities.")
    print("L  detector            P         X|P         Y|P         odd"
          "      P[t/L]      P[m/L]      X[t/L]      X[m/L]")
    for h in (0., pi/2, pi/4):
        print(f"h/pi={h/pi:g}")
        target = angular(h, 80)
        np.testing.assert_allclose(target, angular(h, 48), atol=2e-11, rtol=0)
        even = .5*(target[0]+target[1])
        vtarget = np.array([even, even, np.zeros(3), np.zeros(3)])
        for L in (8, 16, 32, 64, 80, 96):
            wide = finite(L, h, True)
            if h or L == 8:
                vertex = finite(L, h, False)
            if not h:
                assert not wide[3].any()
                if L == 8:
                    np.testing.assert_allclose(wide, vertex, atol=1e-14, rtol=0)
            show(f"{L:2d} wide", wide)
            if h:
                show(f"{L:2d} vertex", vertex)
        show("target wide", target)
        if h:
            show("target vertex", vtarget)
    print("PASS  norm accounting and small complex two-arm checks")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    main()
