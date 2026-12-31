"""Exact finite checks for Dagger.md. No third-party imports."""
from fractions import Fraction as F
from itertools import product
from math import isqrt


def dot(u, v):
    return sum(x*y for x, y in zip(u, v, strict=True))


def enclose(q):
    """Rational lower and upper bound for sqrt(q)."""
    scale = 10**30
    a = isqrt(q.numerator * scale**2 // q.denominator)
    lo, hi = F(a, scale), F(a + 1, scale)
    assert lo**2 <= q < hi**2
    return (lo, lo) if lo**2 == q else (lo, hi)


def strict_gap(delta):
    # Interval for (clean floor - classical ceiling)*20736, derived directly
    # from the two probability bounds after expanding their squares.
    prod = delta*(1-delta)
    low1, high1 = enclose(203*prod)
    low2, high2 = enclose(3*prod)
    c = 137**2*(1-delta) + 203*delta
    c -= 20736 * (F(9, 16) + F(7, 64)*(3*(1-delta) + delta))
    assert c == 301*(1-delta) - 13729*delta
    return c - 274*high1 - 4536*high2, c - 274*low1 - 4536*low2


def main():
    labels = list(product((0, 1), repeat=2))
    masks = []
    for encoder in product((0, 1), repeat=4):
        for decoder in product(labels, repeat=2):
            masks.append([int(decoder[encoder[i]][k] == a[k])
                          for i, a in enumerate(labels) for k in range(2)])
    assert len(masks) == 256 and max(map(sum, masks)) == 6
    print("deterministic strategies 256, maximum wins 6/8")

    # Unnormalized matrix. All eight orthogonal arm patterns.
    rows = [[(-1)**((a & b).bit_count()) for b in range(8)] for a in range(8)]
    for i, row in enumerate(rows):
        for j, col in enumerate(rows):
            assert dot(row, col) == 8*(i == j)
    edges = {tuple(k for k, bit in enumerate(a) if not bit)
             for a in masks if sum(a) == 6}
    cycle = [0, 2, 5, 1, 6, 4, 3, 7]
    assert edges == {tuple(sorted((i, cycle[(k+j) % 8])))
                     for k, i in enumerate(cycle) for j in (1, 4)}
    assert len(edges) == 12
    print("six-hit loss graph: eight-cycle and four opposite chords")
    for a in range(1, 8):
        row = rows[a]
        i, j = next((i, j) for i, j in edges if row[i] == row[j])
        launch = [1-row[i]*x for x in row]
        assert launch[i] == launch[j] == 0 and dot(launch, launch) > 0
        assert all(dot(launch, rows[k]) == 0 for k in range(1, 8) if k != a)
    print("all seven omitted Walsh patterns enable a perfect false return")
    # Lower bound for arbitrary missing mode, using rational enclosures.
    root2hi = enclose(F(2))[1]
    lower = F(57, 64) + F(7, 16)*enclose((2-root2hi)/96)[0]
    assert lower > F(924800, 10**6) > F(18769, 20736)
    print("arbitrary omitted dark direction: false return > 0.924800")
    sample = [next(a for a in masks if sum(a) == 6)]
    sample.append([1-k for k in sample[0]])
    # Two orthogonal outputs, normalized indicator rows on wins and losses.
    p = [sum(F(dot(mask, row)**2, 8*sum(mask)) for mask in sample)
         for row in rows]
    assert dot(*sample) == 0 and p[0] == sum(p[1:]) == 1
    assert F(dot(sample[0], sample[0])**2, sum(sample[0])**2) == 1
    print("two outputs: bright 1, dark sum 1, win-only return 1")

    # Choose a rank-one return row with entries 1 on hits and c on misses.
    # Normalize its squared amplitudes after each contraction.
    b = F(3, 4)
    for c in (F(1), F(9, 10), F(1, 2), F(0)):
        row = [i+c*(1-i) for i in sample[0]]
        n = dot(row, row)
        p = [dot(row, h)**2 / (8*n) for h in rows]
        delta = sum(p[1:])
        assert 1-p[0] == delta and 0 <= delta <= F(1, 4)
        z = 6/n
        # 4z = 3(1-delta)+delta + 2 sqrt(3 delta(1-delta))
        residual = 4*z - 3 + 2*delta
        assert residual >= 0 and residual**2 == 12*delta*(1-delta)
        weighted = [x*(i+(1-i)*b) for x, i in zip(row, sample[0], strict=True)]
        actual = dot(weighted, weighted)/n
        assert actual == b**2 + (1-b**2)*z
        print(f"loss gain in return row {c}, dark sum {delta}, scored ceiling {actual}")

    q = F(29, 36)
    a = q + (1-q)*b
    variance = q+(1-q)*b*b-a*a
    assert a == F(137, 144) and variance == F(203, 144**2)
    assert strict_gap(F(0))[0] == 301
    lo, hi = "0.000618235207259115", "0.000618235207259116"
    assert strict_gap(F(lo))[0] > 0 > strict_gap(F(hi))[1]
    print(f"strict-gap crossing certified in ({lo}, {hi})")


if __name__ == "__main__":
    main()

