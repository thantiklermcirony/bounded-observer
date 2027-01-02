"""Exact integer checks for the eight-spin code in Eight.md. Python 3.9+."""
from itertools import combinations, permutations
from math import comb

if not __debug__:
    raise RuntimeError("Run with assertions enabled")

sites = range(8)
# Site 7 is infinity. The second generator is x -> -1/x.
gens = [(1, 2, 3, 4, 5, 6, 0, 7), (7, 6, 3, 2, 5, 4, 1, 0)]


def orbits(items, ordered=False):
    unseen = set(items)
    parts = []
    while unseen:
        part = [min(unseen)]
        unseen.remove(part[0])
        for x in part:
            for g in gens:
                y = tuple(g[i] for i in x)
                if not ordered:
                    y = tuple(sorted(y))
                if y in unseen:
                    part.append(y)
                    unseen.remove(y)
        parts.append(sorted(part))
    return sorted(parts, key=lambda x: (len(x), x[0]))


def mask(s):
    return sum(1 << i for i in s)


def reduced(u, v, kept):
    """Partial trace of |u><v|, first kept site in the least significant bit."""
    m = 1 << len(kept)
    r = [[0] * m for _ in range(m)]
    project = {x: sum(((x >> i) & 1) << j for j, i in enumerate(kept)) for x in u}
    erase = 255 ^ mask(kept)
    for x, a in u.items():
        for y, b in v.items():
            if ((x ^ y) & erase) == 0:
                r[project[x]][project[y]] += a * b
    return r


def scaled(a, c):
    return [[c * x for x in row] for row in a]


def mm(a, b):
    return [[sum(x*y for x, y in zip(row, col)) for col in zip(*b)] for row in a]


def main():
    assert [len(o) for o in orbits(permutations(sites, 2), True)] == [56]
    assert [len(o) for o in orbits(combinations(sites, 3))] == [56]
    parts = orbits(combinations(sites, 4))
    assert [len(o) for o in parts] == [14, 14, 42]
    assert [o[0] for o in parts] == [(0, 1, 2, 4), (0, 1, 2, 5), (0, 1, 2, 3)]
    for t in combinations(sites, 3):
        assert [sum(set(t) <= set(x) for x in o) for o in parts] == [1, 1, 3]
    print("Ordered pairs and triples (as sets) each form a single orbit.")
    print("Four-subset orbits: 14, 14, 42. Incidence on all triples: 1, 1, 3.")

    u, v = [{mask(x): a for o, a in zip(parts, coeff) for x in o}
            for coeff in ((1, -1, 0), (3, 3, -2))]
    for w in (u, v):
        for t in combinations(sites, 3):
            assert sum(w[mask(t) + (1 << i)] for i in sites if i not in t) == 0
        for t in combinations(sites, 5):
            assert sum(w[mask(t) - (1 << i)] for i in t) == 0
    assert [sum(x*x for x in w.values()) for w in (u, v)] == [28, 420]
    assert sum(u[x]*v[x] for x in u) == 0
    print("Both collective ladder operators vanish. Gram matrix: diag(28,420).")

    pair = [[3, 0, 0, 0], [0, 4, -1, 0], [0, -1, 4, 0], [0, 0, 0, 3]]
    for s in combinations(sites, 2):
        assert reduced(u, u, s) == scaled(pair, 2)
        assert reduced(v, v, s) == scaled(pair, 30)
        assert reduced(u, v, s) == scaled(pair, 0)
    # Each unordered pair contributes -3/14 to the expectation of J_S^2.
    for s in range(1, 8):
        assert 21*s - 6*comb(s, 2) == 3*s*(8-s) > 0
    print("All 28 pairs pass exact erasure correction. All 254 proper nonempty subsets have positive mean squared spin.")

    for s in combinations(sites, 3):
        assert reduced(v, v, s) == scaled(reduced(u, u, s), 15)
        k = reduced(u, v, s)
        assert all(k[i][j] == -k[j][i] for i in range(8) for j in range(8))
        assert mm(mm(k, k), k) == scaled(k, -75)
        assert sum(x*x for row in k for x in row) == 300
        if s == (0, 1, 2):
            assert k[1][2] == 5
    print("All 56 triples leak phase. Cross entry [1,2] on (0,1,2): 5/(28 sqrt(15)).")
    print("Trace distance on every triple for the two imaginary superpositions: sqrt(5)/7.")
    print("PASS exact code distance 3.")


if __name__ == "__main__":
    main()
