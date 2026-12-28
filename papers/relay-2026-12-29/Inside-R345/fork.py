"""R345. Exact shortest-word search on a programmed four-site star.

Run python -B fork.py with Python 3.10 or later. No dependencies.
Bits in a printed ket are hub, data leaf 1, helper leaf 2, record leaf 3
for the displayed example. In the search, any site can be data or record.
The integer mask for site j is 1 << j, including hub j = 0.
"""

from itertools import permutations


ZERO = (0, 0, 0, 0)
ONE = (1, 0, 0, 0)
WORD = "21133221"
LIMIT = len(WORD)
MASKS = range(16)


def basis(k):
    return tuple(ONE if i == k else ZERO for i in MASKS)


def gate(vec, j):
    """At depth n the tuple (a,b,c,d) denotes
    ((a + b sqrt(2)) + i (c + d sqrt(2))) / sqrt(2)^n.
    Unchanged amplitudes acquire a numerator factor sqrt(2).
    For unequal occupations the new numerator is self + i partner.
    """
    edge = 1 | (1 << j)

    def entry(i):
        a, b, c, d = vec[i]
        if i & edge in (0, edge):
            return (2 * b, a, 2 * d, c)
        e, f, g, h = vec[i ^ edge]
        return (a - g, b - h, c + e, d + f)

    return tuple(entry(i) for i in MASKS)


def fixed_bits(column, k, depth):
    """Return masks of sites guaranteed to be zero and one, respectively.

    Audit total squared norm and conservation of occupation for each column.
    """
    zeros = ones = 15
    scalar = radical = 0
    for i, value in enumerate(column):
        if value == ZERO:
            continue
        assert i.bit_count() == k.bit_count()
        zeros &= ~i
        ones &= i
        a, b, c, d = value
        scalar += a * a + 2 * b * b + c * c + 2 * d * d
        radical += 2 * (a * b + c * d)
    assert scalar == 2**depth and radical == 0
    return zeros, ones


def search():
    """Every chronological word, both data values and all eight blanks.

    Test all six choices of a distinct record and its polarity by masks.
    No restriction is imposed on the remaining output sites.
    """
    inputs = [(d, k) for d in range(4) for k in MASKS if k & (1 << d) == 0]
    counts = [0] * (LIMIT + 1)
    hits = []

    def visit(word, table):
        n = len(word)
        counts[n] += 1
        bits = [fixed_bits(col, k, n) for k, col in enumerate(table)]
        for d, blank in inputs:
            bit = 1 << d
            zero0, one0 = bits[blank]
            zero1, one1 = bits[blank | bit]
            same = zero0 & one1
            if not same & bit:
                continue
            for polarity, records in [(0, same & ~bit), (1, one0 & zero1)]:
                for r in range(4):
                    if records & (1 << r):
                        hits.append((word, d, blank, r, polarity))
        if n < LIMIT:
            for leaf in (1, 2, 3):
                visit(word + str(leaf), [gate(col, leaf) for col in table])

    visit("", [basis(i) for i in MASKS])
    assert counts == [3**n for n in range(LIMIT + 1)]
    expected = set()
    for d, x, r in permutations((1, 2, 3)):
        word = f"{x}{d}{d}{r}{r}{x}{x}{d}"
        for blank in (1, (1 << x) | (1 << r)):
            expected.add((word, d, blank, r, 0))
            expected.add((word, d, blank, 0, 1))
    assert len(hits) == len(expected) and set(hits) == expected
    print("length    words    marked choices    successes")
    for n, count in enumerate(counts):
        wins = sum(len(row[0]) == n for row in hits)
        print(f"{n:6} {count:8} {count * 192:17} {wins:12}")
    print(f"Total: {sum(counts)} words, {sum(counts) * 192} marked choices.")
    print("Shortest words:", " ".join(sorted({row[0] for row in hits})))
    print("All hits equal six leaf permutations x two blanks x two record conventions.")
    print("Every column passed exact norm and occupation checks.")


def trace():
    print("Word:", WORD, "(hub 0, leaves 1, 2, 3; chronological)")
    print("Tuples mean (a + b sqrt(2) + i(c + d sqrt(2))) / sqrt(2)^n.")
    for b in (0, 1):
        vec = basis(1 | (b << 1))
        print(f"Input data {b}")
        for n, digit in enumerate("0" + WORD):
            if n:
                vec = gate(vec, int(digit))
            entries = [f"{i:04b}"[::-1] + " " + str(v)
                       for i, v in enumerate(vec) if v != ZERO]
            print(f"  n={n}   " + "   ".join(entries))
        target = 1 if b == 0 else 10
        expected = (-16, 0, 0, 0) if b == 0 else (0, 0, 16, 0)
        assert vec == tuple(expected if i == target else ZERO for i in MASKS)
    print("Exact outputs: -|1000>, i|0101>.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use ordinary Python without -O so assertions are checked.")
    trace()
    print()
    search()
