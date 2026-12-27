"""R298. Fixed symmetric channels, one final measurement. See Modes.md."""

from fractions import Fraction as F
from math import sqrt

import numpy as np


def close(x, y, tol=3e-13):
    assert np.max(np.abs(np.asarray(x) - np.asarray(y))) < tol


def odds(p):
    return p / (1-p)


def table(T, n, kmax):
    """Forward and reverse uniform starts, no intermediate sector reset."""
    N = len(T)
    m = N-n
    close(T, T.T)
    close(T.sum(axis=0), 1)
    assert T.min() >= 0
    Q = np.arange(N) >= n
    p, q = (~Q)/n, Q/m
    B = Q-m/N
    lam, V = np.linalg.eigh(T)
    weights = (V.T @ B)**2 / (B @ B)
    close(sum(weights), 1)
    rows = []
    for j in range(1, kmax+1):
        p, q = T @ p, T @ q
        E, A = sum(p[n:]), sum(q[:n])
        close(E*n/m, A)
        close(1-E-A, weights @ (lam**j))
        if j == 2:
            close(1-E-A, np.linalg.norm(T @ B)**2 / (B @ B))
        if j == 4:
            close(E-rows[1], (m/N)*(weights @ (lam**2*(1-lam**2))))
        rows.append(E)
    return np.array(rows)


def mixed_blocks():
    """Every component has both sectors, yet the inferred counts are wrong."""
    configs = [[(15, 5), (5, 5)], [(7, 2), (3, 3)], [(14, 1), (6, 4)]]
    observed = []
    for blocks in configs:
        n, m = map(sum, zip(*blocks))
        T = np.zeros((n+m, n+m))
        i, j = 0, n
        for a, b in blocks:
            group = np.r_[i:i+a, j:j+b]
            T[np.ix_(group, group)] = 1/(a+b)
            i, j = i+a, j+b
        close(T @ T, T)
        E = sum(F(a*b, a+b) for a, b in blocks)/n
        close(table(T, n, 12), float(E))
        observed.append(odds(E))
        assert odds(E) < F(m, n)
        print(f"All lengths  true {m}/{n}  odds {odds(E)}  reverse {E*n/m}")
    assert observed == [F(5, 11), F(11, 25), F(1, 5)]
    assert observed[0]*observed[1] == observed[2]


def alternating():
    """Independent direct sums of swaps, identity contacts and complete mixing."""
    out = []
    for n, m, swap, keep in [(180, 90, 24, 12), (90, 45, 0, 0), (180, 45, 16, 4)]:
        # swap and keep count Q labels. Each block has the whole edge's ratio.
        d = n//m
        assert d*m == n
        T = np.eye(n+m)
        for i in range(swap):
            T[[i, n+i]] = T[[n+i, i]]
        t = swap+keep
        active = np.r_[d*t:n, n+t:n+m]
        T[np.ix_(active, active)] = 1/len(active)
        p = table(T, n, 10)
        close(p[::2], m/(m+n))
        close(p[1::2], p[1])
        out.append(odds(p))
    close(out[0]*out[1], out[2])
    close(np.array(out)[:, 1], [.25, .5, .125])
    print("Alternating   odds q,r,s  odd  1/2,1/2,1/4   even  1/4,1/2,1/8")


def nodes(z, endpoints):
    # m = 1 strictly interior squared mode. For both endpoints fixed, the
    # first three moments are w*x^j + h. Otherwise the first two are w*x^j.
    def f(a, t):
        return (1-t)/(1+a*t)

    a, b, c = [f(.5, sqrt(f(.25, z**(2*k)))) for k in (1, 2, 3)]
    if endpoints:
        x = (b-c)/(a-b)
        w = (a-b)/(x*(1-x))
        h = a-w*x
    else:
        x = b/a
        w = a/x
        h = 0
    assert 0 < x < z*z and 0 < w < 1-h and h >= 0
    return x, w, h


def finite_cutoff(endpoints):
    """Realize both sharp examples as fixed finite symmetric transitions."""
    if endpoints:
        # One frozen copy out of 200, evaluated by direct-sum compression.
        lo, hi = .64, .66
        assert nodes(lo, True)[2] < 1/200 < nodes(hi, True)[2]
        for _ in range(52):
            z = (lo+hi)/2
            if nodes(z, True)[2] < 1/200:
                lo = z
            else:
                hi = z
    else:
        z = .6
    x, w, h = nodes(z, endpoints)
    close(h, .005 if endpoints else 0)
    h = .005 if endpoints else 0.
    t = w/(1-h)
    B = np.array([-1., -1., 2.])/sqrt(6)
    C = np.array([1., -1., 0.])/sqrt(2)
    v = sqrt(t)*B+sqrt(1-t)*C
    split = np.ones((3, 3))/3+sqrt(x)*np.outer(v, v)
    direct = z*np.eye(5)+(1-z)*np.ones((5, 5))/5
    assert min(split.min(), direct.min()) > 0
    # Ratios 4:2:1 in one copy, repeated 200 times if using a frozen part.
    # Direct edge can equivalently depolarize across the full scaled space.
    q = (1-h)*table(np.kron(split, np.ones((2, 2))/2), 4, 8)
    r = (1-h)*table(split, 2, 8)
    s = table(direct, 4, 8)
    close(q, r)
    assert q[3]-q[1] > .01
    D = (odds(s)-odds(q)*odds(r))[1::2]
    i = 3 if endpoints else 2
    close(D[:i], 0)
    assert (1 if endpoints else -1)*D[i] > 1e-6
    print(f"Frozen weight {h:.3f}  z {z:.9f}  passes 2 to {2*i} even  "
          f"D({2*i+2}) {D[i]:+.9f}")


if __name__ == "__main__":
    mixed_blocks()
    alternating()
    finite_cutoff(False)
    finite_cutoff(True)
