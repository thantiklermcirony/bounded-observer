"""What could a pre-assignment record tell us about a quiet break?

Synthetic arithmetic only. Python 3.10+ standard library. No file or network I/O.
Each row contains masses (n, y, s, a, r) on a common scale:
total, yes if asked, return if asked, both when asked, return in quiet.
The script checks population formulas against small integer populations.
"""
from collections import defaultdict
from fractions import Fraction as F
from itertools import combinations_with_replacement, product


def parts(row):
    """Mass bounds, endpoints at minimum changes, and minimum changes."""
    n, y, s, a, r = row
    if not (n > 0 and 0 <= y <= n and 0 <= s <= n and 0 <= r <= n
            and max(0, y+s-n) <= a <= min(y, s)):
        raise ValueError("inconsistent stratum")
    lo, hi = max(0, y+r-n), min(y, r)
    h = r-s
    lo0, hi0 = max(lo, a+min(0, h)), min(hi, a+max(0, h))
    assert lo <= lo0 <= hi0 <= hi
    assert hi-lo == min(y, n-y, r, n-r)
    return lo, hi, lo0, hi0, abs(h)


def totals(rows):
    return tuple(map(sum, zip(*(parts(row) for row in rows))))


def doubled(bounds, cap):
    """Twice each endpoint, in mass units. None means infeasible."""
    lo, hi, lo0, hi0, required = bounds
    spare = cap-required
    if spare < 0:
        return None
    return max(2*lo, 2*lo0-spare), min(2*hi, 2*hi0+spare)


def interval(rows, cap=1):
    """Exact population endpoints for positive rows of counts and fraction cap."""
    if not rows or not 0 <= cap <= 1:
        raise ValueError("need rows and a cap between 0 and 1")
    n = sum(row[0] for row in rows)
    pair = doubled(totals(rows), n*F(cap))
    return None if pair is None else tuple(F(v, 2*n) for v in pair)


def example():
    # Each group has 10 units of probability mass. Nothing here was observed.
    A = [(10, 8, 8, 7, 2), (10, 2, 2, 1, 8)]
    B = [(10, 8, 8, 7, 8), (10, 2, 2, 1, 2)]
    pooled = [tuple(map(sum, zip(*A)))]
    assert pooled == [tuple(map(sum, zip(*B)))]
    assert interval(A, F(1, 2)) is None
    assert interval(A, F(3, 5)) == (F(1, 10), F(1, 5))
    assert interval(A, F(7, 10)) == (F(1, 20), F(1, 5))
    assert interval(A) == (0, F(1, 5))
    assert interval(B) == (F(3, 10), F(1, 2))
    assert interval(pooled) == (0, F(1, 2))
    print("Invented probabilities. Each column uses one population-wide cap.")
    print("Record       minimum changes     cap 0        cap 3/5        cap 7/10       cap 1")
    for label, rows in (("Pooled", pooled), ("A", A), ("B", B)):
        row = []
        for cap in (0, F(3, 5), F(7, 10), 1):
            pair = interval(rows, cap)
            row.append("infeasible" if pair is None else "[%s, %s]" % pair)
        minimum = F(totals(rows)[-1], sum(r[0] for r in rows))
        print("%-15s %-14s %s" % (label, minimum, " ".join(x.ljust(14) for x in row).rstrip()))


def catalogue(maximum):
    # Enumerate every unordered integer population of binary (Y,R1,R0) triples
    # for a single group. Retain all possible (joint, change count) pairs.
    tab = defaultdict(set)
    triples = tuple(product((0, 1), repeat=3))
    count = 0
    for n in range(1, maximum+1):
        for people in combinations_with_replacement(triples, n):
            count += 1
            y, s, r = map(sum, zip(*people))
            a = sum(k*i for k, i, j in people)
            x = sum(k*j for k, i, j in people)
            c = sum(i != j for k, i, j in people)
            tab[n, y, s, a, r].add((x, c))
    print(count, "one-group latent tables,", len(tab), "different marginal records.")
    return tab


def combine(left, right):
    return {(x+y, f+g) for x, f in left for y, g in right}


def exhaustive(maximum=5):
    tab = catalogue(maximum)
    pairs = caps = impossible = halves = 0
    # Swap of group labels is immaterial. Unequal group sizes are included.
    for p, q in combinations_with_replacement(tab, 2):
        pairs += 1
        real = combine(tab[p], tab[q])
        # Two copies can use different latent tables with the same margins.
        copies = combine(real, real)
        bounds = totals((p, q))
        pooled = parts(tuple(a+b for a, b in zip(p, q)))
        n = p[0]+q[0]
        assert bounds[-1] == min(c for x, c in real)
        for cap in range(n+1):
            caps += 1
            xs = {x for x, c in real if c <= cap}
            x2 = {x for x, c in copies if c <= 2*cap}
            pair = doubled(bounds, cap)
            if pair is None:
                impossible += 1
                assert not xs and not x2
                continue
            l, u = pair
            if l % 2 or u % 2:
                halves += 1
            # Full integer sets, with inward rounding on the original grid.
            assert xs == set(range((l+1)//2, u//2+1))
            assert x2 == set(range(l, u+1))
            big = doubled(pooled, cap)
            assert big is not None and big[0] <= l <= u <= big[1]
    print(pairs, "unordered pairs of records. Each group has 1 to", maximum, "units.")
    print(caps, "integer cap checks,", impossible, "infeasible.")
    print(halves, "feasible cases with a half-integer population endpoint in count units.")
    print("PASS. All possible integer totals, doubled witnesses and pooling checks agree.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Please run without -O so assertions are enabled.")
    example()
    exhaustive()
