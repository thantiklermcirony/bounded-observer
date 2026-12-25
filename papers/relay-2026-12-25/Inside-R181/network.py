"""R181. Exact finite graph inverse checks. Run with Python 3.10+."""
from fractions import Fraction as F
from math import prod, isqrt


def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]


def tr(A):
    return [list(a) for a in zip(*A, strict=True)]


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def mul(A, B):
    cols = tr(B)
    return [[dot(a, b) for b in cols] for a in A]


def apply(A, v):
    return [dot(a, v) for a in A]


def add(A, B, c=1):
    return [[a + c * b for a, b in zip(row, other, strict=True)]
            for row, other in zip(A, B, strict=True)]


def shift(A, z):
    return add(A, eye(len(A)), z)


def reduce_rows(A):
    B = [row[:] for row in A]
    piv = []
    for j in range(len(A[0])):
        i = len(piv)
        k = next((k for k in range(i, len(A)) if B[k][j]), None)
        if k is None:
            continue
        piv.append(j)
        B[k], B[i] = B[i], B[k]
        B[i] = [v / B[i][j] for v in B[i]]
        for k in range(len(A)):
            if k != i and B[k][j]:
                B[k] = [v - B[k][j] * u for v, u in zip(B[k], B[i])]
    return B, piv


def inv(A):
    n = len(A)
    B, piv = reduce_rows([a + b for a, b in zip(A, eye(n))])
    assert piv == list(range(n))
    return [row[n:] for row in B]


def sub(A, rows, cols):
    return [[A[i][j] for j in cols] for i in rows]


def graph(ground, edges):
    A = [[F(0)] * len(ground) for _ in ground]
    for i, x in enumerate(ground):
        A[i][i] = F(x)
    for i, j, w in edges:
        assert w > 0 and i != j and A[i][j] == 0
        A[i][i] += w
        A[j][j] += w
        A[i][j] = A[j][i] = -F(w)
    return A


def sample(A, B, z):
    return sub(inv(shift(A, z)), B, B)


