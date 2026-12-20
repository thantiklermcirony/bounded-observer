"""Exact finite certificates for AreaRuns.md. Standard Python 3.9+.

Test candidate eigenvalues by rational nullity in the full Gram matrices.
Entropy comparisons use integers. Only displayed decimal logarithms use floats.
"""
from collections import Counter
from fractions import Fraction
from itertools import permutations, product
from math import log2, prod

G = tuple(permutations(range(3)))
I, t = (0, 1, 2), (1, 0, 2)
K = (I, t)
P = tuple(product(G, repeat=2))


def word(*letters):
    """Return the ordered product, with a b acting as a after b."""
    h = I
    for g in letters:
        h = tuple(h[i] for i in g)
    return h


def inv(g):
    return tuple(g.index(i) for i in I)


def rank(rows):
    pivots = {}
    for a in rows:
        r = list(map(Fraction, a))
        for i, value in enumerate(r):
            if not value:
                continue
            if i not in pivots:
                pivots[i] = [x/value for x in r]
                break
            r[:] = [x-value*y for x, y in zip(r, pivots[i])]
    return len(pivots)


def certify(name, M, weights, threshold):
    """Nonzero density eigenvalues w/sum(weights), zeros by rank."""
    assert all(x > 0 for row in M for x in row)
    assert rank(M) == len(weights)
    gram = [[sum(x*y for x, y in zip(a, b)) for b in M] for a in M]
    n, total = len(M), sum(weights)
    norm2 = sum(gram[i][i] for i in range(n))
    counts = Counter(weights)
    for w, count in counts.items():
        test = [[total*x - (w*norm2 if i == j else 0)
                 for j, x in enumerate(row)] for i, row in enumerate(gram)]
        assert n-rank(test) == count
    # S = log2(total) - sum(w log2 w)/total > log2(threshold).
    assert total**total > threshold**total * prod(w**w for w in weights)
    H = log2(total) - sum(w*log2(w) for w in weights)/total
    eig = ", ".join(f"{w} x {m}" for w, m in sorted(counts.items()))
    print(f"{name}: rank {len(weights)}, spectrum ({eig}) / {total}")
    print(f"  entropy {H:.9f} bits, certified > log2({threshold})")


def alternating():
    M = [[1+6*(word(d, b, c, a) == I) for c, d in P] for a, b in P]
    assert all(row.count(7) == 6 for row in M)
    assert all(col.count(7) == 6 for col in zip(*M))
    certify("One loop, four crossings", M, [16, 4]+[1]*16, 6)
    # H = log2(36) - (16*4 + 4*2)/36 = log2(9).
    assert 16**16 * 4**4 == 4**36
    near = [[1+48*(word(d, b, c, a) == I) for c, d in P] for a, b in P]
    certify("Same loop at L=48", near, [81, 64]+[16]*16, 6)


def two_loops():
    def F(h):
        return 1+12*(h == I)

    def B(h):
        return 1+12*(h == t)

    assert all(f(word(k, h, inv(k))) == f(h)
               for k, h, f in product(K, G, (F, B)))
    M = [[F(word(p, u, q))*B(word(p, v, q)) for u, v in P] for p, q in P]
    labels = Counter()
    for row, (p, q) in zip(M, P):
        x, y = inv(word(q, p)), word(inv(p), t, inv(q))
        labels[x, y] += 1
        assert row == [(1+12*(x == u))*(1+12*(y == v)) for u, v in P]
        for k in K:
            assert M[P.index((word(k, p), word(q, inv(k))))] == row
    assert len(labels) == 18 and set(labels.values()) == {2}
    assert len({word(q, p) for p, q in P}) == 6
    certify("Two loops, base inside common path", M, [32]*8+[52]*8+[72, 97], 6)
    changed = [[F(word(u, q, p))*B(word(v, q, p)) for u, v in P] for p, q in P]
    assert rank(changed) == 6
    print("  moving both bases to the crossing changes the law, rank 6")
    f = dict(zip(G, (1, 2, 3, 4, 5, 6)))
    g = dict(zip(G, (2, 3, 5, 7, 11, 13)))
    assert any(g[word(t, h, t)] != g[h] for h in G)
    unrestricted = [[f[word(p, u, q)]*g[word(p, v, q)] for u, v in P] for p, q in P]
    assert rank(unrestricted) == 28
    print("  separate example without turn invariance, rank 28")


def alphabets():
    choices = [((t, (0, 2, 1)), 3, [81, 16, 9]),
               (tuple(g for g in G if g not in K), 6, [81, 16, 36, 9, 9, 9])]
    for letters, L, weights in choices:
        rows = tuple(product(letters, repeat=2))
        assert len({word(*r) for r in rows}) == len(weights)
        M = [[1+L*(word(d, c, b, a) == I) for c, d in rows] for a, b in rows]
        certify(f"{len(letters)} link values, {len(weights)} path products",
                M, weights, len(letters))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    assert rank([[1, 1], [1, 1]]) == 1 and rank([[1, 0], [0, 1]]) == 2
    alternating()
    two_loops()
    alphabets()
