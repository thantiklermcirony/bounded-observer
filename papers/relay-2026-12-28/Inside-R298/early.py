"""R298. Two early looks, continuous finite contacts and no reset.
Run with Python and NumPy. The examples and trial counts are synthetic.
"""

from fractions import Fraction as F
from math import acos, cos, exp, factorial, pi, sin, sqrt

import numpy as np


def close(x, y):
    np.testing.assert_allclose(x, y, atol=4e-12, rtol=0.)


def odds(p):
    return p / (1 - p)


def prob(u):
    return u / (1 + u)


def gain(g, u):
    return g / (1 - (g - 1)*u)


def upper(a, u):
    kappa = 1/a - 1
    return 4*(1 - kappa*u) / ((1 - u)**2 + 4*kappa*u**2)


def two_times(K, n):
    """Power the same unitary, independently check gap and subspace proofs."""
    m, a = len(K) - n, (len(K) - n)/n
    close(K, K.conj().T)
    e, V = np.linalg.eigh(K)
    B = e[-1] - e[0]
    assert B <= pi + 1.e-12 and 0 < a < 1
    U = (V * np.exp(-1j*e)) @ V.conj().T
    U2 = U @ U
    p, p2 = (np.linalg.norm(T[n:, :n])**2 / n for T in (U, U2))
    gaps = e[:, None] - e
    weights = abs(V[:n].conj().T @ V[:n])**2 / n
    close([p, p2], [np.sum(weights*(1-np.cos(j*gaps))) for j in (1, 2)])
    sv = np.linalg.svd(U2[n:, n:], compute_uv=False)
    close(np.sum(sv**2), m - n*p2)
    assert 2*(m-n*p) <= m + sum(sv) + 1.e-11
    assert p <= a*sin(B/2)**2 + 1.e-12
    assert p2 >= 4*p*cos(B/2)**2 - 1.e-12
    assert p2 <= (4*p*(1-p/a) if p <= a/2 else a) + 1.e-12
    assert p2 <= 4*p*(1-2*p/(1+a)) + 1.e-12
    if p > 0:
        assert p2 < 4*p*(1-p) + 1.e-12
    return p, p2


def pairs(n, m, theta, lam):
    D = np.array([[sqrt(1-lam), sqrt(lam)], [sqrt(lam), -sqrt(1-lam)]])
    K = np.zeros((m+n, m+n))
    for i in range(m):
        j = [i, i+n]
        K[np.ix_(j, j)] = D * theta / 2
    p = two_times(K, n)
    close(p, [(m/n)*lam*sin(k*theta/2)**2 for k in (1, 2)])
    return np.array(p)


def sweep():
    rng = np.random.default_rng(298)
    count = 0
    for n in range(2, 9):
        for m in range(1, n):
            a = m/n
            for B in (.1, .7, pi/2, 1.7, 2.7, pi):
                for _ in range(5):
                    M = rng.normal(size=(2, n+m, n+m))
                    A = M[0] + 1j*M[1]
                    H = A + A.conj().T
                    two_times(B * H / np.ptp(np.linalg.eigvalsh(H)), n)
                    count += 1
                p = .9*a*min(.5, sin(B/2)**2)
                lo, hi = 4*cos(B/2)**2, 4*(1-p/a)
                for h in [lo, (lo+hi)/2, hi]:
                    theta = 2*acos(sqrt(h)/2)
                    assert theta <= B + 1.e-12
                    lam = p / (a*sin(theta/2)**2)
                    assert 0 < lam <= 1 + 1.e-12
                    result = pairs(n, m, theta, min(lam, 1.))
                    close(result, [p, p*h])
                    u = odds(p)
                    close([odds(lo*p)/u, odds(hi*p)/u], [gain(lo, u), upper(a, u)])
    print(f"Complex Hermitian checks {count}, paired checks {count//5*3}")
    # Q is the third basis vector. Its generator weights are 1/4,1/2,1/4.
    V = np.array([[1/sqrt(2), 0, -1/sqrt(2)], [.5, -1/sqrt(2), .5],
                  [.5, 1/sqrt(2), .5]])
    close(V @ V.T, np.eye(3))
    p, p2 = two_times(V @ np.diag([-pi/2, 0, pi/2]) @ V.T, 2)
    close([p, p2], [.375, .5])
    assert p2 > 4*p*(1-p/.5) + .12
    print(f"Beyond half of a   p={p:.3f}   p2={p2:.3f}   quadratic={4*p*(1-p/.5):.3f}")


