"""R483. Ensemble sign limits and independent double-bundle readout."""
from fractions import Fraction as F
from functools import reduce
from itertools import product
from math import cos, pi, prod
import numpy as np


def blend(p, a, b):
    assert 0 <= p <= 1
    return tuple(p*x + (1-p)*y for x, y in zip(a, b))


def exact():
    # Coordinates S, T and K. The orthogonal shifted example is rational in even D.
    count = 0
    for d in range(2, 65):
        ell = d**3 - d
        a = (3*d*d, d**3, d)
        b = (F(3*(d*d + 3*(d%2)), 4), F(-d**3 + 9*d*(d%2), 8), d)
        assert b[1] - d == d*(b[0]-d*d-2)/2
        p = F(d*d+2-b[0])/(a[0]-b[0])
        assert blend(p, a, b) == (d*d+2, d, d)
        if d >= 3:
            c = (0, 0, d)
            if d % 2 == 0:
                zero = blend(F(1, 2), (0, 0, -d), c)
                assert zero == (0, 0, 0)
        if d % 2:
            continue
        w = (0, 0, -d)
        first = w if d == 2 else c
        for j in range(65):
            f = F(j, 64)
            for x in (blend(f, first, b), blend(f, b, a)):
                s, t, k = x
                low = 2-5*s/3 if d == 2 else -d-d*s/6
                assert t-k == max(low, d*(s-d*d-2)/2)
                count += 1
            s, t, k = blend(f, w, a)
            assert t-k == d+(ell-d)*s/(3*d*d)
            count += 1
        if d == 2:
            high = blend(F(1, 4), a, w)
            for x, sign in ((high, 1), (b, -1)):
                s, t, k = x
                assert (s, t+k, t-k) == (3, 1, 3*sign)
                assert F(d**3-5*d+d*s+2*t-k, 6*ell) == F(1+sign, 8)
    print("Threshold contacts D=2..64. Exact even-envelope comparisons", count)
    print("Qubit witnesses S=3, T+K=1, Delta=+3 and -3, F=1/4 and 0")


def adj(x):
    return x.conj().T


def triple(v):
    x, y, z = [adj(v[i]) @ v[(i+1)%3] for i in range(3)]
    traces = [np.trace(a) for a in (x, y, z)]
    return (sum(abs(t)**2 for t in traces), prod(traces).real, np.trace(x @ z @ y).real)


def random_unitary(d, rng):
    return np.linalg.qr(rng.normal(size=(d, d))+1j*rng.normal(size=(d, d)))[0]


def matrices(d, rng):
    ell = d**3-d
    a = d if d%2 == 0 else d*cos(pi/d)
    g = np.eye(d)
    z = np.diag(np.exp(2j*pi*np.arange(d)/d))
    b = np.diag(np.exp(1j*pi*np.where(np.arange(d)<(d+1)//2, 1, -1)/3))
    shift = np.roll(g, d//2, axis=0)
    targets = [(g, g, g), (g, b, adj(b)), (g, z, shift)]
    np.testing.assert_allclose(triple(targets[1]), [3*(d*d+3*(d%2))/4,
                               (-d**3+9*d*(d%2))/8, d], atol=1e-10, rtol=0)
    np.testing.assert_allclose(triple(targets[2]), [0, 0, -a], atol=1e-10, rtol=0)
    if d >= 3:
        commuting = (g, z, z @ z)
        np.testing.assert_allclose(triple(commuting), [0, 0, d], atol=1e-10, rtol=0)
        zero = blend(d/(a+d), triple(targets[2]), triple(commuting))
        assert max(abs(x) for x in zero) < 1e-10
        targets.append(commuting)
    for v in targets+[tuple(random_unitary(d, rng) for _ in range(3)) for _ in range(50)]:
        s, t, k = triple(v)
        h = t+k
        lower = max(d*(s-d*d-2)/2, -d-d*s/6, 2*max(-d*s/6, d*(s-d*d)/2)-h, h-2*d)
        upper = min(a+(ell-a)*s/(3*d*d), 2*d*s/3-h, h+2*a)
        assert lower-1e-10 <= t-k <= upper+1e-10
    return targets


def readout(d, targets, rng):
    eye = np.eye(d**3)
    r = eye.reshape((d,)*6).transpose(2, 0, 1, 3, 4, 5).reshape(d**3, d**3)
    q = r-r.T
    pair = np.kron(q, q)
    ell = d**3 - d
    sample = targets[:3] + [tuple(random_unitary(d, rng) for _ in range(3))]
    p = [0.25, 0.75, 0, 0] if d == 2 else [0.1, 0.2, 0.3, 0.4]
    # Direct six-slot calculation of the signed score after two independent draws.
    p2 = np.array(p)
    delta = []
    for g in sample:
        s, t, k = triple(g)
        delta.append(t-k)
        tests = 0
        for i, j in ((0, 1), (1, 2), (2, 0)):
            u = np.kron(g[i], g[j])
            swap = np.eye(d*d).reshape((d,)*4).transpose(1, 0, 2, 3).reshape(d*d, d*d)
            tests += np.trace(swap @ u @ swap @ adj(u)).real
        assert abs(tests-s) < 1e-10
        v = reduce(np.kron, g)
        h = (r+r.T)/2
        assert abs(2*np.trace(h @ v @ h @ adj(v))-(t+k)) < 1e-10
    table = np.zeros((len(p), len(p)))
    for i, j in product(range(len(p)), repeat=2):
        v = reduce(np.kron, sample[i]+sample[j])
        table[i, j] = np.vdot(pair, v @ (pair/d**6) @ adj(v)).real
    measured = table * d**6/(4*ell**2)
    expected = np.outer(delta, delta)/ell**2
    assert np.max(abs(expected-measured)) < 1e-10
    assert abs(p2 @ measured @ p2 - (p2 @ delta/ell)**2) < 1e-10
    assert abs(p2 @ np.diag(measured) - p2 @ np.square(delta)/ell**2) < 1e-10
    if d == 2:
        # Quarters of aligned and three quarters of opposite rotations.
        assert abs(p2 @ measured @ p2-1/64) < 1e-10
        assert abs(p2 @ np.diag(measured)-7/16) < 1e-10
        print("Mixing aligned and opposite qubit paths: independent 1/64, repeated same draw 7/16")
    print("D", d, "direct six-slot double-bundle scores checked", len(p)**2)


if __name__ == "__main__":
    exact()
    rng = np.random.default_rng(48391)
    for d in range(2, 16):
        examples = matrices(d, rng)
        if d <= 3:
            readout(d, examples, rng)
    print("Matrix witnesses and 700 random triples D=2..15 passed.")
