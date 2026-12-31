"""Offline, one proposal, identical ideal draft and target.
PMFs and distances use exact fractions. Closed form uses 60 decimal digits.
"""
from decimal import Decimal, localcontext
from fractions import Fraction as Q


def compositions(total, size):
    if size == 1:
        yield (total,)
        return
    for k in range(total + 1):
        for rest in compositions(total - k, size - 1):
            yield (k,) + rest


def tv(p, e):
    """Propose from p. On rejection, independently redraw from p."""
    assert sum(p) == 1 and min(p) >= 0
    accepted = [x * min(1, x / e) for x in p]
    rejected = 1 - sum(accepted)
    out = [a + rejected * x for a, x in zip(accepted, p)]
    assert sum(out) == 1
    return sum(abs(y - x) for y, x in zip(out, p)) / 2


def sharp(n, epsilon):
    assert n >= 2 and 0 < n * epsilon <= 1
    with localcontext() as ctx:
        ctx.prec = 60
        e = Decimal(epsilon.numerator) / epsilon.denominator
        t = (n - 1) * e
        u = t / (1 + t + (1 - t + t * t).sqrt())
        return u, (1 - u) * u * (1 - u / t)


def audit():
    checked = 0
    for n, denominator in ((2, 80), (3, 40), (4, 24), (5, 16)):
        for e in (Q(1, n), Q(1, 2 * n), Q(1, 4 * n)):
            u, limit = sharp(n, e)
            best = Q()
            for counts in compositions(denominator, n):
                p = [Q(x, denominator) for x in counts]
                distance = tv(p, e)
                assert distance <= Q(limit) + Q(1, 10**50)
                best = max(best, distance)
                checked += 1
            rational_u = Q(u).limit_denominator(10**10)
            p = [1 - rational_u] + [rational_u / (n - 1)] * (n - 1)
            assert abs(tv(p, e) - Q(limit)) < Q(1, 10**28)
            print(f"n={n} floor={str(e):>4} grid={float(best):.10f} bound={limit:.10f}")
    print("grid cases", checked)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions to run this test")
    audit()
    for n in (2, 32000, 131072, 256000):
        u, distance = sharp(n, Q(1, 10**8))
        print(f"n={n} rare mass={u:.14g} each={u/(n-1):.14g} max TV={distance:.14g}")
