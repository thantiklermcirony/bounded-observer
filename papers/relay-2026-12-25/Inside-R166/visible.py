"""R166. Run python -B visible.py with assertions enabled. No network or files."""

from collections import Counter
from fractions import Fraction
from itertools import product
from math import gcd, isqrt, lcm

import numpy as np

assert __debug__, "Run this replay without -O."
I3 = np.eye(3)
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]], complex)
Z = np.diag([1.0, -1.0])


def differences(weights):
    return Counter(a - b for a in weights for b in weights)


def minimum_dimension(weights):
    d = len(weights)
    counts = differences(weights)
    den = lcm(*(Fraction(v, d * d).denominator for v in counts.values()))
    assert isqrt(den) ** 2 == den
    return isqrt(den)


def exact_spectra():
    # Exhaust the finite integer multiplicity calculation on a three-point set.
    count = 0
    for m in product(range(6), repeat=3):
        if not any(m):
            continue
        weights = [i for i, k in zip((0, 1, 4), m) for _ in range(k)]
        assert minimum_dimension(weights) == sum(m) // gcd(*m)
        count += 1
    print("Exact minimum dimension:", count, "multiplicity lists.")

    a = sorted(i + j for i in (0, 1) for j in (0, 4, 4, 7))
    b = [0, 1, 1, 2, 4, 5, 5, 8]
    assert a == [0, 1, 4, 4, 5, 5, 7, 8]
    counts = differences(a)
    assert counts == differences(b)
    assert counts[0] == 12
    gaps = [counts[i] for i in range(1, 9)]
    assert gaps == [6, 2, 6, 6, 2, 1, 2, 1]
    assert sorted(8 - v for v in a) != b and a != b
    assert minimum_dimension(a) == minimum_dimension(b) == 8

    def split_gaps(values):
        # After subtracting both minima the two-level spectrum is (0,d).
        # Remove the smallest remaining level together with its forced mate.
        valid = []
        for d in sorted(set(values)):
            rest = values[:]
            while rest:
                x = rest.pop(0)
                if x + d not in rest:
                    break
                rest.remove(x + d)
            else:
                valid.append(d)
        return valid

    assert split_gaps(a) == [1]
    assert split_gaps(b) == []
    print("Exact eight-level difference counts at gaps 1 to 8:", gaps)
    print("Exact two-level gaps allowing a tensor split:", split_gaps(a), split_gaps(b))


def weight_independence():
    # Test all nonempty binary multisets with each multiplicity 0, 1 or 2.
    # Compare independence of the weights and of their vector differences.
    def independent(points):
        total = len(points)
        joint = Counter(points)
        left, right = map(Counter, zip(*points))
        return all(total * joint[x, y] == left[x] * right[y]
                   for x in left for y in right)

    count = 0
    for m in product(range(3), repeat=4):
        if not any(m):
            continue
        points = [v for v, k in zip(product(range(2), repeat=2), m)
                  for _ in range(k)]
        delta = [(x - u, y - v) for x, y in points for u, v in points]
        assert independent(points) == independent(delta)
        count += 1
    print("Exact independence comparisons:", count, "two-coordinate weight lists.")


def evolve(h, t):
    w, v = np.linalg.eigh(h)
    return (v * np.exp(-1j * t * w)) @ v.conj().T


def relative(k, controls, history):
    u = np.eye(len(k), dtype=complex)
    for label, t in history:
        u = evolve(k + controls[label], t) @ u
    return evolve(k, -sum(t for _, t in history)) @ u


def prob(v):
    return abs(np.trace(v) / len(v)) ** 2


def histories(labels):
    for j, seq in enumerate(product(range(labels), repeat=3)):
        yield [(label, (3 + (j + 3 * r) % 11) / 17)
               for r, label in enumerate(seq)]


def close(a, b):
    np.testing.assert_allclose(a, b, atol=1e-11, rtol=0)


def hidden_drift():
    def embed(a):
        return np.pad(a, ((0, 1), (0, 1)))

    left = [np.kron(embed(a), I3) for a in (X, Y, Z)]
    right = [np.kron(I3, embed(a)) for a in (X, Y, Z)]
    k = 0.6 * left[1] - 0.4 * right[0]
    p = np.diag([0, 0, 1])
    hidden = np.kron(p, p)
    assert np.linalg.matrix_rank(hidden) == 1
    controls = [np.zeros_like(k), *left, *right]
    for h in [k, *controls]:
        assert not np.any(hidden @ h - h @ hidden)
    count = 0
    for seq in histories(len(controls)):
        v = relative(k, controls, seq)
        w = relative(k + hidden, controls, seq)
        close(v, w)
        count += 1
    print("Numerical commuting rank-one interaction:", count, "relative matrices agree.")


def nonabelian_sectors():
    h = []
    for j in range(3):
        for k in range(j + 1, 3):
            a = np.zeros((3, 3), complex)
            a[j, k] = 1
            h.extend([a + a.T, 1j * (a.T - a)])
    h.extend([np.diag([1, -1, 0]), np.diag([0, 1, -1])])
    k = (h[2] + 2 * h[5]) / 5
    h.insert(0, np.zeros_like(k))

    def plus(a):
        return np.kron(a, I3) + np.kron(I3, a)

    def minus(a):
        return np.kron(a, I3) - np.kron(I3, a.T)

    hp, hm = list(map(plus, h)), list(map(minus, h))
    kp, km = plus(k), minus(k)
    nullities = [9 - int(np.linalg.matrix_rank(np.vstack(v), tol=1e-10))
                 for v in (hp, hm)]
    assert nullities == [0, 1]
    count = 0
    for seq in histories(len(h)):
        v = relative(k, h, seq)
        vp, vm = relative(kp, hp, seq), relative(km, hm, seq)
        close(vp, np.kron(v, v))
        close(vm, np.kron(v, v.conj()))
        close(prob(vp), prob(vm))
        close(prob(vp), prob(v) ** 2)
        count += 1
    print("Numerical SU(3) singlet dimensions:", nullities)
    print("Numerical SU(3) comparison:", count, "pairs of probabilities agree.")


if __name__ == "__main__":
    exact_spectra()
    weight_independence()
    hidden_drift()
    nonabelian_sectors()
    print("PASS. All examples are synthetic.")
