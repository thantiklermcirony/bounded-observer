"""Directed integer enclosures for Locality.md. No floating point."""
from fractions import Fraction as F
from math import isqrt

S = 10**36


def ceil(a, b):
    return -(-a // b)


def box(v):
    if isinstance(v, Interval):
        return v
    n = F(v) * S
    return Interval(n.numerator // n.denominator, ceil(n.numerator, n.denominator))


class Interval:
    def __init__(self, lo, hi):
        assert lo <= hi
        self.lo, self.hi = lo, hi

    def __add__(self, other):
        y = box(other)
        return Interval(self.lo + y.lo, self.hi + y.hi)

    __radd__ = __add__

    def __neg__(self):
        return Interval(-self.hi, -self.lo)

    def __sub__(self, other):
        return self + (-box(other))

    def __rsub__(self, other):
        return -self + other

    def __mul__(self, other):
        y = box(other)
        products = [u * v for u in (self.lo, self.hi) for v in (y.lo, y.hi)]
        return Interval(min(products) // S, ceil(max(products), S))

    __rmul__ = __mul__

    def __truediv__(self, other):
        y = box(other)
        assert y.lo > 0
        return self * Interval(S*S // y.hi, ceil(S*S, y.lo))

    def __rtruediv__(self, other):
        return box(other) / self

    def __pow__(self, k):
        assert isinstance(k, int) and k >= 0
        p = box(1)
        for _ in range(k):
            p *= self
        return p


def sqrt(x):
    x = box(x)
    assert x.lo >= 0
    return Interval(isqrt(x.lo*S), isqrt(x.hi*S)+1)


def exp_minus(x):
    x = box(x)
    assert x.lo >= 0 and x.hi <= 2*S
    term = acc = box(1)
    for k in range(1, 49):
        term = term * x / k
        acc += term
    # The omitted positive tail is less than the last included term.
    return 1 / Interval(acc.lo, acc.hi + term.hi)


def atan_inverse(n):
    z = sum(F((-1)**k, (2*k+1)*n**(2*k+1)) for k in range(32))
    return Interval(box(z).lo, box(z+F(1, 65*n**65)).hi)


pi = 16*atan_inverse(5) - 4*atan_inverse(239)
half = box(F(1, 2))


def report(lo, hi):
    # Values reported here are probabilities strictly between zero and one.
    assert 0 < lo.lo <= hi.hi < S
    step = S // 10**12
    lower, upper = lo.lo // step, ceil(hi.hi, step)
    assert upper < 10**12
    return f"[0.{lower:012d}, 0.{upper:012d}]"


def show(p):
    assert p.hi - p.lo < 10**12   # less than 1e-24
    return report(p, p)


def smear_success(noise):
    # noise = eta/x^2 for the fixed vacuum complement in section 4
    a = 1-2*noise
    c = F(3, 2)-a
    t = box(1)/(1+noise)
    moment = 2-a if a <= 0 else a-2 + 2*(a+2)*exp_minus(a)
    z = (a+sqrt(a*a+2*c))/2
    return (half+t**2*moment/pi,
            half+t**2*sqrt(z)*(z+c)*exp_minus(z)/sqrt(pi))


pair, single = smear_success(F(0))
assert pair.lo > box('0.884288092108').hi
assert pair.hi < box('0.884288092109').lo
assert single.lo > box('0.816459969477').hi
assert single.hi < box('0.816459969478').lo
print("Equal priors. Sharp upper limits for one local trial")
print("Both species ", show(pair))
print("Signal only  ", show(single))
print("\nSuccess from the two specified initial smears or the signal smear alone")
print("eta/x^2   Both species                       Signal only")
for r in (F(1, 1000), F(1, 100), F(1, 10), F(1, 2), F(1)):
    p, q = smear_success(r)
    assert p.hi < pair.lo and q.hi < single.lo
    print(f"{str(r):8}", show(p), show(q))

print("\nBounds for the ideal k-copy success, attainable in the small-noise limit")
print("Copies    Both species                       Signal only")
w = 2*sqrt(exp_minus(1)/pi)
for k in (2, 3, 5, 8, 10):
    limits = []
    for coeff, one in ((w**2, pair), (w, single)):
        lower = 1-half*coeff**k
        if lower.lo < one.lo:
            lower = one
        upper = half*(1+sqrt(1-coeff**(2*k)))
        limits.append(report(lower, upper))
    print(f"{k:8}", *limits)
