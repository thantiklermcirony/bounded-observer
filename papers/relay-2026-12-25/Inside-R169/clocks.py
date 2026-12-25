"""Exact synthetic clock comparisons for R169. Python standard library only."""
from bisect import bisect_right
from fractions import Fraction as Q
from functools import cmp_to_key
from itertools import product


def lift(x, split, image):
    """Two-slope increasing lift taking split to image."""
    k = x // 1
    u = x - k
    if u <= split:
        return k + u * image / split
    return k + image + (u - split) * (1 - image) / (1 - split)


def b(x):
    return lift(x, Q(1, 2), Q(1, 4))


def inverse(x):
    return lift(x, Q(1, 4), Q(1, 2))


def F(x):
    return x + Q(1, 2)


def G(x):
    return inverse(F(b(x)))


def walk(x, word):
    for g in word:
        x = g(x)
    return x


def compare_orders():
    for i in range(-72, 73):
        x = Q(i, 24)
        assert inverse(b(x)) == b(inverse(x)) == x
        assert F(F(x)) == G(G(x)) == x + 1
        assert G(x + 1) == G(x) + 1 and G(x) > x
    count = 0
    for n in range(1, 10):
        for word in product((F, G), repeat=n):
            # Each regular orbit point advances exactly n/2 under this word.
            for x in [Q(1, 4), Q(3, 4)]:
                assert walk(x, word) == x + Q(n, 2)
            count += 1
    left = F(G(Q(0)))
    right = G(F(Q(0)))
    assert (left, right) == (Q(7, 6), Q(5, 6))
    print(count, "positive words checked on both special phases.")
    print("F after G and G after F at zero:", left, right)
    for n in range(1, 13):
        x = Q(1, 4)
        y = x + Q(1, 4 * 3**n)
        interval = (F, G) * n
        u, v = walk(x, interval), walk(y, interval)
        assert (u, v) == (n + Q(1, 4), n + Q(1, 2))
        assert (v - u) / (y - x) == 3**n
    # G alone is calibrated by b with exact distortion 3.
    assert (G(Q(5, 6)) - G(Q(2, 3))) / Q(1, 6) == 3
    print("At 12 pairs, gap", y - x, "became", v - u, "for stretch", 3**n)


def display(t):
    # Arbitrary increasing local readout, globally unbounded derivative.
    return t**3 + 2*t + 7


def count_echoes(start, span, n):
    # Only the order of these displayed times enters the count.
    reference = [display(start + j*12) for j in range(4*n + 1)]
    end = display(start + n*span)
    assert reference[0] <= end < reference[-1]
    return bisect_right(reference, end) - 1


def compare_carriers():
    # Each route type can have its own additive delay, fixed across lengths.
    outbound, inbound = {"R": 4, "B": 6}, {"R": 8, "B": 6}
    waits = {"RR": 3, "BB": 3, "RB": 5, "BR": 1}

    def span(route, d):
        i, j = route
        return d * (outbound[i] + inbound[j]) + waits[route]

    for d in (1, 2):
        assert span("RR", d) == span("BB", d)
    n = 25
    # BB minus RB uses the same inbound carrier.
    signed = [("BB", 2, 1), ("BB", 1, -1), ("RB", 2, -1), ("RB", 1, 1)]
    actual = sum(s * Q(span(route, d), 12) for route, d, s in signed)
    assert actual == Q(1, 6)
    for j in range(-8, 9):
        counts = [count_echoes(Q(j, 7), span(route, d), n) for route, d, _ in signed]
        estimate = sum(Q(s * m, n) for (_, _, s), m in zip(signed, counts))
        assert abs(estimate - actual) < Q(2, n)
        assert estimate - Q(2, n) > 0
    print("25 laps per word. Counts in order BB2 BB1 RB2 RB1:", *counts)
    print("Directional difference", actual, "inside",
          estimate - Q(2, n), "to", estimate + Q(2, n))


def sign(x):
    return int(x > 0) - int(x < 0)


def quadratic_sign(a, b_):
    """Sign of a + b_ sqrt(2) using exact rational arithmetic."""
    if not a or not b_ or sign(a) == sign(b_):
        return sign(a) or sign(b_)
    return sign(a) * sign(a*a - 2*b_*b_)


def ordered(p, q):
    m, n, r = (x - y for x, y in zip(p, q))
    return quadratic_sign(m - n, n) or sign(r)


def finite_fit():
    # The triple (m,n,r) denotes base m+n*(sqrt(2)-1), fiber fraction r.
    eps = Q(1, 64)

    def compare_model(p, q):
        m, n, r = (x - y for x, y in zip(p, q))
        return quadratic_sign(m - n + eps*r, n)

    records = sorted(product(range(-4, 5), range(-4, 5),
                             [Q(0), Q(1, 3), Q(1, 2), Q(1)]),
                     key=cmp_to_key(ordered))
    assert all(compare_model(p, q) == -1 for p, q in zip(records, records[1:]))
    visits = 0
    for m, n, r in records:
        for i, j in [(1, 0), (0, 1)]:
            q = (m+i, n+j, r)
            if q in records:
                # Fitted time is m+n*alpha+eps*r, so both shifts are exact.
                assert (q[0]-m, q[1]-n, q[2]-r) == (i, j, 0)
                visits += 1
    print(len(records), "fiber events and", visits, "links fit exactly at width", eps)
    for n in range(1, 21):
        assert Q(1, 6) / Q(1, 6*2**n) == 2**n
    print("Fiber -20 to 0 has stretch", 2**20, "in the supplied length chart.")


if __name__ == "__main__":
    compare_orders()
    compare_carriers()
    finite_fit()
    print("PASS. Exact examples. The infinite claims are proved separately in Clocks.md.")