def recover(samples):
    """Input only distinct shifts and exact response blocks, one trial depth."""
    z = list(samples)
    r = len(z) // 2
    m = len(samples[z[0]])
    assert len(z) == 2 * r and min(z) > 0
    den = {x: prod(y - x for y in z if x != y) for x in z}
    A = []
    for k in range(2 * r + 1):
        Ak = eye(m) if k == 2 * r else [[F(0)] * m for _ in range(m)]
        for x in z:
            Ak = add(Ak, samples[x], F((-x) ** k, den[x]))
        A.append(Ak)

    def gram(rows, cols, extra=0):
        return [[A[i // m + j // m + extra][i % m][j % m]
                 for j in cols] for i in rows]

    before, after = range(r * m), range((r + 1) * m)
    piv = reduce_rows(gram(before, before))[1]
    n = len(piv)
    nnext = len(reduce_rows(gram(after, after))[1])
    if n != nnext:
        return (n, nnext), None
    assert piv[:m] == list(range(m))
    M = gram(piv, piv)
    T = mul(inv(M), gram(piv, piv, 1))
    P = M
    for x in z:
        P = mul(P, shift(T, x))
    assert tr(P) == P and tr(mul(P, T)) == mul(P, T)
    assert sub(P, range(m), range(m)) == eye(m)
    return (n, nnext), (T, P, eye(n)[:m])


def scan(A, B):
    samples = {}
    ranks = []
    for j in range(1, len(A) + 1):
        for x in (2 * j - 1, 2 * j):
            samples[x] = sample(A, B, x)
        pair, rep = recover(samples)
        ranks.append("%d/%d" % pair)
        if rep is not None:
            T, P, E = rep
            for z in (F(1, 7), F(23, 4)):
                H = mul(mul(E, P), mul(inv(shift(T, z)), tr(E)))
                assert H == sample(A, B, z)
            print("  ranks", " ".join(ranks), "shifts", len(samples),
                  "active", len(T), "two extra shifts matched")
            return rep
    raise AssertionError("no saturation")


def psd(A):
    """Exact test on a symmetric rational matrix by scalar Schur complements."""
    assert tr(A) == A
    while A:
        a = A[0][0]
        if a < 0 or (a == 0 and any(A[0])):
            return False
        A = [[row[j] - (row[0] * A[0][j] / a if a else 0)
              for j in range(1, len(A))] for row in A[1:]]
    return True


def ground_from_data(T, P, E):
    # This demo searches small rational candidates and certifies the least one.
    n = len(T)
    for q in sorted({F(a, b) for a in range(1, 20) for b in range(1, 5)}):
        X = shift(T, -q)
        R, piv = reduce_rows(X)
        if len(piv) != n - 1 or not psd(mul(P, X)):
            continue
        j = next(i for i in range(n) if i not in piv)
        v = eye(n)[j]
        for i, col in enumerate(piv):
            v[col] = -R[i][j]
        u = apply(P, v)
        c = [dot(e, u) for e in E]
        assert c[0] and len(set(c)) == 1
        N = dot(v, u) / c[0] ** 2
        return q, N
    raise AssertionError("expected small rational ground")


def peel(rep, *, q=None, bounds=None):
    T, P, contacts = rep
    V = contacts[:]
    chain = []
    while True:
        frontier = False
        for i, e in enumerate(V):
            v = apply(T, e)
            a = apply(V, apply(P, v))
            x = [u - w for u, w in zip(apply(tr(V), a), v)]
            norm2 = dot(x, apply(P, x))
            if not norm2:
                continue
            frontier = True
            if q is not None:
                h = sum(a) - q
                if h * h != norm2:
                    continue
            else:
                lo, hi = bounds
                assert 0 < lo <= hi and hi ** 2 < 2 * lo ** 2
                if norm2 > hi ** 2:
                    continue
                h = F(isqrt(norm2.numerator), isqrt(norm2.denominator))
                assert h * h == norm2 and lo <= h <= hi
            assert h > 0
            V.append([y / h for y in x])
            chain.append((i, len(V) - 1))
            break
        else:
            assert not frontier, "inconclusive forcing"
            break
    assert mul(mul(V, P), tr(V)) == eye(len(V))
    return mul(mul(V, P), mul(T, tr(V))), chain


def ladder():
    pairs = [(0, 1), (0, 2), (1, 3), (2, 3), (2, 4),
             (3, 5), (4, 5), (4, 6), (5, 7), (6, 7)]
    edges = [(i, j, 10 + k % 4) for k, (i, j) in enumerate(pairs)]
    for common in (True, False):
        print("ladder", "uniform ground" if common else "bounded springs")
        A = graph([F(3, 2)] * 8 if common else range(1, 9), edges)
        rep = scan(A, (0, 1))
        if common:
            q, N = ground_from_data(*rep)
            assert q == F(3, 2) and N == 8
            print("  ground", q, "residue", 1 / N, "size", N)
            out, chain = peel(rep, q=q)
        else:
            out, chain = peel(rep, bounds=(10, 13))
        assert out == A
        print("  all entries recovered", chain)


def tree():
    print("unknown tree with subdivisions")
    pairs = [(0, 3), (3, 4), (1, 4), (4, 5), (5, 6), (6, 2)]
    A = graph(range(1, 8), [(i, j, 2 + k * k) for k, (i, j) in enumerate(pairs)])
    B = range(3)
    T, P, E = scan(A, B)
    D = [[None] * 3 for _ in B]
    X = tr(E)
    for k in range(len(T)):
        moment = mul(mul(E, P), X)
        for i in B:
            for j in B:
                if D[i][j] is None and moment[i][j]:
                    D[i][j] = k
        X = mul(T, X)
    vertices = set()
    for i in B:
        for j in range(i):
            for t in range(D[i][j] + 1):
                h = [(D[i][k] + D[i][j] - D[j][k]) // 2 for k in B]
                vertices.add(tuple(D[i][k] - h[k] + abs(t - h[k]) for k in B))
    # Match the artificial vertex labels only to check the recovered adjacency.
    names = [(0, 3, 5), (3, 0, 4), (5, 4, 0), (1, 2, 4),
             (2, 1, 3), (3, 2, 2), (4, 3, 1)]
    assert vertices == set(names)
    edges = [(i, j) for i, a in enumerate(names) for j, b in enumerate(names)
             if i < j and max(abs(x - y) for x, y in zip(a, b)) == 1]
    assert set(edges) == {tuple(sorted(pair)) for pair in pairs}
    print("  marked distances", D, "vertices", len(vertices), "edges", edges)


def aliases():
    for r in range(1, 6):
        zs = range(1, 2 * r)
        x = [10 + F(i + 1, 2 * r + 2) for i in range(2 * r + 1)]
        a = [prod(-u - z for z in zs) / prod(v - u for v in x if u != v)
             for u in x]
        assert sum(a) == 0 and all(v * (-1) ** (i + 1) > 0 for i, v in enumerate(a))
        norm = sum(a[1::2])
        def delta(z):
            return sum(v / (u + z) for u, v in zip(x, a)) / norm
        assert all(delta(z) == 0 for z in zs) and delta(2 * r)
        print("alias orders", r, r + 1, "matching shifts", len(zs),
              "next difference", delta(2 * r))


def counterexamples():
    # Quadratic pairs stand for a + b sqrt(2).
    def quad(a, b):
        (x, y), (v, w) = a, b
        return (x * v + 2 * y * w, x * w + y * v)

    def gram(W):
        return [[tuple(map(sum, zip(*(quad(x, y) for x, y in zip(a, b)))))
                 for b in W] for a in W]

    zero, one, rt = (0, 0), (1, 0), (0, 1)
    G = gram([[rt, zero], [one, one]])
    assert G == gram([[one, one], [zero, rt]])
    print("sqrt(2) endpoint common spring Gram in quadratic pairs", G)

    for h in (1, 2, 5, 11):
        t = F(1, 4 * h)
        u = (h - 1) * t * t
        w = [(1 - u) / (1 + u)] + [2 * t / (1 + u)] * (h - 1)
        assert dot(w, w) == 1 and sum(w) < 2 and min(w) > 0
        A = graph([3 - sum(w)] + [2 - x for x in w],
                  [(0, i + 1, x) for i, x in enumerate(w)])
        assert sample(A, [0], 3) == [[F(5, 29)]]
    print("variable ground identical star response for 1, 2, 5, 11 hidden sites")
    print("uniform ground, hidden twins")
    A = graph([2] * 4, [(0, 1, 2), (0, 2, 1), (0, 3, 1)])
    B = graph([2] * 4, [(0, 1, 2), (0, 2, 1), (0, 3, 1), (2, 3, 9)])
    for z in range(1, 7):
        assert sample(A, (0, 1), z) == sample(B, (0, 1), z)
    rep = scan(A, (0, 1))
    q, N = ground_from_data(*rep)
    assert q == 2 and N == 4 and len(rep[0]) == 3
    print("  ground", q, "size", N, "one dark mode")
    for n in (4, 5, 8):
        A = graph([2] * n, [(i, j, F(1, 3) + (j == i + 1))
                             for i in range(n) for j in range(i + 1, n)])
        Q = eye(n)
        for i in range(n - 3, n):
            for j in range(n - 3, n):
                Q[i][j] = F(2, 3) - (i == j)
        assert mul(Q, Q) == eye(n)
        B = mul(mul(Q, A), Q)
        assert all(sum(row) == 2 for row in B)
        off = [B[i][j] for i in range(n) for j in range(i + 1, n)]
        assert max(off) == 0 and off.count(0) == 1 and B[n - 4][n - 3] == 0
        marked = range(n - 3)
        for z in (1, 2, 5):
            assert sample(A, marked, z) == sample(B, marked, z)
        v, cols = eye(n)[0], []
        for _ in range(n):
            cols.append(v)
            v = apply(A, v)
        rank = len(reduce_rows(cols)[1])
        assert rank == n
        print("uniform ground reflection", n, "sites, endpoint rank", rank,
              "missing edge", (n - 4, n - 3))


if __name__ == "__main__":
    ladder()
    tree()
    aliases()
    counterexamples()
    print("All rational and quadratic identities checked.")
