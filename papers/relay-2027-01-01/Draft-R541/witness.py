"""Two selector witnesses for the unrestricted R540 scores. Python 3.10+."""
from fractions import Fraction as F
from math import comb, isqrt

N, HIT, Q = 13, F(27, 128), F(1, 20)
PAIRS = comb(N, 2)
DATA = {
    8: ([161, 70, 135, 70, 161, 0, 315, 0, 273], 315, F(1, 3), F(13, 15), 12),
    9: ([210, 0, 105, 30, 105, 12, 138, 0, 112, 210], 210, F(4, 13), F(1), 1),
}


def bracket(u, v, scale, digits=20):
    """Bracket scale * (sqrt(u) - sqrt(v))**2 using integer arithmetic."""
    a = scale * (u + v)
    c = 4 * scale**2 * u * v
    d = 10**digits
    j = isqrt((c.numerator * d**2) // c.denominator)
    m = (a * d).numerator // (a * d).denominator - j
    if (a - F(m, d))**2 < c:
        m -= 1
    lo, hi = F(m, d), F(m + 1, d)
    assert 0 < lo < hi < a and (a - hi)**2 < c < (a - lo)**2
    return f"({m}, {m + 1}) / 10^{digits}"


def check(k):
    numerators, den, a, b, t_star = DATA[k]
    g = [F(v, den) for v in numerators]
    p = a / b
    assert len(g) == k + 1 and min(g) == 0 and max(g) == 1
    assert 0 < a < b <= 1 and g[0] > a
    M = comb(N, k)
    masks = [s for s in range(1 << N) if s.bit_count() == k]
    assert len(masks) == M
    print("k =", k, "masks", M, "a", a, "b", b, "p", p)
    print(" t    uniform mean m    m^2 - p E[g^2]")
    sharp_rows = []
    for t in range(N + 1):
        X = (1 << t) - 1
        counts = [0] * (k + 1)
        for s in masks:
            counts[(s & X).bit_count()] += 1
        assert counts == [comb(t, j) * comb(N - t, k - j) for j in range(k + 1)]
        m = sum(n * z for n, z in zip(counts, g)) / M
        v = sum(n * z**2 for n, z in zip(counts, g)) / M
        assert m >= a and m**2 >= p * v
        if m == a and m**2 == p * v:
            sharp_rows.append(t)
        print(f"{t:2d}    {str(m):>14}    {m**2 - p * v}")
    assert sharp_rows == [t_star]
    X = (1 << t_star) - 1
    high = {s for s in masks if g[(s & X).bit_count()] == b}
    low = {s for s in masks if g[(s & X).bit_count()] == 0}
    assert len(high) == M * p and len(low) == M * (1 - p)
    special = N - 1 if k == 8 else 0
    assert high == {s for s in masks if not (s >> special) & 1}
    # Count each crossing edge once, from a high mask to a low mask.
    edges = sum((s ^ r).bit_count() == 2 for s in high for r in low)
    assert edges * M == N * len(high) * len(low)
    assert min(r * (N + 1 - r) for r in range(1, k + 1)) == N
    gap = F(N, 2 * PAIRS)
    assert gap == F(1, 12)
    print("sharp t", t_star, "high", len(high), "low", len(low), "crossing edges", edges)
    reference = sum(comb(k, j) * HIT**j * (1 - HIT)**(k - j) * z
                    for j, z in enumerate(g))
    h = (reference - Q * g[0]) / (1 - Q)
    x = h / b
    assert 0 < x < p and Q * g[0] + (1 - Q) * b * x == reference
    u, v = p * (1 - x), (1 - p) * x
    print("reference", reference, "q", Q, "x", x)
    print("uniform rejection in", bracket(u, v, 1 - Q))
    print("mean pair rejection in", bracket(u, v, (1 - Q) * gap))
    print("diagonal selector rejections", 1 - F(1, M), F(k * (N - k), 2 * PAIRS))


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    for k in DATA:
        check(k)
    print("Verified both score tables, sharp classes, edge counts and strict intervals.")
