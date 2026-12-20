"""Synthetic probes for the three-clock theorem. Python 3.9+, standard library only.

Run `py clocks.py` or `python3 clocks.py`. The examples are mathematical
controls, not data from a physical experiment. No files or network needed.
"""

from fractions import Fraction
from itertools import combinations, product
from math import fsum, inf, log, prod
from random import Random


def loop(k, i, j, h):
    """Ratio between the forward and reverse products of the six thresholds."""
    return k[i][j]*k[j][h]*k[h][i] / (k[j][i]*k[h][j]*k[i][h])


def diagonal(records):
    """Threshold for positive diagonal matrices, evaluated over exact rationals."""
    return [[max(Fraction(a, b) for a, b in zip(x, y)) for y in records]
            for x in records]


def inside(z, p):
    """Membership oracle for the closed cone over a test section."""
    t, *u = z
    if t < 0:
        return False
    if p == inf:
        return max(map(abs, u)) <= t
    return fsum(abs(x)**p for x in u) <= t**p


def threshold(x, y, p):
    """Search by order alone for the first k such that k*y - x is in the cone."""
    def feasible(k):
        return inside([k*b-a for a, b in zip(x, y)], p)

    lo, hi = 0.0, 1.0
    while not feasible(hi):
        hi *= 2
    for _ in range(80):
        mid = (lo + hi) / 2
        if feasible(mid):
            hi = mid
        else:
            lo = mid
    return hi


def scaled_rows(points, scales):
    return [tuple(s*a for a in x) for s, x in zip(scales, points)]


def test_section(points, p):
    assert all(inside(x, p) for x in points)
    k = [[threshold(x, y, p) for y in points] for x in points]
    triples = list(combinations(range(len(k)), 3))
    ratios = [loop(k, *t) for t in triples]
    assert all(k[i][h] <= k[i][j]*k[j][h]*(1+1e-12)
               for i,j,h in product(range(len(k)), repeat=3))
    if p == 2:
        q = [x[0]**2 - fsum(a*a for a in x[1:]) for x in points]
        assert all(abs(log(k[i][j]/k[j][i]) - log(q[i]/q[j])) < 1e-12
                   for i, j in combinations(range(len(k)), 2))
    return ratios


def main():
    # Exact, commuting, three-level records. The cyclic failure is gauge invariant.
    for u in [Fraction(2), Fraction(1001, 1000)]:
        k = diagonal([(1, 1, 1), (u, 1, 1), (u, u, 1)])
        assert loop(k, 0, 1, 2) == 1/u
        assert diagonal(k) == k
        print(f"Exact three-record example, u={u}: forward/reverse = {1/u}")

    # Universal exact diagonal representation, tested on a directed distance
    # table obtained from an asymmetric weighted graph by shortest paths.
    rng = Random(1701)
    n = 8
    d = [[rng.randint(1, 15) if i != j else 0 for j in range(n)] for i in range(n)]
    for h, i, j in product(range(n), repeat=3):
        d[i][j] = min(d[i][j], d[i][h]+d[h][j])
    k = [[Fraction(2)**a for a in row] for row in d]
    assert diagonal(k) == k
    print("Eight directed clocks reproduced exactly by commuting records.")

    # A finite table passing every loop yet failing the two-level record test.
    equi = [[Fraction(1 if i == j else 2) for j in range(5)] for i in range(5)]
    assert diagonal(equi) == equi
    assert all(loop(equi, *t) == 1 for t in combinations(range(5), 3))
    c = (equi[0][1] + 1/equi[0][1])/2
    print("Five equidistant clocks, Gram eigenvalues:", 1+4*c, "and", 1-c, "(four times)")

    # Each set has the same eight rays in three coordinates on the section.
    # Each threshold is obtained by bisection and no quadratic distance formula.
    points = [(1, 0, 0, 0), (1, .5, 0, 0), (1, .25, .5, 0), (1, 0, .25, .5),
              (1, -.5, .25, .125), (1, .25, .125, -.25), (1, -.25, -.5, 0),
              (1, .125, -.25, .5)]
    relabelled = scaled_rows(points, [1.5, .75, 1.1, 2.5, .7, 3.0, .55, 2.2])
    print("Synthetic sections, 56 triples each, violation cutoff 1e-12")
    for p in [1, 2, 4, inf]:
        ratios = test_section(points, p)
        shifted = test_section(relabelled, p)
        discrepancy = max(abs(log(a/b)) for a,b in zip(ratios, shifted))
        assert discrepancy < 1e-12
        residuals = [abs(log(r)) for r in ratios]
        count = sum(v > 1e-12 for v in residuals)
        assert (count == 0) == (p == 2)
        print(f"p={p!s:3}: {count:2} violations, max |log ratio| = {max(residuals):.6g}, "
              f"max change after rescaling = {discrepancy:.3g}")


if __name__ == "__main__":
    main()
