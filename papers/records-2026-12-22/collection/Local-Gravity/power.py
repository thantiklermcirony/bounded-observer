"""Fixed Ramsey tests. Exact binomial arithmetic with a bracketed fourth root."""
from fractions import Fraction as F
from math import isqrt

half = F(1, 2)
one_point = F(1, 100)


def masses(n, p):
    """Integer binomial weights, followed by their common denominator."""
    x, d = p.numerator, p.denominator
    y = d - x
    assert x > 0 and y > 0
    weights = [y**n]
    for i in range(n):
        value, rem = divmod(weights[-1]*(n-i)*x, (i+1)*y)
        assert rem == 0
        weights.append(value)
    assert sum(weights) == d**n
    return weights, d**n


def tail(n, k, p, q):
    """P(X-Y >= k) for independent binomials with n trials each."""
    a, da = masses(n, p)
    b, db = masses(n, q)
    cumulative = total = 0
    for i in range(k, n+1):
        cumulative += b[i-k]
        total += a[i]*cumulative
    return F(total, da*db)


def decimal(x, upper=False):
    scaled = x*10**8
    integer = -((-scaled)//1) if upper else scaled//1
    whole, rest = divmod(integer, 10**8)
    return f"{whole}.{rest:08}"


def report(label, lo, hi):
    assert 0 <= lo <= hi <= 1
    print(f"  {label:26} [{decimal(lo)}, {decimal(hi, True)}]")


def probabilities(a, visibility=1, loss=0):
    return half+visibility*a/2-loss, half-visibility*a+loss


if __name__ == "__main__":
    scale = 10**16
    root = isqrt(isqrt(scale**4//3125))
    lo, hi = F(root, scale), F(root+1, scale)
    assert 3125*lo**4 < 1 < 3125*hi**4
    pl, qh = probabilities(lo)
    ph, ql = probabilities(hi)
    report("Level 1 positive", pl, ph)
    report("Fair mixture positive", ql, qh)
    for n, k, gap in [(200, 24, F(0)), (256, 32, 2*one_point)]:
        print(f"Per arm {n}, reject at difference >= {k}, null gap <= {gap}")
        assert k-1 > (n-1)*gap
        p = (1+gap)/2
        weights, d = masses(2*n, p)
        size = F(sum(weights[n+k:]), d)
        assert size == tail(n, k, p, 1-p) <= one_point
        assert F(sum(weights[n+k-1:]), d) > one_point
        report("Maximum null probability", size, size)
        for name, visibility, loss in [
            ("Ideal power", 1, 0),
            ("Adverse 0.01 each arm", 1, one_point),
            ("Visibility 0.90", F(9, 10), 0),
            ("Adverse 0.02 each arm", 1, 2*one_point),
        ]:
            low = tail(n, k, *probabilities(lo, visibility, loss))
            high = tail(n, k, *probabilities(hi, visibility, loss))
            if loss <= one_point:
                assert low >= F(9, 10)
            report(name, low, high)
