"""Finite mask and composition checks, using Python 3.11 rational arithmetic."""

from fractions import Fraction as F
from itertools import product


def masks(n):
    return product((0, 1), repeat=n)


def diag(q, x):
    return sum(q[i][j]*x[i]*x[j] for i in range(len(q)) for j in range(len(q)))


def expectation(q, x):
    return diag(q, x) + sum(q[i][i]*p*(1-p) for i, p in enumerate(x))


def tensor(a, b):
    return [[u*v for u in row for v in col] for row in a for col in b]


def extend(h, a, c, d, skew):
    # Old route first, new sign second. Rectangle data leave skew free.
    m = tensor(h, [[a, d], [d, c]])
    for i, row in enumerate(skew):
        for j, value in enumerate(row):
            assert value == -skew[j][i]
            m[2*i][2*j+1] += value
            m[2*j+1][2*i] += value
    for x in masks(len(h)):
        for y in masks(2):
            ref = a*y[0]+c*y[1]+2*d*y[0]*y[1]
            assert diag(m, [u*v for u in x for v in y]) == diag(h, x)*ref
    return m


def average_swaps(q, depth):
    n = 2**depth
    r = range(len(q))
    return [[sum(q[i ^ s][j ^ s] for s in range(n))/n for j in r] for i in r]


def check_skew():
    h = [[F(1, 4), 0], [0, F(1, 4)]]
    a, d = F(1, 4), F(-1, 8)
    q = extend(h, a, a, d, [[0, F(1, 64)], [F(-1, 64), 0]])
    base = tensor(h, [[a, d], [d, a]])
    x = (1, 0, 0, 1)
    assert diag(q, x) == F(5, 32) and diag(base, x) == F(1, 8)
    assert average_swaps(q, 1) == base
    assert all(0 <= diag(q, x) <= 1 for x in masks(4))

    # A second extension, with unequal single openings and another free skew.
    skew = [[F(i-j, 2**14) for j in range(4)] for i in range(4)]
    r = extend(q, F(3, 16), F(5, 16), d, skew)
    assert average_swaps(r, 2) == tensor(base, [[a, d], [d, a]])
    assert all(0 <= diag(r, x) <= 1 for x in masks(8))
    # Averaging the two parity orientations equals the full swap average
    # in expectation over independent openings.
    for u, v in product([F(-1), F(-1, 3), F(0), F(1, 2), F(1)], repeat=2):
        x = (u, v)
        direct = F()
        for orientation in (1, -1):
            p = [(abs(y)+orientation*y*(-1)**j.bit_count())/2
                 for y in x for j in range(4)]
            direct += expectation(r, p)/2
        assert direct == predicted(h, x, a, F(1, 2), 2)
    print("Skew terms: 16 + 256 masks, all rectangles, 25 parity averages")
    print("One mask changes from 1/8 to 5/32 with unchanged rectangles")


def predicted(h, x, a, eta, k):
    variance = sum(h[i][i]*abs(p)*(1-abs(p)) for i, p in enumerate(x))
    bracket = (diag(h, x) + ((1-eta)/(1+eta))**k*diag(h, list(map(abs, x)))
               + 2*variance/(1+eta)**k)
    return bracket*(2*a*(1+eta))**k/4


def choose_mask(rows, weights, kernel):
    """Round independent inclusion probabilities weights/4 by conditional means."""
    n = len(rows)
    q = [[kernel(i, u, j, v) for j, v in rows] for i, u in rows]
    w = weights.copy()

    def scaled_mean():
        return sum(q[i][j]*(4*w[i] if i == j else w[i]*w[j])
                   for i in range(n) for j in range(n))

    start = total = scaled_mean()
    for i in range(n):
        if w[i] in (0, 4):
            continue
        slope = 4*q[i][i] + 2*sum(q[i][j]*w[j] for j in range(n) if j != i)
        new = 4 if slope < 0 else 0
        assert (new-w[i])*slope <= 0
        total += (new-w[i])*slope
        w[i] = new
    assert scaled_mean() == total <= start
    opened = [rows[i] for i in range(n) if w[i]]
    assert sum(kernel(i, u, j, v) for i, u in opened for j, v in opened)*16 == total
    return F(start, 16), F(total, 16), len(opened)


