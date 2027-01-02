"""Binary-input channel join and independent two-sensor grid checks.

Python 3.11+, standard library only. Each output is a pair (P, Q).
Use integers, Fraction objects or rational strings for exact input.
"""
from decimal import Decimal, localcontext
from fractions import Fraction as F
from functools import lru_cache
from itertools import product


def channel(rows):
    """Validate one sensor and discard outcomes impossible in both states."""
    entries = []
    for p, q in rows:
        p, q = F(p), F(q)
        if min(p, q) < 0:
            raise ValueError("Negative probability")
        if p or q:
            entries.append((p, q))
    if sum(p for p, _ in entries) != 1 or sum(q for _, q in entries) != 1:
        raise ValueError("Each conditional distribution must sum to one")
    return entries


def join(sensors):
    """Return the exact (P, Q) increments of the least upper ROC envelope."""
    points = {(F(0), F(0)), (F(1), F(1))}
    for sensor in sensors:
        # P/(P+Q) is monotone in P/Q and handles infinite likelihood ratios.
        rows = sorted(channel(sensor), key=lambda r: r[0] / sum(r), reverse=True)
        x = y = F(0)
        for p, q in rows:
            x, y = x + q, y + p
            points.add((x, y))
    hull = []
    for x, y in sorted(points):
        while len(hull) >= 2:
            (a, b), (c, d) = hull[-2:]
            if (c-a)*(y-d) < (d-b)*(x-c):
                break
            hull.pop()
        hull.append((x, y))
    return [(d-b, c-a) for (a, b), (c, d) in zip(hull, hull[1:])]


def affinity(rows, digits=40):
    """Evaluate a sum of square roots, retaining exact radicands until here."""
    with localcontext() as ctx:
        ctx.prec = digits + 12
        total = Decimal(0)
        for p, q in channel(rows):
            r = p*q
            total += (Decimal(r.numerator) / r.denominator).sqrt()
        ctx.prec = digits
        return +total


def maximum(sensors, digits=40):
    """Return the exact radical terms of the maximum and its decimal value."""
    rows = join(sensors)
    return [p*q for p, q in rows], affinity(rows, digits)


def binary(a, b, scale):
    return [(F(a, scale), F(b, scale)), (F(scale-a, scale), F(scale-b, scale))]


def tables(a, b, scale):
    """All two-by-two integer tables with first row a and first column b."""
    for x in range(max(0, a+b-scale), min(a, b)+1):
        yield (x, a-x, b-x, scale-a-b+x)


@lru_cache(maxsize=8192)
def root(n):
    with localcontext() as ctx:
        ctx.prec = 52
        return Decimal(n).sqrt()


def grid_max(a, b, c, d, scale):
    """Enumerate P and Q tables independently, without invoking the hull."""
    with localcontext() as ctx:
        ctx.prec = 52
        return max(sum(root(x*y) for x, y in zip(ps, qs))
                   for ps in tables(a, c, scale)
                   for qs in tables(b, d, scale)) / scale


def checks():
    a, b = binary(9, 1, 16), binary(15, 7, 16)
    rows = join([a, b])
    expected = [(F(9, 16), F(1, 16)), (F(6, 16), F(6, 16)),
                (F(1, 16), F(9, 16))]
    assert rows == expected
    # Nonzero cells (first, first), (second, first), (second, second).
    assert rows[0] == a[0] and rows[-1] == b[-1]
    assert maximum([a, b])[1] == grid_max(9, 1, 15, 7, 16) == Decimal("0.75")
    print("A and B affinities", affinity(a), affinity(b))
    print("join (P,Q) in sixteenths", [(int(16*p), int(16*q)) for p, q in rows])
    print("join and best denominator-16 coupling", affinity(rows))

    split = [(F(3, 16), F(1, 16)), (F(3, 16), F(5, 16)),
             (F(3, 8), F(1, 8)), (F(2, 8), F(4, 8))]
    assert join([split]) == join([split, split[::-1], [(1, 1), (0, 0)]])
    assert join([a, b, a, [(1, 1)]]) == rows
    assert join([a, [(1, 0), (0, 1)]]) == [(1, 0), (0, 1)]
    assert join([]) == [(1, 1)]
    print("multiple sensors, split outcomes, ties and zero probabilities passed")

    # A redundant uninformative channel needs a refined coupling grid.
    c, d = binary(2, 1, 3), binary(1, 1, 3)
    coarse, fine = grid_max(2, 1, 1, 1, 3), grid_max(6, 3, 3, 3, 9)
    exact = maximum([c, d])[1]
    assert coarse < exact and abs(fine - exact) < Decimal("1e-38")
    print("best denominator-3 coupling", coarse)
    print("best denominator-9 coupling", fine)
    print("unrestricted maximum", exact)

    total = hits = 0
    with localcontext() as ctx:
        ctx.prec = 50
        tolerance = Decimal("1e-38")
        for scale in range(1, 6):
            for a, b, c, d in product(range(scale+1), repeat=4):
                left, right = binary(a, b, scale), binary(c, d, scale)
                hull = join([left, right])
                assert hull == join([right, left])
                optimum = affinity(hull)
                grid = grid_max(a, b, c, d, scale)
                assert grid <= optimum + tolerance
                assert optimum <= min(affinity(left), affinity(right)) + tolerance
                if abs(grid - optimum) <= tolerance:
                    hits += 1
                else:
                    # The larger binary channel's 2-by-2 simulation equations
                    # suggest this refinement. Still enumerate every coupling.
                    k = scale * max(abs(a-b), abs(c-d))
                    refined = grid_max(k*a, k*b, k*c, k*d, k*scale)
                    assert abs(refined - optimum) <= tolerance
                total += 1
    print("ordered binary pairs across denominators 1 to 5", total)
    print("grid matched within 1e-38", hits, "strictly below", total-hits)
    print("matched on original or refined grid", total)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so the checks are enabled")
    checks()
