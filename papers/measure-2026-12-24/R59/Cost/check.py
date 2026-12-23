"""Rational enclosures for the Gaussian example in README.md.

The midpoint rule has a separate analytic error bound, including the
sinusoidal cap. The special functions use integer fixed-point bounds or
alternating series. No simulation or third-party packages are required.
"""
from fractions import Fraction as Q

if not __debug__:
    raise RuntimeError("Keep assertions enabled")

D = 10**20


def ceildiv(a, b):
    return -(-a // b)


def atan(x):
    lo = sum((-1)**j*x**(2*j+1)/(2*j+1) for j in range(12))
    return lo, lo+x**25/25


a, b = atan(Q(1, 5))
c, d = atan(Q(1, 239))
pi_lo, pi_hi = 16*a-4*d, 16*b-4*c
phi_lo, phi_hi = Q("0.39894228040143267"), Q("0.39894228040143269")
assert 2*pi_hi*phi_lo**2 < 1 < 2*pi_lo*phi_hi**2


def exp_neg(a, b):
    # e^(-a/b). First bound e^(-a/(128b)) through degrees 17 and 18.
    assert 0 <= a < 128*b
    l = h = sl = sh = D
    for j in range(1, 19):
        l = l*a//(128*b*j)
        h = ceildiv(h*a, 128*b*j)
        if j % 2:
            sl -= h
            sh -= l
            low = sl
        else:
            sl += l
            sh += h
    assert 0 < low <= sh
    for _ in range(7):
        low = low*low//D
        sh = ceildiv(sh*sh, D)
    return low, sh


def cap_sin(a, b):
    # sin(min(a/b,pi/2)), via degrees 19 and 21 in the uncapped region.
    assert a >= 0 and b > 0
    if 2*a >= b*pi_hi:
        return D, D
    assert 2*a <= b*pi_lo
    l = sl = a*D//b
    h = sh = ceildiv(a*D, b)
    for j in range(1, 11):
        m = b*b*(2*j)*(2*j+1)
        l, h = l*a*a//m, ceildiv(h*a*a, m)
        if j % 2:
            sl -= h
            sh -= l
            low = sl
        else:
            sl += l
            sh += h
    return max(0, low), min(D, sh)


def enclose(half_distance, sigma, slopes, n=1000):
    # Dimensionless variable z = x/sigma. Integrate 0..10.
    a = half_distance/sigma
    assert 0 < a <= Q(5, 2)
    assert n % a.denominator == 0
    offset = int(2*n*a)
    assert Q(exp_neg(225, 8)[1], D)/Q(15, 2) < Q("1e-13")
    grid = []
    for i in range(10*n):
        l, h = exp_neg((2*i+1-offset)**2, 8*n*n)
        p, q = exp_neg((2*i+1+offset)**2, 8*n*n)
        grid.append((max(0, l-q), h-p))
    answers = []
    for L in slopes:
        k = 2*L*sigma if L is not None else Q(0)
        low = high = 0
        for i, (l, h) in enumerate(grid):
            y, z = ((D, D) if L is None else
                    cap_sin((2*i+1)*k.numerator, 2*n*k.denominator))
            low += y*l
            high += z*h
        err = 10*(2+2*k+k*k)/(24*n*n)
        clo = max(0, phi_lo*low/(D**2*n)-err)
        chi = min(1, phi_hi*high/(D**2*n)+err+Q("1e-13"))
        if L == 0:
            clo = chi = Q(0)
        lo, hi = (1+clo)/2, (1+chi)/2
        assert 0 <= hi-lo < Q("0.00001")
        assert not answers or answers[-1][1] < lo
        answers.append((lo, hi))
        print("L =", "unlimited" if L is None else L, "success in",
              "[%.6f, %.6f]" % ((lo*10**6//1)/1e6, (-(-hi*10**6//1))/1e6))
    return answers


if __name__ == "__main__":
    for sigma in (Q("0.10"), Q("0.20")):
        print("Effective standard deviation", float(sigma), "and mean separation 0.5")
        answers = enclose(Q(1, 4), sigma, [0, 1, 2, 4, 8, None])
        if sigma == Q(".1"):
            assert answers[-1][0] > Q(".99378")
        else:
            assert answers[-1][1] < Q(".895")
    # Nonuniform response profile f minimizing the weighted cost.
    a = [Q(1), Q(2), Q(3), Q(4)]
    W = sum(1/x for x in a)/len(a)
    f = [1/(x*W) for x in a]
    assert sum(f) == len(a)
    assert sum(x*y*y for x, y in zip(a, f))/len(a) == 1/W
    print("Exact weighted profile check passed.")
