"""Exact checks of shared labels for repeated paired readings.

Run python -B graph.py with assertions enabled. Standard library only.
A law lists (positive weight, joint table) pairs. The table is flattened in
row-major order. Conditional on a setting, successive PAIRS are iid. The
two symbols within a single pair may be dependent, including identical.
"""
from fractions import Fraction as F
from math import comb, factorial, gcd, lcm, prod
from random import Random


def compositions(n, d):
    """Count vectors for all length-n words in a d-letter alphabet."""
    if d == 1:
        yield (n,)
    else:
        for j in range(n+1):
            for tail in compositions(n-j, d-1):
                yield (j,)+tail


def features(x, k):
    # Drop coordinate 0 and retain all monomials of degree at most k.
    # This spans the tensor-power rows since sum(x)=1. The first index
    # below is the unused degree, not a power of coordinate 0.
    if len(x) == 2:
        return tuple(x[1]**j for j in range(k+1))
    powers = [[a**j for j in range(k+1)] for a in x[1:]]
    return tuple(prod(p[j] for p, j in zip(powers, alpha[1:]) if j)
                 for alpha in compositions(k, len(x)))


def rank(rows):
    """Exact elimination after clearing row denominators."""
    pivots = {}
    for row in rows:
        den = lcm(*(v.denominator for v in row))
        a = [v.numerator*(den//v.denominator) for v in row]
        for i in range(len(a)):
            if not a[i]:
                continue
            if i not in pivots:
                pivots[i] = a
                break
            p = pivots[i]
            a = [p[i]*u-a[i]*v for u, v in zip(a, p)]
            common = gcd(*a)
            if common > 1:
                a = [v//common for v in a]
    return len(pivots)


def components(edges):
    adj = {}
    for x, y in edges:
        a, b = ("X", x), ("Y", y)
        adj.setdefault(a, set()).add(b)
        adj.setdefault(b, set()).add(a)
    remaining = set(adj)
    count = 0
    while remaining:
        count += 1
        todo = [remaining.pop()]
        while todo:
            new = adj[todo.pop()] & remaining
            remaining.difference_update(new)
            todo.extend(new)
    return count


def moment_table(weights, left, right):
    # Products concern independent repeated slots under the same setting.
    # In particular E[x_1 y_1] may differ from the single-pair E[q_11].
    return [[sum(w*u[i]*v[j] for w, u, v in zip(weights, left, right)
                 if u[i] and v[j]) for j in range(len(right[0]))]
            for i in range(len(left[0]))]


def check(law, m, dims=(2, 2)):
    """Compare a direct graph traversal with both observable rank tests."""
    weights, qs = zip(*law)
    assert 1 <= len(law) <= m and sum(weights) == 1 and min(weights) > 0
    rows, cols = dims
    edges, data = [], []
    for q in qs:
        assert len(q) == rows*cols and min(q) >= 0 and sum(q) == 1
        x = tuple(sum(q[i*cols:(i+1)*cols]) for i in range(rows))
        y = tuple(sum(q[j::cols]) for j in range(cols))
        edges.append((x, y))
        fx, fy = features(x, m-1), features(y, m-1)
        data.append(fx+fy)
    cut = len(fx)
    gram = moment_table(weights, data, data)
    rx = rank([row[:cut] for row in gram[:cut]])
    ry = rank([row[cut:] for row in gram[cut:]])
    c = components(edges)
    assert rx == len({x for x, _ in edges}) and ry == len({y for _, y in edges})
    assert rx+ry-rank(gram) == c
    if m < 3:
        return c, None
    joint = [features(q, m-2) for q in qs]
    h = moment_table(weights, data, joint)
    r = rank(h[:cut])+rank(h[cut:])-rank(h)
    # rank(q)=2 detects affine collinearity of distinct normalized tables.
    exceptional = len(set(qs)) == m and rank(qs) == 2 and rx == ry == m
    assert r == (m-1 if exceptional else c)
    assert min(r, m-1) == min(c, m-1) and (r > 1) == (c > 1)
    return c, r


def pair(x, y, mix=F(1, 2)):
    """Interpolate the two Frechet endpoints at fixed binary marginals."""
    lo, hi = max(0, x+y-1), min(x, y)
    v = lo+(hi-lo)*mix
    return (1-x-y+v, y-v, x-v, v)


def law_of(tables):
    total = sum(range(1, len(tables)+1))
    return [(F(i+1, total), q) for i, q in enumerate(tables)]


def cases():
    rng = Random(521)
    half = F(1, 2)
    near = half+F(1, 10**18)
    a = [F(i, 6) for i in range(1, 6)]
    examples = [
        ("one edge", 1, [pair(0, 0)], (1, None)),
        ("parallel", 3, [pair(half, half, i) for i in [0, half, 1]], (1, 1)),
        ("cycle", 4, [pair(x, y) for x in a[:2] for y in a[:2]], (1, 1)),
        ("nearby vertices", 5, [pair(half, half), pair(near, near)], (2, 2)),
        ("side labels", 3, [pair(0, 1), pair(1, 0)], (2, 2)),
        ("path plus edge", 6, [pair(0, 0), pair(0, half), pair(half, half), pair(1, 1)], (2, 2)),
        ("collinear", 5, [(1-x, 0, 0, x) for x in a], (5, 4)),
        ("one constant", 5, [pair(x, half, half) for x in a], (1, 1)),
        ("noncollinear", 5, [pair(x, x, x) for x in a], (5, 5)),
        ("repeat table", 5, [(1-x, 0, 0, x) for x in a[:4]+a[:1]], (4, 4)),
    ]
    print("graph                cap    components=Gram count    shorter rank difference")
    for name, m, tables, expected in examples:
        c, r = check(law_of(tables), m)
        assert (c, r) == expected
        print(f"{name:20s} {m:2d}             {c:2d}                    {r if r is not None else '-'}")
    trials = 0
    for cap in range(3, 10):
        for _ in range(12):
            tables = [pair(F(rng.randrange(6), 5), F(rng.randrange(7), 6),
                           F(rng.randrange(8), 7)) for j in range(rng.randint(1, cap))]
            weights = [rng.randint(1, 17) for q in tables]
            check([(F(w, sum(weights)), q) for w, q in zip(weights, tables)], cap)
            trials += 1
    p, q, r = (half, half, 0), (0, F(1, 3), F(2, 3)), (0, 0, 1)
    tables = [tuple(u*v for u in x for v in (1-y, y))
              for x, y in [(p, 0), (q, 0), (q, half), (r, 1)]]
    assert check(law_of(tables), 4, (3, 2)) == (2, 2)
    print(f"{trials} seeded rational binary graphs and one ternary by binary graph passed")


def parity_law(m, even, existence):
    n = 2*m-(3 if existence else 2)
    scale = n+2
    law = []
    if existence:
        law.append((F(1, 2), pair(F(1, scale), F(1))))
    for j in range(int(not even), n+1, 2):
        p = F(j+1, scale)
        q = pair(p, F(0)) if existence else (1-p, 0, 0, p)
        law.append((F(comb(n, j), 2**(n-1+int(existence))), q))
    return law


def word_check(left, right, n, index, expected):
    # Each individual ordered word of type alpha has probability
    # sum_q w(q) prod_j q[j]**alpha[j]. Compare every shorter type.
    signed = left+[(-w, q) for w, q in right]
    cache = [(w, [[x**k for k in range(n+1)] for x in q]) for w, q in signed]

    def diff(alpha):
        return sum(w*prod(p[k] for p, k in zip(powers, alpha) if k)
                   for w, powers in cache
                   if all(p[k] for p, k in zip(powers, alpha) if k))

    checked = 0
    for length in range(n):
        count = 0
        for alpha in compositions(length, 4):
            assert diff(alpha) == 0
            count += 1
        assert count == comb(length+3, 3)
        checked += count
    witness = tuple(n if k == index else 0 for k in range(4))
    assert diff(witness) == expected != 0
    return checked


def thresholds():
    checked = 0
    print("count      m   n   even/odd components   repeated 11 word difference")
    for m in range(2, 10):
        n = 2*m-2
        left, right = (parity_law(m, even, False) for even in (True, False))
        c = tuple(check(law, m)[0] for law in (left, right))
        assert c == (m, m-1)
        diff = F(factorial(n), 2**(n-1)*(2*m)**n)
        checked += word_check(left, right, n, 3, diff)
        print(f"          {m:2d}  {n:2d}        {c[0]}/{c[1]}               {diff}")
    print("existence  m   n   even/odd components   repeated 10 word difference")
    for m in range(3, 10):
        n = 2*m-3
        left, right = (parity_law(m, even, True) for even in (True, False))
        c = tuple(check(law, m)[0] for law in (left, right))
        assert c == (1, 2) and len(left) == len(right) == m
        diff = -F(factorial(n), 2**n*(2*m-1)**n)
        checked += word_check(left, right, n, 2, diff)
        print(f"          {m:2d}  {n:2d}        {c[0]}/{c[1]}               {diff}")
    # Two settings versus one, with identical one-pair distributions.
    left = [(F(1, 2), (1-p, 0, 0, p)) for p in (F(1, 4), F(3, 4))]
    right = [(F(1), (F(1, 2), 0, 0, F(1, 2)))]
    assert tuple(check(law, 2)[0] for law in (left, right)) == (2, 1)
    checked += word_check(left, right, 2, 3, F(1, 16))
    print("m=2 existence   2 versus 1 components, same one-pair law, repeated 11 difference 1/16")
    print(f"all {checked} shorter word types matched exactly, including empty words")


if __name__ == "__main__":
    cases()
    thresholds()
