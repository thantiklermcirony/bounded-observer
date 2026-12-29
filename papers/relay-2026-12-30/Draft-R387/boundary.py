"""R387. Exact Boolean extensions and numerical three-qubit checks.

Run with Python 3.11 or later, assertions enabled, and NumPy.
"""
from itertools import combinations, product
from math import cos, pi, sin, sqrt

import numpy as np


def bits(mask):
    return [i for i in range(mask.bit_length()) if mask >> i & 1]


def clique(mask):
    return set(combinations(bits(mask), 2))


def check_order(below):
    """Strict lower sets are bit masks in a topological numbering."""
    n = len(below)
    above = [sum(1 << j for j in range(n) if below[j] >> i & 1) for i in range(n)]
    pred = [sum(1 << p for p in bits(b) if not above[p] & b) for b in below]
    succ = [sum(1 << s for s in bits(b) if not below[s] & b) for b in above]
    words = range(1 << n)
    legal = {x for x in words if all(x & below[a] == below[a] for a in bits(x))}
    base, full = set(), set()
    for a in range(n):
        base |= clique(pred[a] | 1 << a) | clique(succ[a] | 1 << a)
        full |= clique(pred[a] | succ[a] | 1 << a)
    forced = base | {(p, s) for p, s in combinations(range(n), 2)
                     if (above[p] & below[s]).bit_count() == 1}
    lower_pairs = all(pred[i] & pred[j] for b in pred for i, j in clique(b))
    if lower_pairs:
        ranks = []
        for b in pred:
            values = {ranks[i] for i in bits(b)}
            assert len(values) <= 1
            ranks.append(1 + max(values, default=-1))

    def extension(rule, avoid=None):
        graph, size = set(), 0
        for a in range(n):
            lo, hi = pred[a], succ[a]
            bridge = None
            if avoid:
                p, s = avoid
                if lo >> p & 1 and hi >> s & 1:
                    y = bits((above[p] & below[s]) ^ (1 << a))[0]
                    bridge = 1 << y
            f = []
            for x in words:
                missing, filled = lo & ~x, hi & x
                split = int(not missing) + int(not filled) - 1
                if bridge:
                    if x & bridge:
                        missing &= ~(1 << p)
                    else:
                        filled &= ~(1 << s)
                value = int(not (missing or filled))
                if rule == "split":
                    value = split
                if rule == "positive":
                    value = split + missing.bit_count() * filled.bit_count()
                if rule == "diamonds":
                    value = split
                    for i, j in product(bits(lo), bits(hi)):
                        others = bits((above[i] & below[j]) ^ (1 << a))
                        first, last = 1 - (x >> i & 1), x >> j & 1
                        if others:
                            y = others[0]
                            assert pred[y] >> i & 1 and succ[y] >> j & 1
                            middle = x >> y & 1
                            value += first * middle + (1 - middle) * last
                        else:
                            value += first * last
                assert rule == "split" or value >= 0
                if x in legal:
                    assert value == int((x ^ (1 << a)) in legal)
                f.append(value)
            # Recover all nonzero multilinear monomials by finite differences.
            assert all(f[x] == f[x ^ (1 << a)] for x in words)
            for j in range(n):
                for x in words:
                    if x >> j & 1:
                        f[x] -= f[x ^ (1 << j)]
            for mask, coefficient in enumerate(f):
                if coefficient:
                    body = mask | 1 << a
                    graph |= clique(body)
                    size = max(size, body.bit_count())
        return graph, size

    degree = max(v.bit_count() for v in pred + succ)
    mixed = any(p and s for p, s in zip(pred, succ))
    assert extension("split") == (base, 1 + degree)
    assert extension("and")[0] == full
    graph, size = extension("positive")
    assert graph == full and size == 1 + max(degree, 2 if mixed else 0)
    if lower_pairs:
        assert extension("diamonds") == (forced, size)
    common = full.copy()
    for pair in full - forced:
        alternate = extension("and", pair)[0]
        assert pair not in alternate
        common &= alternate
    assert common == forced
    return forced


def orders():
    counts = []
    for n in range(1, 6):
        count = 0
        for below in product(*(range(1 << j) for j in range(n))):
            if any(below[i] & ~b for b in below for i in bits(b)):
                continue
            check_order(below)
            count += 1
        counts.append(count)
    assert counts == [1, 2, 7, 40, 357]
    print("Exact extension checks including diamond repairs, naturally numbered orders:", counts)
    # p,a,y,u,v,z,s = 0,...,6. The neighbours of a split into two groups.
    graph = check_order((0, 1, 1, 5, 13, 29, 63))
    assert {i for e in graph if 1 in e for i in e} == {0, 1, 2, 5, 6}
    assert not any((i, j) in graph for i in (0, 2) for j in (5, 6))
    print("Seven events: mandatory neighbours of a split into {p,y} and {z,s}.")


def chain(q):
    h = np.zeros((8, 8))
    for x in range(8):
        a, b, c = x >> 2, x >> 1 & 1, x & 1
        h[x, x ^ 4] = sqrt(3) * (1 - b)
        h[x, x ^ 2] = 2 * (a * (1 - c) + q * (1 - a) * c)
        h[x, x ^ 1] = sqrt(3) * b
    return h


def probes():
    y = np.array([[0, -1j], [1j, 0]])
    middle = np.kron(np.kron(np.eye(2), y), np.eye(2))
    end = np.kron(np.eye(4), y)
    inputs = np.repeat(np.eye(2), 4, axis=1) / 2
    d = np.diag([1, 1, -1, -1, 1, 1, 1, 1])
    assert np.array_equal(d @ chain(-1) @ d, chain(1))
    for q in (-1, 0, 1):
        h = chain(q)
        assert np.array_equal(h[:, [0, 4, 6, 7]], chain(0)[:, [0, 4, 6, 7]])
        values, vectors = np.linalg.eigh(h)
        for t in np.arange(25) * pi / 24:
            u = (vectors * np.exp(-1j * t * values)) @ vectors.T
            state = u[:, 1]
            ret = abs(state[1]) ** 2
            target = cos(t)**2 * (1 - 3 * sin(t)**2)**2 if q else cos(sqrt(3) * t)**2
            assert abs(ret - target) < 1e-12
            mean = np.vdot(state, middle @ state).real
            assert abs(mean + q * sin(2*t) * (9*cos(2*t)**2 - 1)/4) < 1e-12
            r = [np.vdot(u @ v, end @ (u @ v)).real for v in inputs]
            delta = r[1] - r[0]
            if q:
                c = cos(2*t)
                predicted = sqrt(3) * (1-c)**2
                if q == 1:
                    predicted += (1+c) * (1+3*c)
                assert abs(delta - sin(2*t) * predicted/4) < 1e-12
            if abs(t - pi/12) < 1e-12:
                print(f"q={q:+d} at pi/12: P(Y2=+1)={(1+mean)/2:.6f}  Y3 contrast={delta:.6f}")
            if abs(t - pi/2) < 1e-12:
                print(f"q={q:+d} at pi/2:  blank echo={ret:.6f}")


if __name__ == "__main__":
    orders()
    probes()
