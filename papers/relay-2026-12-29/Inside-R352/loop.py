"""One-bond loop test. Standard library by default, optional NumPy/SciPy cross-check."""
from fractions import Fraction as F
from math import ceil, comb, cos, factorial, fsum, gamma, pi, sin, sqrt
import sys

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def exp_bounds(x):
    # Positive x. Bound the uncomputed positive tail by a geometric sum.
    assert 0 <= x < 99
    terms = [F(1)]
    for k in range(1, 201):
        terms.append(terms[-1]*x/k)
    lo = sum(terms)
    return lo, lo+terms[-1]*x/(201-x)


def bessel(n, t):
    # Bracket J_n(2t) by two consecutive partial sums in the decreasing tail.
    term = t**n/factorial(n)
    partial = term
    for k in range(1, 251):
        term *= -t*t/(k*(n+k))
        partial += term
    ratio = t*t/(251*(n+251))
    assert 0 < ratio < 1
    return partial-term*ratio, partial


def fewer_than_67(numerator):
    # Exact binomial CDF at 66. Success probability numerator / 1000.
    total = sum(comb(1000, k)*numerator**k*(1000-numerator)**(1000-k)
                for k in range(67))
    return F(total, 1000**1000)


def finite():
    for x, bound in ((F(13, 10), F(17, 10)), (F(1), F(6, 5))):
        _, up = exp_bounds(x)
        assert (up-1/up)/2 < bound
    # m=64, t<=32. Contour shift 1.3. Later terms shrink by exp(-166.4).
    early = 8/exp_bounds(F(288, 5))[0]/(1-1/exp_bounds(F(90))[0])
    assert early < F(8, 10**25)
    assert 10**24*early < F(98, 100)
    print("At m=64, t<=32, ideal per-trial probability gap < 8e-25.")

    # At t=66.366, shift 1. Terms with |winding| >= 2 start below exp(-96).
    t = F(33183, 500)
    tail = F(1, 10**40)
    assert 2*t*F(6, 5)-256 < -96
    assert 2/exp_bounds(F(96))[0]/(1-1/exp_bounds(F(90))[0]) < tail
    xl, xu = bessel(0, t)
    yl, yu = [2*z for z in bessel(128, t)]
    assert F("0.0692548") < xl <= xu < F("0.0692549")
    assert F("0.2626295") < yl <= yu < F("0.2626296")
    # Compare perturbed and nominal at nominal time, then shift actual time.
    err = t*F(1, 10000)+F(1, 100)*(2+F(1, 10000))
    lower = xl+yl-tail-err
    upper = max(xu, yu-xl)+tail+err  # all cos(phi) in [-1,0]
    assert lower > upper > 0
    q0 = F("0.001")+F("0.94")*lower**2
    q1 = F("0.003")+F("0.94")*upper**2
    assert q0 > F("0.088") and q1 < F("0.049")
    print("At m=64, t=66.366, winding coefficients X=%.9f Y=%.9f." % (xl, yl))
    print("Click bounds including drift, jitter and background: %.8f %.8f." % (q0, q1))
    a, b = fewer_than_67(88), 1-fewer_than_67(49)
    assert max(a, b) < F(7, 1000)
    print("1000 tests, ordinary at >=67 clicks. Error bounds %.8f %.8f." % (a, b))


def modes(m, t, phase):
    return fsum(cos(2*t*sin((2*pi*j+phase)/(2*m))) for j in range(m))/m


def aligned(m):
    return pi*(ceil(m/pi-1/8)+1/8)


def asymptotic():
    a = 1/(3**(2/3)*gamma(2/3))
    print("Aligned wait. Probability gaps and rescaled square-root gaps.")
    print("m   t-m   gap(pi/2)  gap(pi)  m^(1/3)*rootgap(pi/2)  m^(1/2)*rootgap(pi)")
    for m in (16, 64, 256, 1024, 4096, 16384, 65536, 262144):
        t = aligned(m)
        x, y, z = [abs(modes(m, t, p)) for p in (0., pi/2, pi)]
        d, e = (x-y)*m**(1/3), (x-z)*sqrt(m)
        assert x > max(y, z)
        print("%6d %.6f %.8g %.8g %.7f %.7f" % (m, t-m, x*x-y*y, x*x-z*z, d, e))
    print("Limits %.7f %.7f." % (2*a, 2/sqrt(pi)))
    assert abs(d-2*a) < .08 and abs(e-2/sqrt(pi)) < .0001


def independent():
    import numpy as np
    from scipy.special import jv

    count = 0
    for m in (4, 7, 13, 31, 64):
        for phase in (0., .013, .73, pi/2, pi, 2*pi-.73):
            rows = np.eye(m, dtype=complex)-np.roll(np.eye(m), 1, axis=1)
            rows[-1, 0] = -np.exp(1j*phase)
            zero = np.zeros((m, m), complex)
            h = np.block([[zero, rows], [rows.conj().T, zero]])
            lam, basis = np.linalg.eigh(h)
            for t in (.37, .5*m, aligned(m), 2.25*m, 66.366 if m == 64 else 1.1*m):
                # All launch addresses, with no use of the spectral formula.
                actual = (abs(basis[:m])**2) @ np.exp(-1j*lam*t)
                simple = modes(m, t, phase)
                winds = jv(0, 2*t)+2*fsum(jv(2*m*k, 2*t)*cos(k*phase)
                                          for k in range(1, 20))
                assert max(abs(actual-simple)) < 2.e-11
                assert abs(winds-simple) < 2.e-11
                count += m
    print(count, "direct return amplitudes agree with modes and windings within 2e-11.")


if __name__ == "__main__":
    finite()
    asymptotic()
    if "--matrix" in sys.argv:
        independent()
