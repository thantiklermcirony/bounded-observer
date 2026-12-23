"""R53. Cell composition, phase visibility and refinement checks.
Run python -B check.py with the standard library and assertions enabled.
All quoted interval certificates use rational arithmetic.
"""
from fractions import Fraction as F
from math import cos, exp, isqrt, log, sqrt
from cmath import exp as cexp
from itertools import product

if not __debug__:
    raise RuntimeError("Enable assertions")


def enclose_sqrt(q, places=12):
    """Rational brackets of width 10^-places, including exact endpoints."""
    scale = 10**places
    m = isqrt(q.numerator * scale**2 // q.denominator)
    lo, hi = F(m, scale), F(m+1, scale)
    assert lo**2 <= q <= hi**2
    return lo, hi


def phase_bounds(n):
    # Two equal cells of size A0=160, densities 0 and 1, Y=log(2).
    # Integrate in s=x^3, increasing endpoints 1/8 to 1.
    step = F(7, 8*n)
    lower = upper = F(0)
    for j in range(n+1):
        s = F(1, 8) + j*step
        h0 = 1+s
        h1 = enclose_sqrt(h0*h0+s)
        pooled = enclose_sqrt(h0*h0+s/2)

        def denominator(k):
            return (h0+h1[k])**2 * (pooled[k]+(h0+h1[k])/2)

        # The reciprocal of the denominator decreases throughout the interval.
        # Round each summand outwards to avoid building large common denominators.
        scale = 10**12
        if j > 0:
            lower += F(scale // denominator(1), scale)
        if j < n:
            upper += F(1 + scale // denominator(0), scale)
    lo, hi = F(160, 3)*step*lower, F(160, 3)*step*upper
    assert lo < hi
    return lo, hi


def interference():
    lo, hi = phase_bounds(4096)
    assert F(1572, 1000) < lo < hi < F(1576, 1000)
    # 3.14 < pi < 22/7 and |cos(beta)| <= |beta-pi/2|.
    assert F(11, 7) < lo and hi-F(157, 100) < F(6, 1000)
    print("Two-cell phase, rigorous outer bounds 1.572 < beta < 1.576")
    print(f"Bracket endpoints, rounded for display: {float(lo):.10f}, {float(hi):.10f}")

    # Independent quadrature in y directly on all four source eigenstates.
    # Keep the two full phase factors separately until taking their ratio.
    def evolved(m):
        dy = log(2) / m
        psi = []
        for a, b in product((0, 1), repeat=2):
            pooled = local = 0.
            for j in range(m):
                s = exp(-3*(j+.5)*dy)
                c = (1+s)**2
                pooled += 640*sqrt(c+s*(a+b)/2)*dy/s
                local += 320*(sqrt(c+s*a)+sqrt(c+s*b))*dy/s
            psi.append(cexp(-1j*pooled)*cexp(1j*local)/2)
        overlap = 2*sum(psi[j]*psi[j+2].conjugate() for j in (0, 1))
        assert abs(overlap.imag) < 1e-10
        return overlap.real

    a, b = evolved(2048), evolved(8192)
    assert abs(a-b) < 1e-7
    assert cos(float(hi)) < b < cos(float(lo))
    print(f"Signed X, pooled {b:.9f}, independent 1")
    print(f"Probability of + in local frame, pooled {(1+b)/2:.9f}, independent 1")


def partitions():
    # Probe unequal groups formed from equal cells, testing all 243 assignments
    # at three scales. Summaries are (weight, mean density, mean h, variance h).
    def merge(a, b):
        w = a[0]+b[0]
        t = a[0]/w
        mu = t*a[2]+(1-t)*b[2]
        v = t*a[3]+(1-t)*b[3]+t*(1-t)*(a[2]-b[2])**2
        return (w, t*a[1]+(1-t)*b[1], mu, v)

    worst = 0.
    count = 0
    for s in (1., .4, .125):
        for ds in product((0., .3, 1.), repeat=5):
            hs = [sqrt((1+s)**2+s*d) for d in ds]
            nodes = [(1, d, h, 0.) for d, h in zip(ds, hs)]
            a, b, c, d, e = nodes
            left = merge(merge(a, b), merge(c, merge(d, e)))
            right = merge(merge(merge(e, a), merge(b, d)), c)
            avg = sum(ds)/5
            v = sum((z-avg)**2 for z in ds)/5
            root = sqrt((1+s)**2+s*avg)
            actual = sum(hs)/5
            gap = 10*(root-actual)/s
            expected = 10*left[3]/(s*(root+actual))
            assert 5*s*v/(4*max(hs)**3)-1e-12 <= gap <= 5*s*v/(4*min(hs)**3)+1e-12
            assert (abs(gap) < 1e-12) == (len(set(ds)) == 1)
            worst = max(worst, abs(gap-expected), abs(left[2]-actual),
                        abs(left[3]-(root**2-actual**2)),
                        max(abs(i-j) for i, j in zip(left, right)))
            count += 1
    assert worst < 1e-12
    print(f"Variance and regrouping checks: {count}, largest discrepancy {worst:.3e}")


def missing_information():
    # Three equal frozen-density cells, rational collision at launch.
    u = (F(2), F(43, 20), F(43, 20))
    v = (F(41, 20), F(41, 20), F(11, 5))

    def labels(h):
        return (sum(t*t-4 for t in h)/3, sum(h)/3,
                sum((t-sum(h)/3)**2 for t in h)/3)

    assert labels(u) == labels(v) == (F(83, 200), F(21, 10), F(1, 200))
    reciprocal = (sum(1/t for t in u)-sum(1/t for t in v))/3
    assert reciprocal == F(1, 38786)
    print("Same launch labels (mean D, mean h, variance h): 83/200, 21/10, 1/200")
    print("Difference in second y-derivative of mean h:", 9*reciprocal)

    def future(h, k):
        s = F(1, 8)
        return sum(enclose_sqrt((1+s)**2+s*(t*t-4))[k] for t in h)/3

    assert future(u, 0) > future(v, 1)
    print("Distinct mean rates at b=2, rounded:",
          f"{float(future(u,0)):.10f}, {float(future(v,0)):.10f}")


if __name__ == "__main__":
    partitions()
    interference()
    missing_information()
    print("All checks passed.")
