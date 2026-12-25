"""R180 Cost.md. Standard-library exact arithmetic, no simulated field data."""
from fractions import Fraction as F
from random import Random


def objective(x, y, C):
    return y*x - x*x/2 - C*x*x/(2*(1+x*x))


def kinetic_identities():
    rng = Random(180)
    count = 0
    for _ in range(1200):
        x = F(rng.randint(1, 40), rng.randint(1, 30))
        # Choose both globally maximizing roots and stationary counterexamples.
        limit = (x+1/x)**2
        ratio = F(rng.randint(0, 20), 10)
        C = limit*ratio
        y = x+C*x/(1+x*x)**2
        z = F(rng.randint(-40, 40), rng.randint(1, 30))
        J = objective(x, y, C)
        diff = (z-x)**2/2*(-1+C/(1+x*x)**2*(x*x-(x*z-1)**2/(1+z*z)))
        assert objective(z, y, C)-J == diff
        assert objective(z, y, y*y) == F(1, 2)-(z*z-y*z+1)**2/(2*(1+z*z))
        if ratio > 1:
            if x != 1:
                assert objective(1/x, y, C) > J
            continue
        count += 1
        assert diff <= 0
        assert y*y/(2*(1+C)) <= J <= min(y*y/2, (1+max(0, y*y-C))/2)
        assert J >= (y*y-C)/2
        if y >= 2:
            if C < y*y:
                assert 2*x >= y
            if C > y*y:
                assert x*y <= 2
            assert y*x <= 1+4/(y*y)+2*x*x
        if C > 4 and y*y < C:
            assert x*x*C <= 4
    print("Stationary and reciprocal identities: 1200 settings,", count, "global maximizers")
    # At fixed momentum, moving to smaller S raises any trial value
    # by at least c times the difference if the trial speed exceeds a.
    for b in (F(1, 9), F(1), F(11, 7)):
        for a in (F(1, 5), F(1), F(9, 4)):
            c = b*a*a/(2*(1+b*a*a))
            for v in (a, 2*a, 4*a):
                assert b*v*v/(2*(1+b*v*v)) >= c
    print("One-coordinate and radial penalty comparison: 27 settings")


def radial_checks():
    for n in range(8, 129):
        assert (n-1)*(n-3) >= (n-3)**2
        assert F(4*(n-1)*(n-3), n)-n+3 >= n
        for j in range(1, 25):
            # Scaled r^2 = n*j/16, radial potential plus 3.
            r2 = F(n*j, 16)
            W = r2 + F((n-1)*(n-3), 4)/r2 - n + 3
            assert W >= 0
            if j == 1:
                assert W >= n
    print("Radial potential and inner-radius bounds: dimensions 8 through 128")


def scaling_checks():
    # One shell per example: n=L^3, k_i=L, M=b=a=q=1, d=2.
    # This is a sequence of finite shell illustrations, not a nested spectrum.
    print("Single-shell cost illustrations in model units, M=b=1")
    print("L    compact [1,2] lower    speed >=1 lower    speed >=1 upper")
    for L in (64, 128, 256, 512):
        n = L**3
        K = n*L
        J = n*L**3
        V2 = n*L**2
        w = L*L
        assert J == w**3 and 8*w <= K and 64*V2 <= K*K
        assert F(1, 64)**2 == F(1, 16)**3
        # Eq. (7), with c=1/4, gives D >= L/16.
        assert F(n, 2) >= F(L, 16)
        fast_lower = F(L, 2)*(F(L, 16)-3)
        # pi < 22/7.
        assert F(22, 7)**2/2 + 2 < 7
        fast_upper = 7*w+F(1, 2)
        # Eq. (5), R^2=(2+1/2)^2.
        compact = F((K-2*L)**2, 50)-F(K, 2)
        assert fast_lower > 0 and compact > fast_upper
        assert F(K, 4) >= 4 and F(L*L, 4) > 1
        # Weight inverse to the fast upper bound keeps the fast contribution
        # to mean energy at most one, with a nonvanishing mean speed.
        weight = 1/fast_upper
        assert weight*F(L*L, 4) > F(1, 29)
        assert weight*F(L**4, 16) > F(L*L, 113)
        print(L, str(compact), str(fast_lower), str(fast_upper))


def ceiling_checks():
    # Check the critical crossing contradiction of section 6 with a
    # single very large finite shell. These are scalar inequalities,
    # no state vector of dimension n is assembled. K=2^65536, k_i=K^(1/4).
    exponent = 65536
    xi = F(1, 100)
    # log 2 = 2*atanh(1/3). Bound the positive tail geometrically.
    log2_lo, log2_hi = F(2, 3), F(7, 10)
    assert log2_lo+F(2, 3)*F(1, 27)/(1-F(1, 9)) < log2_hi
    # d/sqrt(V2) between 418 and 430. V2=K^(5/4).
    assert 418**2 < 4*exponent*log2_lo < 4*exponent*log2_hi < 430**2
    # t k_max = 4 xi d k_max/V2 <= 4 xi 430 K^(-3/8).
    h = F(1, 2**(3*exponent//8))
    assert 4*xi*430*h < F(1, 20)
    assert 2/(1+F(1, 20)) > F(19, 10)
    # The tilt center is between 1.9 and 2 times xi*d below m.
    assert F(1, 2)/(F(2, 5)*xi*418)**2 < F(1, 2)
    # Undoing tilt gives a vacuum probability > 2^-316.
    assert 48*xi*xi*exponent < 315
    lower = F(1, 2**316)
    # If F(p0) <= 1/2, then E_rest <= (1+sqrt(K+1)+xi*d+1)/K
    # from (2), using m=K/2. This is < 10*K^(-3/8).
    assert 1+2+xi*430+1 < 10
    # Vacuum gap >=1. Ground-state probability of event I <=2/(xi*d)
    # <= K^(-5/8) since d >= 418*K^(5/8). Use (x+y)^2 <= 2x^2+2y^2.
    assert 2/(xi*418) < 1
    assert 2*(10*h+F(1, 2**(5*exponent//8))) < lower
    print("Critical ceiling: exact finite tilt and vacuum-gap contradiction bounds")


if __name__ == "__main__":
    kinetic_identities()
    radial_checks()
    scaling_checks()
    ceiling_checks()
    print("Finite checks only. Continuum statements use the arguments in Cost.md.")
