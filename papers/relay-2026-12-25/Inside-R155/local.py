"""Exact threshold checks for Local.md, with decimal output for orientation."""
from fractions import Fraction as Q
from math import sqrt


def sign(x):
    return (x > 0) - (x < 0)


def sign_gap(a, b, c):
    """Sign of sqrt(a) - sqrt(b) - c for a,b,c strictly positive."""
    assert min(a, b, c) > 0
    t = a-b-c*c
    return -1 if t <= 0 else sign(t*t-4*b*c*c)


def main():
    if not __debug__:
        raise RuntimeError("Assertions required")
    u = Q(1, 2)
    a, b, d = Q(16, 25), Q(1, 4), Q(181, 400)
    assert a > 0 and a*d > b*b
    k, w = Q(1), Q(4, 5)
    x, y = a+k*k, d+u*u*k*k
    assert (x-w*w)*(y-w*w) == b*b and x+y > 2*w*w
    assert u*k < w < k
    print("Mixed field mass determinant", a*d-b*b)
    print("Squared frequencies at k=1:", w*w, x+y-w*w)
    print("Slow detector margin w-u*k:", w-u*k)
    print("Fast cone violation k-w:", k-w)

    # Ground g=sqrt(1+P^2), excited e=g+1. A single quantum
    # cannot excite this probe, but ten can pass the threshold.
    for n in range(1, 6):
        assert n*(k-w) <= 1
    n = 10
    for p, wanted in ((Q(0), -1), (Q(199, 20), -1), (Q(249, 25), 1), (Q(10), 1)):
        x, y, z = 1+p*p, 1+(p-n*k)**2, 1+n*w
        assert sign_gap(x, y, z) == wanted
        print("P=%s  sign=%+d  surplus approx %+.9f" %
              (p, wanted, sqrt(x)-sqrt(y)-float(z)))

    # Finite support witness at P0=12/5 with g(P0)=13/5.
    p0, g0, v = Q(12, 5), Q(13, 5), Q(12, 13)
    assert g0*g0 == 1+p0*p0 and v == p0/g0
    bound = (2-g0+v*p0)/(v*k-w)
    assert bound == Q(105, 8) and 14 > bound
    assert sign_gap(1+(14*k)**2, Q(1), 1+14*w) > 0
    print("One supporting velocity gives sufficient n >", bound)

    # Charge shift leaves neutral sums unchanged.
    mu, m, p = Q(1, 2), Q(1), Q(12, 5)
    shifted = g0-mu, g0+mu
    assert 0 < mu < m and shifted[0] < p and sum(shifted) == 2*g0
    print("Shifted energies at p=12/5:", *shifted, "neutral sum", sum(shifted))
    print("PASS. Rational signs and identities, synthetic inputs only.")


if __name__ == "__main__":
    main()
