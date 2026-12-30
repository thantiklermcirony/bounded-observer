"""R446. Exact finite check of the rotating table witness in Witness.md.

Run python -B offsets.py with Python 3.11 or later. No random samples.
Bit a of the table integer is b_a. Visit j at offset a sees b_(a+j).
"""
from fractions import Fraction as F
from math import comb, isqrt


def history_blocks(n, k, p, q, d):
    """Tabulate matrix entries by XOR of the two observed input strings.

    The integer weights use denominator d**n. A first warning traces the
    incident bit directly, with no parity-vector expansion in this method.
    """
    r = d - p - q
    assert n >= k >= 1 and min(p, q, r) >= 0 and d > 0
    histories = []
    full_mass = 0
    for flag in range(n + 1):
        steps = flag - 1 if flag else n
        prefix = q * d ** (n - flag) if flag else 1
        for flips in range(1 << steps):
            a = flips.bit_count()
            weight = prefix * p ** a * r ** (steps - a)
            full_mass += weight
            if a + int(flag != 0) >= k:
                histories.append((flag, flips, weight))
    assert full_mass == d ** n

    blocks = []
    for diff in range(1 << n):
        row = [0] * (n + 1)
        for flag, flips, weight in histories:
            if flag and (diff >> (flag - 1)) & 1:
                continue
            odd = (flips & diff).bit_count() % 2
            row[flag] += -weight if odd else weight
        blocks.append(row)
    squares = [sum(x * x for x in row) for row in blocks]
    return [F(x, d ** n) for x in blocks[0]], squares


def all_tables(n, length, d, squares):
    """Sum tr(H^2) over every sign table by squaring actual block entries."""
    assert length >= n
    mask = (1 << n) - 1
    total = 0
    best = None
    pairs = [0] * (1 << n)
    for table in range(1 << length):
        doubled = table | (table << length)
        words = [(doubled >> j) & mask for j in range(1, length + 1)]
        # Diagonal plus both orientations of each off-diagonal entry.
        value = length * squares[0]
        pairs[0] += length
        for i, word in enumerate(words):
            for other in words[:i]:
                diff = word ^ other
                value += 2 * squares[diff]
                pairs[diff] += 2
        total += value
        if best is None or value < best:
            best, best_table = value, table

    count = 1 << length
    assert sum(pairs) == count * length ** 2
    # Direct squared overlaps, once for each nonempty symmetric difference.
    overlaps = []
    for subset in range(1, 1 << n):
        signed = sum((-v if (x & subset).bit_count() % 2 else v)
                     for x, v in enumerate(pairs))
        overlaps.append(F(signed, count * length ** 2))
    denom = (length * d ** n) ** 2
    return F(total, count * denom), F(best, denom), best_table, overlaps


def binomial_formula(n, k, length, p, q):
    """Use only binomial counts and the hypothesized 1/L overlap."""
    r = 1 - p - q
    masses, diagonal = [], F(0)
    for t in range(n + 1):
        warning = int(t != 0)
        steps = t - 1 if warning else n
        mass = F(0)
        for a in range(k - warning, steps + 1):
            copies = comb(steps, a)
            weight = q ** warning * p ** a * r ** (steps - a)
            mass += copies * weight
            # A warning gives two projections of half the history weight.
            diagonal += copies * weight ** 2 / (1 + warning)
        masses.append(mass)
    h = sum(masses)
    mean = ((length - 1) * diagonal + sum(x ** 2 for x in masses)) / length
    b = max(p ** k, q * p ** (k - 1) / 2)
    coarse = ((length - 1) * b * h + h ** 2) / length
    assert mean <= coarse
    return masses, mean, coarse


def lower(h, m, purity):
    """Round [h - sqrt(m*purity)]_+ down to six decimal places exactly."""
    unit = 10 ** 6
    y = m * purity * (unit * h.denominator) ** 2
    root = isqrt(y.numerator // y.denominator)
    upper = root + int(root ** 2 < y)
    result = max(0, (unit * h.numerator - upper) // h.denominator)
    assert (h - F(result + 1, unit)) < 0 or (h - F(result + 1, unit)) ** 2 < m * purity
    if result:
        assert h >= F(result, unit) and (h - F(result, unit)) ** 2 >= m * purity
    return f"{result // unit}.{result % unit:06d}"


def check(n, k, p, q, d, short=False, display=True):
    length = n if short else max(2 * n, n ** k)
    direct, squares = history_blocks(n, k, p, q, d)
    observed, best, table, overlaps = all_tables(n, length, d, squares)
    masses, mean, coarse = binomial_formula(n, k, length, F(p, d), F(q, d))
    h = sum(direct)
    assert direct == masses and 0 <= best <= observed <= h * h <= 1
    if short:
        # For N=L the full mask has a constant parity under every shift.
        assert overlaps[-1] == 1 and observed > mean
        print("Intentional short-table control, N = L =", n, "k =", k)
        print("Full-period squared overlap", overlaps[-1], "instead of", F(1, length))
        print("Actual mean purity", observed, "formula outside its range", mean)
        return

    assert set(overlaps) == {F(1, length)} and observed == mean
    if display:
        print("N", n, "k", k, "L", length, "tables", 1 << length)
        print("Squared overlap for all", len(overlaps), "nonempty differences", overlaps[0])
        print("Tail mass", h, "mean purity by both methods", observed)
        print("First minimum table integer", table, "purity", best)
        print("Rank 2 error lower bounds, coarse / exact mean / best table",
              *(lower(h, 2, x) for x in (coarse, mean, best)))


def main():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    print("R446, p = 1/(2N), q = 1/(3N), r = 1-p-q")
    print("Error bounds are rounded down to six decimal places.")
    for n, k in ((2, 1), (3, 1), (5, 1), (3, 2), (4, 2)):
        check(n, k, 3, 2, 6 * n)
    for p, q in ((0, 0), (0, 4), (4, 0), (2, 2), (0, 1), (1, 0)):
        for k in (1, 2):
            check(3, k, p, q, 4, display=False)
    print("12 boundary cases passed, including absent events and zero tail mass.")
    check(3, 1, 3, 2, 18, short=True)


if __name__ == "__main__":
    main()
