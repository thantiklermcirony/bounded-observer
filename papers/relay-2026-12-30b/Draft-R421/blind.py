"""R421 synthetic pointer checks. Python 3.11 standard library only."""

from collections import Counter
from decimal import Decimal, getcontext
from fractions import Fraction
from itertools import combinations, product


def kernel(rows, one, tol=0):
    """One nonzero right null vector by elimination."""
    a = [list(row) for row in rows]
    n = len(a[0])
    pivots = []
    for j in range(n):
        k = len(pivots)
        if k == len(a):
            break
        i = max(range(k, len(a)), key=lambda i: abs(a[i][j]))
        if abs(a[i][j]) <= tol:
            continue
        a[k], a[i] = a[i], a[k]
        v = a[k][j]
        a[k] = [x / v for x in a[k]]
        for i in range(k + 1, len(a)):
            if a[i][j]:
                v = a[i][j]
                a[i] = [x - v * y for x, y in zip(a[i], a[k])]
        pivots.append(j)
    z = [one * 0] * n
    z[next(j for j in range(n) if j not in pivots)] = one
    for i in reversed(range(len(pivots))):
        z[pivots[i]] = -sum(x * y for x, y in zip(a[i], z))
    scale = max(map(abs, z))
    return [x / scale for x in z]


def iid(n, unit):
    counts = Counter(unit * (a + b - 2 * c) for a, b, c in product(range(n), repeat=3))
    return {x: (unit / unit) * count / n**3 for x, count in sorted(counts.items())}


def channel(x, r, u, l):
    """All nine linear Bloch entries of the exponential average."""
    d = x - u
    h = (l, 0, d)
    cross = ((0, -d, 0), (d, 0, -l), (0, l, 0))
    den = r * r + d * d + l * l
    return tuple(((i == j) * r * r + h[i] * h[j] + r * cross[i][j]) / den
                 for i, j in product(range(3), repeat=2))


def check_laws(mass, rates, delta, settings, other, tol):
    # Start on the full product. Move until one entry reaches zero.
    scale = min(mass[x] / len(rates) / -v for (x, r), v in delta.items() if v < 0)
    delta = {p: v * scale for p, v in delta.items()}
    assert min(mass[x] / len(rates) + v for (x, r), v in delta.items()) >= -tol
    for j in (0, 1):
        for a in {p[j] for p in delta}:
            assert abs(sum(v for p, v in delta.items() if p[j] == a)) <= tol

    def diff(u, l):
        vectors = [tuple(v * y for y in channel(x, r, u, l))
                   for (x, r), v in delta.items()]
        return max(abs(sum(col)) for col in zip(*vectors))

    worst = max(diff(u, l) for u, l in settings)
    outside = diff(*other)
    assert worst <= tol and outside > tol
    print("  D atoms", len(mass), "rate atoms", len(rates),
          "joint TV %.8g" % float(sum(map(abs, delta.values())) / 2))
    print("  max channel discrepancy", "0 exactly" if not tol else "<= 1e-65")
    print("  extra setting discrepancy %.8g" % float(outside))


def fixed_settings():
    one = Fraction(1)
    rates = [one, 100 * one]
    mass = iid(5, one)
    settings = [(0, 1), (1, 2), (-2, 3)]
    rows = [[one] * len(mass)]
    for u, l in settings:
        columns = []
        for x in mass:
            c, b = [channel(x, r, u, l) for r in rates]
            columns.append([v - w for v, w in zip(c, b)])
        rows.extend(zip(*columns))
    z = kernel(rows, one)
    delta = {(x, r): sign * v for x, v in zip(mass, z)
             for sign, r in zip((1, -1), rates)}
    print("Three fixed settings, exact rational arithmetic")
    check_laws(mass, rates, delta, settings, (4, 1), 0)


def two_sweeps():
    # Index pairs encode Q_- = 1/2 + i/5 and Q_+ = 1/2 + j/5.
    # Skew weights cancel the rate marginal. One scan reflects the other.
    getcontext().prec = 110
    one = Decimal(1)
    half = one / 2
    n = 13
    unit = one / 10
    mass = iid(7, unit)
    pairs = list(combinations(range(n), 2))
    rows = [[one * (j - i == k) for i, j in pairs] for k in range(1, n)]
    sites = {}
    for i, j in pairs:
        x = (i - j) * unit
        r = (one / 4 + (i + j) * unit - x * x).sqrt()
        sites[i, j] = (x, r)
    for index in range(n):
        block = []
        for (i, j), (x, r) in sites.items():
            sign = (i == index) - (j == index)
            block.append((sign * one, abs(sign) * x, sign * x * x,
                          sign * r, abs(sign) * x * r))
        rows.extend(zip(*block))
    assert len(rows) == 77 and len(pairs) == 78
    z = kernel(rows, one, Decimal("1e-83"))
    assert max(abs(sum(a * b for a, b in zip(row, z))) for row in rows) < Decimal("1e-70")
    delta = {}
    for (x, r), w in zip(sites.values(), z):
        delta[x, r] = w
        delta[-x, r] = -w
    assert len(delta) == 2 * len(pairs)
    rates = sorted({r for _, r in delta})
    settings = list(product((-half, half), (one / 10, one, 2 * one, 17 * one)))
    print("Two detunings, all radius constraints, decimal precision 110")
    print("  homogeneous equations", len(rows), "unknowns", len(pairs))
    check_laws(mass, rates, delta, settings, (one, one / 5), Decimal("1e-65"))


if __name__ == "__main__":
    fixed_settings()
    two_sweeps()
