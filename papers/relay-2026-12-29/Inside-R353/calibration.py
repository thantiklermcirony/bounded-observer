"""R353 finite calibration arithmetic. Python 3.9+, standard library."""
from fractions import Fraction as F
from math import factorial

ALPHA = F(1, 2000)
EPS = F(1, 2500)
Q = F(4, 5)
S = 10**40


def power_bracket(x, n):
    """Outward rounded interval for x**n, scaled by S."""
    def up(a, b):
        return -(-a//b)

    def mul(pair, other):
        a, b = pair
        c, d = other
        return a*c//S, up(b*d, S)

    value = (S, S)
    a, b = (x*S).as_integer_ratio()
    base = (a//b, up(a, b))
    while n:
        if n % 2:
            value = mul(value, base)
        base = mul(base, base)
        n //= 2
    return value


def zero_count(t):
    """The smallest n with (1-t)**n <= ALPHA, using integer comparisons."""
    lo, hi = 0, 1

    def enough(n):
        a, b = power_bracket(1-t, n)
        if b <= ALPHA*S:
            return True
        assert a > ALPHA*S
        return False

    while not enough(hi):
        hi *= 2
    while hi-lo > 1:
        n = (lo+hi)//2
        if enough(n):
            hi = n
        else:
            lo = n
    assert enough(hi) and not enough(hi-1)
    return hi


def indirect(t, denominator):
    # Accept empirical return <= 1/2 + t/denominator.
    gap = t/denominator
    m = 4/gap**2
    assert m.denominator == 1 and 2*m*gap**2 == 8
    cutoff = m*(F(1, 2)+gap)
    assert cutoff.denominator == 1
    return int(m), int(cutoff)


def run():
    qmax = Q + 2*F(2, 5)*F(1, 50) + (1-Q)*EPS
    assert Q*(1-Q) == F(2, 5)**2 and EPS == F(1, 50)**2
    assert qmax == F(81608, 100000)
    fail = qmax**23
    assert fail+ALPHA < F(1, 100)
    assert sum(F(8**k, factorial(k)) for k in range(20)) > 1/ALPHA
    print("Per-hit upper 0.81608; 23 hits and total upper bounds (rounded)")
    print("23 hits %.12f; calibration + 23 hits %.12f" % (float(fail), float(fail+ALPHA)))
    print("Calibration target 1/2000. Direct counts are per arm.")
    print("Indirect tuples = (unread zero count, measured trials, max returns).")
    for d in [2, 8, 64]:
        t = 2*EPS/d
        n = zero_count(t)
        joint = (n+1)//2
        assert power_bracket(1-t, 2*joint)[1] <= ALPHA*S
        assert power_bracket(1-t, 2*joint-2)[0] > ALPHA*S
        u = zero_count(t/2)
        print(f"d={d}, tau={t}, direct both={n}, direct average={joint}")
        print("  indirect both   ", (u, *indirect(t, 8)))
        print("  indirect average", (u, *indirect(t, 4)))
    print("All integer comparisons passed.")


if __name__ == "__main__":
    run()
