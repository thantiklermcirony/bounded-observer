"""Bounded clocks. Run with standard Python 3.10+."""
from fractions import Fraction as Q
from math import factorial, pi, sin


def d(x):
    return sin(x/2)**2


def decreasing_root(f, lo, hi):
    assert f(lo) >= -1e-12 and f(hi) <= 1e-12
    for _ in range(65):
        mid = (lo+hi)/2
        if f(mid) > 0:
            lo = mid
        else:
            hi = mid
    return (lo+hi)/2


def optimum(x):
    """Return lower time a, probability p of a, and inverse guarantee B."""
    if x <= pi:
        return 1., 1., 1.
    a = decreasing_root(lambda u: d(x*u)-u*u, pi/x, 1.)
    tangent = lambda u: d(x*u) + (1-u*u)*x*sin(x*u)/(4*u) - d(x)
    if tangent(a) >= 0:
        return a, 1., 1/(a*a)
    a = decreasing_root(tangent, pi/x, a)
    p = (1-d(x))/(1-d(x)+d(x*a)-a*a)
    return a, p, 1/(p*a*a+1-p)


def cos_lower(x):
    # Taylor polynomial through degree 121 with absolute remainder.
    s = Q(1)
    term = Q(1)
    for j in range(1, 61):
        term *= -x*x/((2*j-1)*(2*j))
        s += term
    return s-x**122/factorial(122)


def certificate():
    xs = [Q(i, 10) for i in [78, 135, 192, 249, 306, 365]]
    weights = [53, 41, 29, 17, 8, 2]
    curvature = 126 + sum(w*x*x/2 for w, x in zip(weights, xs))
    assert curvature < 21168 and sum(weights)+63 == 213
    for j in range(101):
        u = Q(j, 100)
        upper = 63*u*u + sum(w*(1-cos_lower(x*u))/2
                              for w, x in zip(weights, xs))
        assert upper < Q(201, 2)
    assert Q(201, 2) + curvature/(8*100**2) < 101
    print("Rational certificate passed on 101 nodes, curvature =", curvature)
    print("All clocks on [0,T], no cutoff: B >= 213/101 > 2.10")


if __name__ == "__main__":
    certificate()
    for j in range(1, 201):
        x = pi + j*pi/200
        a, p, B = optimum(x)
        m = x*sin(x*a)/(4*a)
        assert abs(p*d(x*a)+(1-p)*d(x)-1/B) < 1e-12
        for i in range(1001):
            t = i*x/1000
            assert p*d(t*a)+(1-p)*d(t) >= d(min(t, pi))/B-1e-12
            u = i/1000
            assert d(x*u) <= d(x*a)+m*(u*u-a*a)+1e-12
    print("Floating-point checks: 200 cutoffs, 1001 frequencies and times each.")
    print("cutoff      time/T          probability     B")
    for x in (pi, 4, 5, 5.5, 6, 2*pi):
        print(f"{x:9.6f}", *(f"{v:.12f}" for v in optimum(x)))
