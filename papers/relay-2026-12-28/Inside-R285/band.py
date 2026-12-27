"""R285. Exact finite 5 percent thresholds for the centered reader.

For horizon N let b_j be the largest legal source path count at endpoint
separation j, over starting levels 0 through D. Reversal permits j>=0.
The exact collective denominator at j is choose(2N,N+j). The centered
reader replaces it by the number of paths from 0 to j staying in [-H,H].
For H>=D the latter contains every legal source history of that displacement.
The criterion in both cases is 20 b_j <= denominator for every j.
All comparisons use integers and each horizon is tried in increasing order.

N* is the unrestricted first horizon. H* is the smallest radius >=D in
this particular centered family reaching that horizon, with exits treated
as inconclusive. The constructions have charge width 2H* versus 2N*-2
for implementing the exact unrestricted projector on all inputs. The
former is a sufficient width for the detection task. It need not be
necessary among other readers. The printout also compares first horizons
at three fixed radii, with repeated radii intentional for small D.
"""

from itertools import accumulate, product
from math import comb


def unit(width, at):
    return [int(i == at) for i in range(width+1)]


def step(row):
    q = [0] + row + [0]
    return [l + 2*m + r for l, m, r in zip(q, q[1:], q[2:])]


def worst(rows):
    return [max(rows[i][i+j] for i in range(len(rows)-j))
            for j in range(len(rows))]


def enough(counts, den):
    assert len(counts) == len(den)
    return all(20*x <= y for x, y in zip(counts, den))


def smallest_band(d, n, counts):
    # H=N loses no paths. Keep the H>=D requirement even for short runs.
    for h in range(d, max(d, n)+1):
        row = unit(2*h, h)
        for _ in range(n):
            row = step(row)
        if enough(counts, row[h:h+d+1]):
            return h
    raise AssertionError("a band containing every path must suffice")


def table_row(d):
    radii = (max(d, 1), 2*d+1, 3*d+1)
    bands = {h: unit(2*h, h) for h in radii}
    src = [unit(d, i) for i in range(d+1)]
    found = {}
    n = 0
    while bands:
        n += 1
        src = [step(row) for row in src]
        counts = worst(src)
        if None not in found and enough(counts, [comb(2*n, n+j) for j in range(d+1)]):
            found[None] = n
            radius = smallest_band(d, n, counts)
        for h in list(bands):
            bands[h] = step(bands[h])
            if enough(counts, bands[h][h:h+d+1]):
                assert None in found
                found[h] = n
                del bands[h]
    first = found[None]
    assert all((found[h] == first) == (h >= radius) for h in radii)
    return (d, first, radius, 2*radius, 2*first-2, *(found[h] for h in radii))


def brute():
    # The duplicate zero steps count distinct paired letters.
    for n in range(1, 6):
        paths = [list(accumulate(x, initial=0))
                 for x in product((-1, 0, 0, 1), repeat=n)]
        for width in range(7):
            for i in range(width+1):
                actual = [0]*(width+1)
                for p in paths:
                    if i+min(p) >= 0 and i+max(p) <= width:
                        actual[i+p[-1]] += 1
                expected = unit(width, i)
                for _ in range(n):
                    expected = step(expected)
                assert actual == expected
        for j in range(n+2):
            assert sum(p[-1] == j for p in paths) == comb(2*n, n+j)


if __name__ == "__main__":
    brute()
    print("5% miss. W=2H* and P=2N*-2 are charge widths.")
    print(" D   N*  H*   W    P   N(max(D,1))  N(2D+1)  N(3D+1)")
    for d in range(13):
        print("{:2} {:4} {:3} {:3} {:4} {:13} {:8} {:8}".format(*table_row(d)))
    print("Direct enumeration checked all starts for widths 0..6 and N=1..5.")
