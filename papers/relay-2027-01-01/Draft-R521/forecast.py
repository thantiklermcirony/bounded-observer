"""Finite checks for the Brier forecast bound. Run python -B forecast.py.

P is a complete law on ordered words in lexicographic order. There is no
stationarity or latent-variable assumption in check(). Only NumPy is needed.
"""
from math import sqrt
import numpy as np

TOL = 5.e-11


def tv(p, q):
    return .5 * np.abs(p - q).sum()


def close(x, y):
    np.testing.assert_allclose(x, y, rtol=TOL, atol=TOL)


def check(P, a, L, h):
    N = L + h - 1
    assert a >= 2 and L >= 1 and h >= 1
    P = np.asarray(P, dtype=float).reshape(-1)
    assert P.size == a**N and min(P) >= 0
    close(P.sum(), 1.)
    p = [None]*(N+1)
    p[N] = P
    for i in range(N-1, -1, -1):
        p[i] = p[i+1].reshape(-1, a).sum(axis=1)
    # Columns index suffix words. Null suffixes predict the last letter.
    joint = [row.reshape(a, -1) for row in p[1:]]
    mu = [x.sum(axis=0) for x in joint]
    f, B = [], []
    for x, mass in zip(joint, mu):
        pred = np.zeros_like(x)
        pred[-1, :] = 1.
        np.divide(x, mass, out=pred, where=mass > 0)
        close(pred.sum(axis=0), 1.)
        f.append(pred)
        loss = 1 - 2*pred + (pred**2).sum(axis=0)
        B.append((x*loss).sum())
    B = np.array(B)
    assert B.min() >= -TOL and B[0] <= 1 - 1/a + TOL
    assert np.all(np.diff(B) <= TOL)
    sigma = max(tv(p[t], mu[t]) for t in range(N))
    eps = max((tv(joint[t], p[t+2].reshape(a, a, -1).sum(axis=1))
               for t in range(N-1)), default=0.)

    excess = np.zeros((L, h))
    mixture = np.zeros(a**h)
    for t in range(L):
        # powers[r] has columns f_t(z) tensor-powered r times.
        powers = [np.ones((1, a**t))]
        for _ in range(h):
            powers.append((powers[-1][:, None, :]*f[t][None, :, :]).reshape(-1, a**t))
        prev = powers[h] @ mu[t]
        mixture += prev/L
        for j in range(h):
            n = t+j
            # Brier excess under the longer suffix, keeping its last t symbols.
            short = f[t][:, None, :]
            long = f[n].reshape(a, a**j, a**t)
            cost = ((short-long)**2).sum(axis=0)
            excess[t, j] = (cost*mu[n].reshape(a**j, a**t)).sum()
            reduced = joint[n].reshape(a, a**j, a**t).sum(axis=1)
            assert tv(reduced, joint[t]) <= j*eps + TOL
            losses = 1 - 2*f[t] + (f[t]**2).sum(axis=0)
            close(excess[t, j], (reduced*losses).sum()-B[n])
            assert excess[t, j] <= B[t]-B[n]+2*j*eps + TOL
            # Hybrid with j+1 actual letters following the forecast letters.
            actual = p[n+1].reshape(a**(j+1), a**t)
            nxt = (powers[h-j-1] @ actual.T).reshape(-1)
            allowance = 0. if j == 0 else sigma + .5*sqrt(a*excess[t, j])
            assert tv(nxt, prev) <= allowance + TOL
            prev = nxt
        close(prev, p[h])

    unit = (1-1/a)/L + 2*eps
    assert np.all(excess.mean(axis=0) <= np.arange(h)*unit + TOL)
    bound = (h-1)*sigma + .5*sqrt(a*unit)*sum(sqrt(j) for j in range(1, h))
    error = tv(p[h], mixture)
    close(mixture.sum(), 1.)
    assert error <= bound + TOL
    return np.array([sigma, eps, error, bound]), excess


def iid(prob, n):
    out = np.ones(1)
    for _ in range(n):
        out = np.kron(out, prob)
    return out


def switching(flip, n):
    law = np.array([.5, .5])
    trans = np.array([[1-flip, flip], [flip, 1-flip]])
    for _ in range(n-1):
        law = (law[:, None]*trans[np.arange(len(law)) % 2]).ravel()
    return law


def report(label, result):
    print(f"{label:23s}" + " ".join(f"{x:.8f}" for x in result))


def main():
    print("case                   sigma      epsilon    TV         bound")
    L, h = 9, 2
    n = L+h-1
    law = .5*iid([0., 1.], n)+.5*iid([1., 0.], n)
    v, _ = check(law, 2, L, h)
    close(v[:3], [0., 0., .5/L])
    report("two constant laws", v)

    law = .4*iid([1., 0., 0.], 8)+.6*iid([0., .3, .7], 8)
    v, _ = check(law, 3, 6, 3)
    close(v[:2], 0.)
    report("ternary mixture", v)

    flip = 1/128
    v, _ = check(switching(flip, n), 2, L, h)
    close(v[:2], [0., flip*(1-2*flip)])
    report("stationary switching", v)

    law = np.kron([.51, .49], iid([.62, .38], n-1))
    v, _ = check(law, 2, L, h)
    close(v[:3], [.11, 0., .11])
    report("first letter differs", v)

    # X2 copies X1. X3 flips with probability d. Both Brier risks vanish.
    # The shorter forecast is wrong on a fraction d of the shifted suffixes.
    d = 1/16
    for first in ([.5, .5], [1., 0.]):
        law = np.zeros((2, 2, 2))
        for i in range(2):
            law[i, i, i] = first[i]*(1-d)
            law[i, i, 1-i] = first[i]*d
        v, excess = check(law, 2, 2, 2)
        close(v[:2], d)
        close(excess[1, 1], 2*d)
    report("sharp drift penalty", v)
    print("Brier excess equals 2 epsilon with both supported and null suffixes")

    rng = np.random.default_rng(521)
    count = 0
    for a, L, h in [(2, 1, 1), (2, 1, 4), (2, 6, 4), (3, 5, 3), (4, 4, 3)]:
        for keep in (1., .25, .025):
            for _ in range(8):
                law = rng.exponential(size=a**(L+h-1))
                if keep < 1:
                    law[rng.random(len(law)) > keep] = 0.
                    if not law.any():
                        law[0] = 1.
                check(law/law.sum(), a, L, h)
                count += 1
    print(f"{count} arbitrary dense and sparse laws passed all hybrid and risk checks")


if __name__ == "__main__":
    main()