def check_obstruction():
    # Scaled rejection block J in R551. The total of K and J is one.
    jmat = [[1, 2, 2], [2, 4, 3], [2, 3, 4]]
    kmat = [[4, 2, 2], [2, 1, 1], [2, 1, 1]]
    assert all(v >= 0 for row in jmat+kmat for v in row)
    assert sum(map(sum, jmat+kmat)) == 39
    h = [[F(v, 39) for v in row] for row in jmat]
    counts = [-4, 1, 1]
    x = [F(z, 4) for z in counts]
    assert diag(h, counts) == F(-2, 39)
    counter = [[F(1, 6), F(2, 6)], [F(2, 6), F(1, 6)]]
    assert diag(counter, [1, -1]) == F(-1, 3)
    assert all(0 <= diag(counter, e) <= 1 for e in masks(2))

    # Exact dark port: take the required number of same-parity strings.
    dark = [[F(1, 4), F(-1, 4)], [F(-1, 4), F(1, 4)]]
    q = h
    for _ in range(3):
        q = tensor(q, dark)
    mask = []
    for z in counts:
        allowed = [t for t in range(8) if z*(-1)**t.bit_count() > 0]
        keep = set(allowed[:abs(z)])
        assert len(keep) == abs(z)
        mask.extend(int(t in keep) for t in range(8))
    assert diag(q, mask) == diag(h, counts)/4**3 == F(-1, 1248)
    print("R551 proposed rejection block: three exact dark ports give -1/1248")

    # Imperfect destructive contrast, a=1/4, eta=1/2.
    # Kernel numerator denominator 39*8**k for the full composite.
    a, eta = F(1, 4), F(1, 2)
    for k in range(1, 9):
        value = predicted(h, x, a, eta, k)
        assert 312*value*4/(2*a*(1+eta))**k == -1+F(31, 3**k)+24*F(2, 3)**k
        assert (value < 0) == (k == 8)
    k = 8
    rows = [(i, t) for i, c in enumerate(counts) for t in range(2**k)
            if c*(-1)**t.bit_count() > 0]

    def destructive(i, u, j, v):
        distance = (u ^ v).bit_count()
        return jmat[i][j]*(-1)**distance*2**(k-distance)

    p, best, opened = choose_mask(rows, [abs(counts[i]) for i, _ in rows], destructive)
    scale = 39*8**k
    assert best <= p < 0 and p/scale == predicted(h, x, a, eta, k)
    print(f"Contrast 1/2 at depth 8: mean {p/scale}, {opened} openings give {best/scale}")

    # Constructive restricted self copies followed by one dark port.
    # Reference from labels 0,1 has a=5/78 and b=4/78.
    k = 5
    rows = list(product(range(3), range(2**k)))

    def constructive(i, u, j, v):
        distance = (u ^ v).bit_count()
        sign = 1 if counts[i]*counts[j] > 0 else -1
        return jmat[i][j]*sign*4**distance*5**(k-distance)

    p, best, opened = choose_mask(rows, [abs(counts[i]) for i, _ in rows], constructive)
    scale = 4*39*78**k
    variance = sum(h[i][i]*abs(v)*(1-abs(v)) for i, v in enumerate(x))
    expected = (diag(h, x)+F(5, 9)**k*variance)*F(18, 78)**k/4
    assert best <= p < 0 and p/scale == expected
    print(f"Five restricted copies + one dark port: mean {p/scale}, {opened} openings give {best/scale}")


def check_polarization():
    n = 4
    h = [[F((i+j)**2-4, 25) for j in range(n)] for i in range(n)]
    vectors = list(masks(n))
    bound = max(abs(diag(h, v)) for v in vectors)
    for v, w in product(vectors, repeat=2):
        cross = sum(h[i][j]*v[i]*w[j] for i in range(n) for j in range(n))
        union = [a | b for a, b in zip(v, w)]
        both = [a & b for a, b in zip(v, w)]
        left = [a*(1-b) for a, b in zip(v, w)]
        right = [b*(1-a) for a, b in zip(v, w)]
        assert 2*cross == diag(h, union)+diag(h, both)-diag(h, left)-diag(h, right)
        assert abs(cross) <= 2*bound
    print("Cross-term polarization and error bound: 256 mask pairs")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable assertions.")
    check_skew()
    check_obstruction()
    check_polarization()
