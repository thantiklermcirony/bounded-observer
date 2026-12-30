"""R421. Synthetic single-pointer design. Python 3.11 standard library."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import comb


def pointer(d, rate, drive):
    """Probabilities Z=-1 and Y=-1 for the hidden exponential stop."""
    den = 2 * (d**2 + rate**2 + drive**2)
    return drive**2 / den, Q(1, 2) + drive * rate / den


def tails(n, k, p):
    """P(X < k), P(X >= k) with integer numerators."""
    a, b = p.numerator, p.denominator - p.numerator
    total = sum(comb(n, i) * a**i * b**(n-i) for i in range(k))
    lower = Q(total, p.denominator**n)
    return lower, 1 - lower


def two_drives(law):
    low, high, split = Q(".24"), Q(8), Q("1.2")
    eps = Q(".005")
    upper_l, lower_l = low * Q("1.01"), low * Q(".99")
    upper_h, lower_h = high * Q("1.01"), high * Q(".99")
    f0 = pointer(0, split, upper_l)[0] + eps
    p0 = pointer(0, split, lower_h)[1] + eps
    f1 = Q(".24") * pointer(Q(".01"), Q(".21"), lower_l)[0] - eps
    excess = ((upper_h - Q("4.9"))**2 + Q("2.01")**2) / (lower_h * Q("4.9"))
    p1 = Q(".5") + Q(".74") / (2 * (2 + excess)) - eps
    print("Two drives, null upper and target lower probabilities")
    print("  Z=-1  %.9f  %.9f" % (f0, f1))
    print("  Y=-1  %.9f  %.9f" % (p0, p1))
    assert f0 <= Q(".025") and p0 <= Q(".580")
    assert f1 >= Q(".062") and p1 >= Q(".651")

    def prob(d, j):
        return pointer(d, Q("5") if d else Q(".2"), (low, high)[j])[j]

    f, p = (sum(w * prob(d, j) for d, w in law.items()) for j in range(2))
    assert f >= f1 and p >= p1
    print("  nominal target %.9f %.9f" % (f, p))
    print("  nominal lower bounds on slow and fast masses %.6f %.6f" %
          ((f - Q(".025")) / Q(".480"), (p - Q(".580")) / Q(".175")))
    fa, miss = [], []
    for n, k, upper, lower in [(800, 32, ".025", ".062"), (1200, 738, ".580", ".651")]:
        fa.append(tails(n, k, Q(upper))[1])
        miss.append(tails(n, k, Q(lower))[0])
        print("  n=%d k=%d null tail %.9f target miss %.9f" %
              (n, k, fa[-1], miss[-1]))
    assert max(fa) < Q(".00743") and sum(miss) < Q(".00675")
    print("  worst false alarm %.9f combined miss %.9f" % (max(fa), sum(miss)))

    # Fault: share one uniform variate for all binary outcomes.
    common = min(pointer(0, Q(1), low)[0], pointer(0, Q(1), high)[1])
    assert common > Q(".027")
    print("  shared-uniform fault false alarm %.9f" % common)


def matched_axis(law):
    z, y = Q(231, 569), Q(520, 569)
    assert z*z + y*y == 1
    ref = (1 + z) / 2
    assert ref == Q(400, 569)
    print("One tilted axis, split", z / y, "reference", ref)

    def plus(d, r, u):
        f, p = pointer(d-u, r, Q(1))
        result = ref - z*f + y*(p - Q(".5"))
        assert result - ref == f * y * (r - z/y)
        return result

    for d in law:
        for u in [-1, 2]:
            assert plus(d, z/y, u) == ref
    left, right = (sum(w * plus(d, Q(".2") if d <= 0 else Q(5), u)
                       for d, w in law.items()) for u in [-1, 2])
    print("  left %.9f reference %.9f right %.9f" % (left, ref, right))
    gaps = (ref-left, right-ref)
    assert min(gaps) > Q(".020")
    print("  ideal gaps %.9f %.9f" % gaps)
    count, cutoff = 175000, 1575
    margin = Q(cutoff, count) - Q(".001")
    assert Q(".90") * min(gaps) - Q(".001") - Q(cutoff, count) > margin
    # Hoeffding range 2. Bound exp(-x) by the reciprocal Taylor sum.
    x = count * margin**2 / 2
    term = partial = Q(1)
    for i in range(1, 31):
        term *= x / i
        partial += term
    assert x == Q("5.6") and 1 / partial < Q(".00370")
    print("  n=%d blocks cutoff=%d exponent=%.1f" % (count, cutoff, x))
    print("  false alarm < 0.00370 combined miss < 0.00740")


if __name__ == "__main__":
    counts = Counter(i + j - 2*k for i, j, k in product(range(2), repeat=3))
    weights = {d: Q(n, 8) for d, n in sorted(counts.items())}
    assert list(weights.values()) == [Q(k, 8) for k in (1, 2, 2, 2, 1)]
    two_drives(weights)
    matched_axis(weights)
