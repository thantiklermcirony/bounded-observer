"""What changes when the reader must update its own approximate record?

Standard library, Python 3.11+. All losses are exact absolute errors.
The input table has one row per history and one column per terminal
action, preceded by the immediate reading. The clock stage is visible.
"""
from fractions import Fraction
from itertools import product

TABLE = ((0, 7, 0), (0, 13, 0), (20, 20, 0))


def span(values):
    """Twice the best worst absolute error for one scalar decoder output."""
    return max(values) - min(values)


def masks(n, k):
    # Every partition has an equivalent naming with first code zero.
    for other in product(range(k), repeat=n-1):
        yield (0, *other)


def all_pairs(values, codes):
    return max(span([x for x, c in zip(values, codes) if c == i]) for i in set(codes))


def fresh(rows, k):
    """Full input available separately to each encoder at each depth.

    At the initial checkpoint each code can store a whole reply table.
    At the next one choose a new code from the raw resulting history.
    """
    columns = tuple(zip(*rows))
    first = min(max(all_pairs(col, code) for col in columns) for code in masks(len(rows), k))
    last = [x for row in rows for x in row[1:]]
    second = min(all_pairs(last, code) for code in masks(len(last), k))
    return Fraction(max(first, second), 2)


def rolling(rows, k):
    """Only the retained code and the next action enter the transition."""
    now = tuple(row[0] for row in rows)
    a = len(rows[0]) - 1
    last = [x for row in rows for x in row[1:]]
    best = None
    for code in masks(len(rows), k):
        # Relabel terminal states so the first transition outputs code 0.
        for transitions in masks(k*a, k):
            after = [transitions[a*c+j] for c in code for j in range(a)]
            cost = max(all_pairs(now, code), all_pairs(last, after))
            if best is None or cost < best:
                best = cost
    return Fraction(best, 2)


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print("codes    fresh at both stages    update from memory")
    for k, pair in enumerate(((10, 10), (Fraction(7, 2), Fraction(13, 2)), (Fraction(3), Fraction(3))), 1):
        a, b = fresh(TABLE, k), rolling(TABLE, k)
        print(f"{k:5}    {str(a):>20}    {str(b):>18}")
        assert (a, b) == pair
    # A control with the middle reading unchanged after either history.
    simpler = ((0, 7, 0), (0, 7, 0), (20, 20, 0))
    assert fresh(simpler, 2) == rolling(simpler, 2) == Fraction(7, 2)
    for order in ((2, 1, 0), (1, 2, 0)):
        assert rolling(tuple(TABLE[i] for i in order), 2) == Fraction(13, 2)
    assert rolling(tuple((x, z, y) for x, y, z in TABLE), 2) == Fraction(13, 2)
    print("Control and relabelling checks passed.")


if __name__ == "__main__":
    main()
