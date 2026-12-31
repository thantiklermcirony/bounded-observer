"""Exact support audit for two unpaired positive marginal histograms.

Python 3.11 standard library. Run python -B R521-unmatched.py with assertions on.
All entries and tests are integers. Margins are canonical up to permuting
types on either side and interchanging the sides. Supports stay labeled.
"""
from functools import lru_cache
from itertools import combinations_with_replacement, product
from math import gcd


def normalize(left, right):
    assert left and right and min(*left, *right) > 0 and sum(left) == sum(right)
    d = gcd(*left, *right)
    a, b = [tuple(sorted(x//d for x in side)) for side in (left, right)]
    return (a, b) if (len(a), a) <= (len(b), b) else (b, a)


@lru_cache(None)
def partitions(side):
    """All multisets of block sums. Blocks with equal sums stay distinct."""
    if not side:
        return {()}
    out = set()
    for blocks in partitions(side[1:]):
        out.add(tuple(sorted(blocks+(side[0],))))
        for i in range(len(blocks)):
            merged = blocks[:i]+(blocks[i]+side[0],)+blocks[i+1:]
            out.add(tuple(sorted(merged)))
    return out


def balanced_max(a, b):
    return max(map(len, partitions(a) & partitions(b)))


def pieces(rows):
    """Rows are bit sets of neighboring columns. No isolated vertices."""
    remaining = list(rows)
    count = 0
    while remaining:
        count += 1
        live = remaining.pop()
        while True:
            found = next((i for i, row in enumerate(remaining) if live & row), None)
            if found is None:
                break
            live |= remaining.pop(found)
    return count


@lru_cache(None)
def supports(m, n):
    """List every support and its Hall tests once for each shape."""
    full = (1 << n)-1
    out = []
    for rows in product(range(1, full+1), repeat=m):
        neighbors = [0]
        for row in rows:
            neighbors += [bits | row for bits in neighbors]
        if neighbors[-1] != full:
            continue
        mask = sum(row << (i*n) for i, row in enumerate(rows))
        e = mask.bit_count()
        tests = []
        for subset, cols in enumerate(neighbors):
            # If cols is full and subset proper, omitted margins are at
            # least one unit. Their e-fold mass covers all crossing edges.
            if not subset or cols == full:
                continue
            cross = sum((row & cols).bit_count() for i, row in enumerate(rows)
                        if not (subset >> i) & 1)
            tests.append((subset, cols, cross))
        out.append((mask, e, pieces(rows), tests))
    return out


def totals(side):
    v = [0]
    for x in side:
        v += [s+x for s in v]
    return v


def feasible(e, tests, left, right):
    # For e edges scale margins by e and reserve one unit per chosen edge.
    # Residual margins are nonnegative. For row subset S the exact residual
    # Hall test is e*(b[N(S)]-a[S]) >= number of edges from outside S to N(S).
    # Sufficiency follows by integer max flow and rescaling. For necessity,
    # any real full-support plan makes the integer slack strictly positive
    # whenever a crossing exists. Equivalently, integral transportation
    # vertices give an integer plan using each possible edge. Average one
    # such plan per edge to get entries at least 1/e simultaneously.
    for s, t, cross in tests:
        if e*(right[t]-left[s]) < cross:
            return False
    return True


def integer_supports(a, b):
    """Independent small check by enumerating every integer table."""
    n = len(b)
    out = set()

    def visit(i, residual, prefix):
        options = ((residual,) if i == len(a)-1 else
                   product(*(range(min(a[i], col)+1) for col in residual)))
        for row in options:
            if sum(row) != a[i]:
                continue
            mask = prefix | sum(1 << (i*n+j) for j, x in enumerate(row) if x)
            if i == len(a)-1:
                out.add(mask)
            else:
                visit(i+1, tuple(col-x for col, x in zip(residual, row)), mask)

    visit(0, b, 0)
    return out


def audit(left, right, crosscheck=False):
    a, b = normalize(left, right)
    m, n, total = len(a), len(b), sum(a)
    ax, by = totals(a), totals(b)
    integral = integer_supports(a, b) if crosscheck else None
    best, how_many = {}, 0
    all_graphs = supports(m, n)
    for mask, e, c, tests in all_graphs:
        usable = feasible(e, tests, ax, by)
        if integral is not None:
            # An exact real support is the union of integer supports that
            # use only its edges. The union may exceed every single table.
            union = 0
            for candidate in integral:
                if candidate & mask == candidate:
                    union |= candidate
            assert usable == (union == mask)
        if usable:
            how_many += 1
            best[c] = min(best.get(c, e), e)
    cap = balanced_max(a, b)
    assert max(best) == cap and set(best) == set(range(1, cap+1))
    expected = {c: m+n-c+int(total < m+n-c) for c in range(1, cap+1)}
    assert best == expected, (a, b, best, expected)
    return total, tuple(best[c] for c in range(1, cap+1)), len(all_graphs), how_many


def exhaustive():
    # A includes dimensions one and two, and the transpose handles B < A.
    for group, shapes, limit in [
        ("up to 3x3", list(combinations_with_replacement((1, 2, 3), 2)), 16),
        ("up to 3x4 extra", [(1, 4), (2, 4), (3, 4)], 10),
        ("4x4 extra", [(4, 4)], 8),
    ]:
        cases = tested = used = dual = 0
        for total in range(1, limit+1):
            sides = {k: [a for a in combinations_with_replacement(range(1, total+1), k)
                         if sum(a) == total] for k in range(1, 5)}
            for m, n in shapes:
                for a, b in product(sides[m], sides[n]):
                    if gcd(*a, *b) != 1 or (m == n and b < a):
                        continue
                    independent = total <= 8 and n <= 3
                    _, _, checked, accepted = audit(a, b, independent)
                    cases += 1
                    tested += checked
                    used += accepted
                    dual += independent*checked
        print(f"{group}  N <= {limit}  margins={cases}  supports={tested}  "
              f"feasible={used}  integer-union checks={dual}")


def examples():
    print("Examples. Entries of minima are ordered by component count starting at one.")
    for left, right, target in [
        ((17,), (17,), (1,)),
        ((6,), (1, 2, 3), (3,)),
        ((8, 8), (8, 8), (4, 2)),
        ((1, 2), (1, 2), (3, 2)),
        ((1, 3), (2, 2), (3,)),
        ((1, 1, 1), (1, 1, 1), (6, 5, 3)),
        ((1, 1, 3), (1, 2, 2), (5, 4)),
        ((1, 2, 3), (2, 2, 2), (5, 4)),
        ((1, 1, 1, 1), (1, 1, 1, 1), (8, 7, 6, 4)),
    ]:
        total, minima, _, _ = audit(left, right)
        assert minima == target
        print(f"{left} vs {right}   primitive N={total}   c_max={len(minima)}   minima={minima}")
    print("Continuity control. Perturb both weights on the right by opposite amounts 1/(2M).")
    for u in (10, 10**6, 10**18):
        even, tilted = (u, u), (u-1, u+1)
        _, a, _, _ = audit(even, tilted)
        _, b, _, _ = audit(tilted, tilted)
        assert a == (3,) and b == (3, 2)
        print(f"M={u}   right only={a}   both margins equally tilted={b}")


if __name__ == "__main__":
    exhaustive()
    examples()
