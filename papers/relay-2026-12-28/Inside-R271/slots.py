"""R271. Exact finite-pointer calculation and an independent vertex LP.

The input weights w are nonnegative integers, giving G_i = d*w_i/sum(w).
Every optimization and equality comparison uses integer or rational arithmetic.
Floating point only replays a maximizing isometry and formats its witness.
"""

from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement
from math import ceil, sqrt
from random import Random


def scaled(weights):
    d, mass = len(weights), sum(weights)
    assert d > 0 and mass > 0 and min(weights) >= 0
    return tuple(d*w-mass for w in weights), d*mass


def optimize(weights, m):
    """Return exact TV, number of positive pointer slots, and trace in them."""
    assert m >= 1
    z, unit = scaled(weights)
    h = sorted(z, reverse=True)
    d = len(h)
    prefix = [0]
    for val in h:
        prefix.append(prefix[-1]+val)
    best, witness = Q(0), (0, Q(0))
    for k in range(1, m):
        ell = m-k
        # All breakpoints of both scaled, linearly interpolated sums are
        # integers. Between consecutive integers also check their intersection.
        prev = None
        for x in range(d+1):
            i, r = divmod(x, k)
            j, s = divmod(d-x, ell)
            upper = k*prefix[i] + (r*h[i] if r else 0)
            lower = ell*prefix[d-j] - (s*h[d-j-1] if s else 0)
            val = min(upper, lower)
            if val > best:
                best, witness = Q(val), (k, Q(x))
            if prev is not None:
                a, b = prev
                if (a-b)*(upper-lower) < 0:
                    t = Q(b-a, (upper-lower)-(a-b))
                    val = a+t*(upper-a)
                    assert 0 < t < 1 and val == b+t*(lower-b)
                    if val > best:
                        best, witness = val, (k, x-1+t)
            prev = upper, lower
    return best/unit, witness[0], witness[1]


def benchmarks(weights):
    """Unital distance, unrestricted normalized TV, first saturating m."""
    z, unit = scaled(weights)
    d = len(z)
    lo, hi = min(z), max(z)
    if hi == lo:
        return Q(0), Q(0), 1
    star = Q(-d*lo, hi-lo)
    slots = ceil(star/z.count(hi)) + ceil((d-star)/z.count(lo))
    return Q(sum(max(0, v) for v in z), unit), star*hi/unit, slots


def vertex_lp(weights, m):
    """Direct box LP in d*m diagonal entries. No ordering or k is assumed.

    Each entry lies in [0,1], their sum is d and the h-weighted sum is zero.
    The LP for any pointer event attains a maximum on a vertex. With two
    equalities at most two entries there can be fractional. If fractional,
    their sum is one. Maximize over all events by summing positive deviations.
    Every candidate below is realized by d orthogonal columns, so the relaxed
    box upper bound is also attained without an auxiliary register.
    """
    z, unit = scaled(weights)
    d = len(z)
    cells = range(d*m)
    value = [z[i//m] for i in cells]
    best_num, best_den = -1, 1
    witness = None
    for full in combinations(cells, d-1):
        dev = [0]*m
        for i in full:
            dev[i % m] += value[i]
        target = -sum(dev)
        below, above = [], []
        for i in cells:
            if i in full:
                continue
            if value[i] < target:
                below.append(i)
            elif value[i] > target:
                above.append(i)
            else:
                # An integral vertex with d occupied coordinates.
                dev[i % m] += value[i]
                num = sum(t for t in dev if t > 0)
                dev[i % m] -= value[i]
                if num*best_den > best_num:
                    best_num, best_den = num, 1
                    witness = (full, ((i, Q(1)),))
        for i in below:
            for j in above:
                den = value[j]-value[i]
                first = value[j]-target
                delta = [den*t for t in dev]
                delta[i % m] += first*value[i]
                delta[j % m] += (den-first)*value[j]
                assert sum(delta) == 0
                num = sum(t for t in delta if t > 0)
                if num*best_den > best_num*den:
                    best_num, best_den = num, den
                    witness = (full, ((i, Q(first, den)), (j, Q(den-first, den))))
    assert witness is not None
    optimum = Q(best_num, best_den*unit)
    check_isometry(weights, m, witness, optimum)
    return optimum


def check_isometry(weights, m, witness, optimum):
    """The d columns have disjoint supports in the d by m output space."""
    d = len(weights)
    full, last = witness
    columns = [[(i, 1.0)] for i in full] + [[(i, sqrt(p)) for i, p in last]]
    assert len(columns) == d
    used = set()
    before, after = [0.0]*m, [0.0]*m
    for col in columns:
        assert abs(sum(a*a for _, a in col)-1) < 1e-14
        for cell, amp in col:
            assert 0 <= cell < d*m and cell not in used
            used.add(cell)
            i, j = divmod(cell, m)
            before[j] += amp*amp/d
            after[j] += amp*amp*weights[i]/sum(weights)
    assert abs(sum(before)-1) < 1e-14 and abs(sum(after)-1) < 1e-14
    tv = sum(abs(p-q) for p, q in zip(before, after))/2
    assert abs(tv-float(optimum)) < 1e-14


def sweep(weights):
    d = len(weights)
    distance, limit, first = benchmarks(weights)
    tv = [optimize(weights, m)[0] for m in range(1, d+3)]
    assert tv[0] == 0 and tv[1] == tv[2] == distance
    assert (tv[3] > distance) == (len(set(weights)) >= 3)
    assert all(x <= y <= limit for x, y in zip(tv, tv[1:]))
    assert first == tv.index(limit)+1
    return tv


def main():
    rng = Random(271)
    checks = 0
    for d, largest, count in ((2, 6, 5), (3, 5, 8), (4, 4, 6), (5, 3, 3)):
        for _ in range(count):
            weights = [rng.randrange(11) for _ in range(d)]
            if sum(weights) == 0:
                weights[0] = 1
            tv = sweep(weights)
            for m in range(1, largest+1):
                expected = optimize(weights, m)[0] if m > len(tv) else tv[m-1]
                assert vertex_lp(weights, m) == expected
                checks += 1
    for weights, m in (((1, 1, 1), 4), ((0, 1, 2), 4), ((0, 1, 2, 4), 5),
                       ((1, 3, 5, 7, 11), 4)):
        assert vertex_lp(weights, m) == optimize(weights, m)[0]
        checks += 1
    print(checks, "exact vertex LP comparisons and maximizing isometry replays passed.")
    count = 0
    for d in range(2, 9):
        for weights in combinations_with_replacement(range(5), d):
            if sum(weights):
                sweep(weights)
                count += 1
    print(count, "nondecreasing integer weight lists checked, d=2..8, weights 0..4, positive sum.")
    print("m=2,3 give D. At m=4 strict improvement iff at least three distinct weights.")
    print("First saturation agrees with both endpoint multiplicities. Flat G starts at m=1.")
    for weights in ((1, 1, 5, 5), (0, 1, 2), (1, 1, 1, 4, 5, 5), (0, 1, 2, 3, 5, 8)):
        distance, limit, first = benchmarks(weights)
        print("weights", weights, "D", distance, "limit", limit, "first m", first)
        print(" m  positive group k   trace x      exact TV")
        for m in range(2, max(4, first)+1):
            tv, k, x = optimize(weights, m)
            print(f"{m:2d} {k:17d} {str(x):>9} {str(tv):>13}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    main()
