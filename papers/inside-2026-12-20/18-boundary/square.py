"""Exact binary arithmetic for the square-lattice signal and all site cuts."""
from collections import Counter
import json
from pathlib import Path
import sys


def neighbours(p, side):
    """The origin is at the middle of the array of signed representatives."""
    x, y = p
    for dx, dy in ((-1, 0), (1, 0), (0, -1), (0, 1)):
        yield ((x + dx + side // 2) % side - side // 2,
               (y + dy + side // 2) % side - side // 2)


def signal(t, side):
    """Run the original two-step rule without the dyadic simplification."""
    past, now = set(), {(0, 0)}
    visited = now.copy()
    for _ in range(t):
        nxt = past.copy()
        for p in now:
            nxt.symmetric_difference_update(neighbours(p, side))
        past, now = now, nxt
        visited.update(now)
    return now, visited


def square(p):
    x, y = p
    assert (x + y) % 2 == 0
    return (x + y) // 2, (x - y) // 2


def valuation(k):
    if k == 0:
        return None
    return (abs(k) & -abs(k)).bit_length() - 1


def add(basis, vector):
    """Add one binary vector. The returned pivot allows an exact rollback."""
    while vector:
        k = vector.bit_length() - 1
        if k not in basis:
            basis[k] = vector
            return k
        vector ^= basis[k]
    return None


def rank(vectors):
    basis = {}
    for v in vectors:
        add(basis, v)
    return len(basis)


def full_cut_rank(region, side):
    """Direct lattice cut, with no square transformation or strip factorization."""
    index = {}
    def columns():
        for p in region:
            v = 0
            for q in neighbours(p, side):
                if q not in region:
                    v |= 1 << index.setdefault(q, len(index))
            yield v
    return rank(columns())


def pin_components(pins, L):
    labels = {(axis, s) for axis in (0, 1) for s in range(-L, L + 1)}
    parent = {x: x for x in labels}
    def find(x):
        while parent[x] != x:
            parent[x] = parent[parent[x]]
            x = parent[x]
        return x
    for u, v in pins:
        parent[find((0, u))] = find((1, v))
    return len({find(x) for x in labels})


def exhaustive(a, b, holes):
    """Visit both choices at every strip site, reusing partial column ranks."""
    left, right, counts, winners = {}, {}, Counter(), []
    def visit(i, placed):
        if i == len(a):
            cost = len(left) + len(right)
            counts[cost] += 1
            if not winners or cost < winners[0][0]:
                winners[:] = [(cost, placed)]
            elif cost == winners[0][0]:
                winners.append((cost, placed))
            return
        for basis, column, bit in ((left, a[i], 0), (right, b[i], 1 << i)):
            k = add(basis, column)
            visit(i + 1, placed | bit)
            if k is not None:
                del basis[k]
    visit(0, 0)
    assert sum(counts.values()) == 1 << len(a)
    assert winners == [(min(counts), sum(1 << i for i in holes))]
    return {str(cost): n for cost, n in sorted(counts.items())}


def check(j):
    n = 1 << j
    t, L, side = n - 1, n // 2, max(64, 4 * n)
    assert side > 2 * (n + 1)
    now, inside = signal(t, side)
    odd = {(u + v + 1, u - v) for u in range(-L, L)
           for v in range(-L, L)}
    assert now == odd
    previous = signal(L - 1, side)[1]
    assert inside == odd | {(2*x, 2*y) for x, y in previous}
    assert len(inside) == (4*n*n - 1) // 3
    strip = sorted({q for p in inside for q in neighbours(p, side)} - inside)
    grid = [square(p) for p in strip]
    pins = {(x + y, x - y) for x, y in previous}
    labels = range(-L, L + 1)
    assert set(grid) == {(u, v) for u in labels for v in labels} - pins
    assert len(grid) == (n + 1)**2 - (n*n - 1) // 3
    assert pin_components(pins, L) == j + 4
    ids = set(range(len(strip)))
    outer = {i for i, (u, v) in enumerate(grid) if max(abs(u), abs(v)) == L}
    holes = ids - outer
    assert len(outer) == 4 * n

    # Each column is read directly from the four torus neighbours.
    a, b, rows_a, rows_b = [], [], {}, {}
    for p in strip:
        x = y = 0
        for q in neighbours(p, side):
            if q in inside:
                x |= 1 << rows_a.setdefault(q, len(rows_a))
            else:
                assert (q[0] + q[1]) % 2
                y |= 1 << rows_b.setdefault(q, len(rows_b))
        a.append(x)
        b.append(y)
    assert {i for i, col in enumerate(b) if col} == outer
    ra, rb = rank(a), rank(b)
    rab = rank(x | (y << len(rows_a)) for x, y in zip(a, b))
    assert (ra, rb, rab) == (len(strip) - j - 3, 4*n, len(strip))
    assert full_cut_rank(inside, side) == ra
    assert full_cut_rank(inside | set(strip), side) == rb
    assert full_cut_rank(set(strip), side) == rab

    modes = [[i for i, p in enumerate(grid) if p[k] == z]
             for k in (0, 1) for z in (-L, L)]
    for d in range(j - 1):
        modes.append([i for i, (u, v) in enumerate(grid)
                      if (valuation(u) == d) != (valuation(v) == d)])
    for support in modes:
        value = 0
        for i in support:
            value ^= a[i]
        assert value == 0
    assert rank(sum(1 << i for i in s if i in outer) for s in modes) == j + 3

    optimum = rank(a[i] for i in sorted(outer))
    assert optimum == 4*t
    samples = [set(), ids, holes, outer, {min(outer)}, holes | {min(outer)},
               {i for i in ids if i % 3 == 1},
               {i for i, (u, v) in enumerate(grid) if u <= v}]
    if holes:
        samples.append(holes - {min(holes)})
    for placed in samples:
        components = pin_components(pins | {grid[i] for i in placed}, L)
        predicted = len(strip) - len(placed & holes) + 1 - components
        region = inside | {strip[i] for i in placed}
        assert full_cut_rank(region, side) == predicted
        assert predicted >= optimum and (predicted == optimum) == (placed == holes)
    row = dict(j=j, ticks=t, torus_side=side, visited=len(inside), strip=len(strip),
               holes=len(holes), rank_A=ra, rank_B=rb, rank_AB=rab,
               kernel_weights=[len(s) for s in modes], site_bits=optimum,
               mutual_information_bits=ra + rb - rab,
               direct_cut_checks=len(samples))
    if j <= 2:
        counts = exhaustive(a, b, holes)
        assert int(next(iter(counts))) == optimum
        row["all_cuts_by_bits"] = counts
    return row


if __name__ == "__main__":
    if not __debug__ or sys.argv[1:] not in ([], ["--record"]):
        raise SystemExit("Use python square.py [--record] with assertions enabled.")
    data = [check(j) for j in range(1, 8)]
    path = Path(__file__).with_suffix(".json")
    if sys.argv[1:]:
        path.write_bytes((json.dumps(data, indent=2) + "\n").encode())
    else:
        assert json.loads(path.read_bytes()) == data
    print("square: verified 7 sizes, 1,048,832 exhaustive site cuts")