def sharpness():
    print("Exact rational tests with x=y=w and q=r=(k-1)/k")
    print("     w       B_star       B_trial           k")
    for w in [F(1, 10000), F(1, 100), F(1, 4), F(1, 2), F(9, 10), F(99, 100),
              F(1), F(101, 100), F(3, 2), F(173, 100), F(174, 100), F(2), F(10)]:
        z = w*w
        cross = 2*(1+w)/(abs(1-z)+2*w)
        cap = 4/(1+max(w, z))
        crit = cross if z <= 3 else 4/(1+z)
        assert crit == min(cross, cap)
        if z <= 3 and w != 1:
            assert 1 < crit < 2 and gain(crit, w)**2 == 4/(1-z)**2
        g = crit - min(crit, 2-crit if w != 1 else F(1))/100
        assert 0 < g < crit
        if w != 1:
            assert gain(g, w)**2 < 4/(1-z)**2 < (4/(1-w)**2)**2
        k = 2
        while True:
            q = F(k-1, k)
            # Squared comparisons keep the feasibility proof rational.
            if (prob(w) <= q*(1-g/4) and prob(z) <= q*q*(1-g/4)
                    and gain(g, w)**2 < upper(q*q, z) < upper(q, w)**2):
                break
            k *= 2
            assert k <= 2**40
        assert gain(g, z) <= upper(q*q, z)
        # Evaluate the two-dimensional blocks without allocating k^2 copies.
        direct = upper(q*q, z)
        for a, x, gamma in [(q, w, sqrt(direct)), (q*q, z, direct)]:
            p, p2 = prob(x), prob(x*gamma)
            h = p2/p
            lam = p/(a*(1-h/4))
            assert float(g)-1.e-11 <= h < 4 and 0 < lam <= 1+1.e-11
            theta = 2*acos(sqrt(h)/2)
            close([float(p), float(p2)], [float(a*lam)*sin(j*theta/2)**2 for j in (1, 2)])
        print(f"{float(w):7.4f}  {2*acos(sqrt(crit)/2):11.8f}   "
              f"{2*acos(sqrt(g)/2):11.8f}   {k:9d}")
        if w < 1:
            limit = 4*z*(2*w+z)/(1-z)**2
            assert limit == 4*z/(1-w)**2 - 4*z/(1-z)**2
            while prob(w) > F(k-1, 2*k) or prob(z) > F(k-1, k)**2/2:
                k *= 2
            misses = [z*(gain(F(2), w)**2-upper(F(j-1, j)**2, z))
                      for j in (k, k*10, k*100)]
            assert misses[0] > misses[1] > misses[2] > limit


def sample():
    q = pairs(25, 20, acos(-.25), 2/3)
    r = pairs(20, 16, acos(-.25), 2/3)
    s = pairs(25, 16, acos(.25), 5/6)
    close(np.stack([q, r, s]), [[1/3, .5], [1/3, .5], [.2, .5]])
    close(odds(q)*odds(r), odds(s))
    print("Explicit dimensions 25,20,16")
    for i in range(2):
        print(f"  {i+1}t   p_q={q[i]:.8f}   p_r={r[i]:.8f}   "
              f"p_s={s[i]:.8f}   D={odds(s[i])-odds(q[i])*odds(r[i]):.8f}".replace("-0.00000000","0.00000000"))
    v, h = F(23, 100), F(26, 100)
    floor = 4*v/(1-sqrt(v))**2 - 4*h/(1-h)**2
    # Verify this rounded lower certificate by squaring positive rationals.
    goal = F(14977, 10000) + 4*h/(1-h)**2
    assert 0 < (1+v-4*v/goal)**2 < 4*v
    a, b = F(31, 100), F(22, 100)
    miss = odds(2*a)**2 - odds(4*b*(1-b))
    assert miss > F(4732, 10000)
    N, err = 36000, F(1, 100)
    assert F(1, 3)-F(32, 100) >= err and F(21, 100)-F(1, 5) >= err
    power = 2*N*err**2
    assert power == F(36, 5) and sum(power**i/factorial(i) for i in range(25)) > 1000
    fail = exp(-power)
    print(f"Tolerance lower bound {floor:.8f}, rate-based bound {float(miss):.8f}")
    print(f"Projected false rejection <= {fail:.8f}, power >= {1-3*fail:.8f}")


if __name__ == "__main__":
    sweep()
    sharpness()
    sample()
