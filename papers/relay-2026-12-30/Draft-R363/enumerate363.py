"""R363. Exact joint multiplicity tables. Run with Python 3.11+, no packages.

Each m[i][j] is the unnormalized trace of one product of minimal
projections, one from each indexed simple block of two commuting unital
complex control algebras. The code checks the integer criterion only.
It counts ordered multiplicity-vector pairs, not implementing unitaries.
"""
from itertools import combinations, product
from math import gcd, isqrt, prod


def splits(m):
    """Use the first row and column as a spanning tree, then test every chord."""
    if not m or not m[0] or any(len(row) != len(m[0]) for row in m):
        raise ValueError("expected a nonempty rectangular table")
    if any(type(x) is not int or x < 0 for row in m for x in row):
        raise ValueError("expected nonnegative integer multiplicities")
    if min(m[0]) == 0 or any(row[0] == 0 for row in m):
        return set()

    # Primitive right multiplicities are determined by the first row.
    g = gcd(*m[0])
    s = tuple(x // g for x in m[0])
    if any(row[0] % s[0] for row in m):
        return set()
    r = tuple(row[0] // s[0] for row in m)
    if any(x != a * b for a, row in zip(r[1:], m[1:])
           for b, x in zip(s[1:], row[1:])):
        return set()

    # Any integer right vector parallel to primitive s is an integer
    # multiple d*s. Hence d must divide every entry of r.
    h = gcd(*r)
    divisors = {d for k in range(1, isqrt(h) + 1) if h % k == 0
                for d in (k, h // k)}
    return {(tuple(a // d for a in r), tuple(b * d for b in s))
            for d in divisors}


def direct(a, b, bound):
    """Independent oracle. Every positive factor is at most the cell bound."""
    truth = {}
    for choices in product(range(1, bound + 1), repeat=a + b):
        r, s = choices[:a], choices[a:]
        table = tuple(x * y for x in r for y in s)
        if max(table) <= bound:
            truth.setdefault(table, set()).add((r, s))
    return truth


def check(a, b, bound):
    oracle = direct(a, b, bound)
    rectangles = [(i*b+j, i*b+l, k*b+j, k*b+l)
                  for i, k in combinations(range(a), 2)
                  for j, l in combinations(range(b), 2)]
    total = possible = ambiguous = 0
    for cells in product(range(bound + 1), repeat=a*b):
        m = tuple(cells[i:i+b] for i in range(0, a*b, b))
        got = splits(m)
        # Test all two-by-two minors independently of the tree reconstruction.
        rank_one_positive = min(cells) > 0 and all(
            cells[p] * cells[t] == cells[q] * cells[v]
            for p, q, v, t in rectangles)
        if got != oracle.get(cells, set()) or bool(got) != rank_one_positive:
            raise AssertionError((m, got, oracle.get(cells), rank_one_positive))
        if got:
            h = gcd(*cells)
            if len(got) != sum(h % k == 0 for k in range(1, h + 1)):
                raise AssertionError(("divisor count", m, got))
        total += 1
        possible += bool(got)
        ambiguous += len(got) > 1
    if total != (bound + 1)**(a*b) or possible != len(oracle):
        raise AssertionError("incomplete enumeration")
    print(f"{a} x {b}   0..{bound:<2}  {total:>7}  {possible:>7}  {ambiguous:>7}")
    return total, possible, ambiguous


def margins(m):
    return tuple(map(sum, m)), tuple(map(sum, zip(*m)))


def examples():
    # Commutative blocks. All four joint cells are present in each device.
    good = ((2, 2), (2, 2))
    bad = ((1, 3), (3, 1))
    if margins(good) != margins(bad) or splits(bad):
        raise AssertionError("margin comparison")
    if splits(good) != {((1, 1), (2, 2)), ((2, 2), (1, 1))}:
        raise AssertionError("ordered splits")
    print("Equal row and column sums:", margins(good))
    for m in (good, bad):
        print(m, "ordered pairs:", sorted(splits(m)))
    print("Allowed ordered dimensions for the first table:",
          sorted((sum(r), sum(s)) for r, s in splits(good)))

    # First tree fits both. A single unseen chord distinguishes them.
    tree = ((6, 10), (9, 15))
    changed = ((6, 10), (9, 14))
    if splits(tree) != {((2, 3), (3, 5))} or splits(changed):
        raise AssertionError("unchecked chord")
    print("First row (6, 10) and first column (6, 9) require 15. A 14 fails.")

    # Large common factor, primitive vectors, square and mixed prime powers.
    h = 2**4 * 3**2 * 5**2
    large = tuple(tuple(h * x * y for y in (3, 5, 7)) for x in (2, 3))
    if len(splits(large)) != prod((5, 3, 3)):
        raise AssertionError("prime powers")
    print("Common factor", h, "gives", len(splits(large)), "ordered pairs.")


if __name__ == "__main__":
    examples()
    print("shape   entries   tables      fit   >1 fit")
    tests = [(1, 1, 48), (1, 3, 12), (3, 1, 12), (2, 2, 12),
             (2, 3, 6), (3, 2, 6), (3, 3, 3)]
    counts = [check(*case) for case in tests]
    total, possible, ambiguous = map(sum, zip(*counts))
    print("Total tables:", total, "Compatible:", possible, "Ambiguous:", ambiguous)
    print("All ordered pairs, positivity and rank tests, and divisor counts agree.")
