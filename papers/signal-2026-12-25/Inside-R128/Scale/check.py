"""Five illustrative positive phase intervals. Standard-library Python 3.
Rational comparisons certify the decisions. No simulated measurement noise.
"""
from fractions import Fraction as Q
from itertools import combinations
from functools import lru_cache

if not __debug__:
    raise RuntimeError("Enable assertions")


@lru_cache(None)
def power(r, x):
    """Enclose r**x for positive rationals with an integer certificate."""
    assert isinstance(r, Q) and isinstance(x, Q) and min(r, x) > 0
    p, q = x.numerator, x.denominator
    scale = 10**10
    floor = int(scale * float(r)**float(x))  # seed only
    lhs = scale**q * r.numerator**p
    den = r.denominator**p
    while floor**q * den > lhs:
        floor -= 1
    while (floor + 1)**q * den <= lhs:
        floor += 1
    assert floor**q * den <= lhs < (floor + 1)**q * den
    return Q(floor, scale), Q(floor + 1, scale)


def triple(data, x, D, i, j, k):
    """Signs at the two opposite corners. t_i = i, milliradian input."""
    w = Q(k-j, k-i)
    low = lambda t: (data[t] - 1) / D
    high = lambda t: (data[t] + 1) * D

    def sign(left, mid, right):
        a, b = power(mid/left, x)
        c, d = power(mid/right, x)
        if w*a + (1-w)*c > 1:
            return 1
        if w*b + (1-w)*d < 1:
            return -1
        raise ArithmeticError("Undecided at this precision")

    up = sign(low(i), high(j), low(k))
    down = sign(high(i), low(j), high(k))
    assert down <= up
    if up < 0:
        return "below"
    if down > 0:
        return "above"
    return "fits"


def audit(data, x, expected, D=Q(1)):
    outcomes = {}
    for indices in combinations(range(len(data)), 3):
        result = triple(data, x, D, *indices)
        if result != "fits":
            outcomes.setdefault(result, []).append(indices)
    assert set(outcomes) == set(expected), (x, D, outcomes)
    print("x", x, "D", D, outcomes or "fits every triple")


# These enclosures actually contain the reference phases at u = 1, ..., 5.
sample = (1200, 424, 231, 150, 107)
for t, y in enumerate(sample):
    assert (y - 1)**2 * (t+1)**3 <= 1200**2 <= (y + 1)**2 * (t+1)**3
    assert y+1 < 1500  # 1.5 rad < pi/2
print("Reference in milliradians, radius 1", sample)
for x, sign in [(Q(654,1000), ["below"]), (Q(655,1000), []),
                (Q(2,3), []), (Q(676,1000), []), (Q(677,1000), ["above"])]:
    audit(sample, x, sign)
assert 2-1/Q(654,1000) > Q(470,1000)
assert 2-1/Q(677,1000) < Q(523,1000)

print("Logarithm and allowed independent gain drift")
audit(sample, Q(1,2), ["below"])
audit(sample, Q(1,2), ["below"], Q(10558,10000))
audit(sample, Q(1,2), [], Q(10559,10000))

# At a single x, two triples require opposite corrections. Since the
# normalized residuals increase in x, no x (even x <= 0) can satisfy all.
spoof = sample[:4] + (114,)
print("Altered fifth phase", spoof)
audit(spoof, Q(4,5), ["above","below"])
print("PASS")
