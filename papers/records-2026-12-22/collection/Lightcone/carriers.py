"""Carriers.md. Exact inequalities and a separate numerical pushforward test."""

from fractions import Fraction as Q
from math import atanh, cos, exp, factorial, isqrt, sin, sqrt, tan


def upper_root(t):
    scale = 10**22
    n = isqrt(t.numerator*scale**2 // t.denominator)
    assert Q(n, scale)**2 <= t < Q(n+1, scale)**2
    return Q(n+1, scale)


def upper_exp(t):
    assert 0 < t < 1
    return sum(t**i / factorial(i) for i in range(12)) + 2*t**12/factorial(12)


def certificate():
    A, C, s = Q("0.00080594"), Q("0.00034124"), Q("1e-7")
    eps, Y = Q("3e-5"), 10600
    y1, y2, ys = Q("1.58"), Q("1.64"), Q("1.61")
    H2 = lambda y, sign: A + C*(1+sign*eps)*y**3
    qmax, iq, qend = Q("0.194"), Q("0.384"), Q("0.0035")
    term = upper_root(C*(1+eps)*Y)
    assert (term + upper_root(A))/10 < qmax
    assert (2*term + upper_root(A))/10 < iq
    # H^2/y^2 = A/y^2 + C*y*(1+error) has a convex upper envelope.
    for y in [Q(1), y2]:
        assert H2(y, 1) < (10*y*qend)**2
    scale = upper_exp(iq/(1-qmax))
    lo, hi = Q("0.615"), Q("1.62")
    assert (scale*lo)**2*(1+qend) < 1
    assert scale**2 < hi**2*(1-qend)

    # Full bin and the central thin shell. x is angular radial distance.
    hmin, x1, width, ratio = 89, Q("0.0038"), Q("0.000394"), Q("1.11")
    assert H2(y1, -1) > (hmin*y2)**2*s
    assert x1**2*H2(y2, 1) < (y1-1)**2*s
    assert width**2*H2(y2, 1) < (y2-y1)**2*s
    assert (ratio-1)**2*(y1-1)**2*H2(y1, -1) > (y2-y1)**2*H2(y2, 1)
    assert (y2-1)**2*s < Q("0.01")**2*H2(1, -1)
    assert 2/(x1*hmin) + 1 < 7
    kmin, kmax = Q("33.8"), Q("34.4")
    assert kmin**2*H2(ys, 1) < ys**2 < kmax**2*H2(ys, -1)
    L = 100/s
    small, big = Q("0.447"), Q("0.578")
    assert small**2 < (3*L-4)/(15*L) < Q(1, 3) < big**2
    assert 8*big < Q("4.63")
    obs = 9*big*hi/Y
    assert obs < Q("0.0008")
    thin_min = (small*kmin - 8*big/10)*lo*ys/Y - obs/10
    thin_max = (big*kmax + 8*big/10)*hi*ys/Y + obs/10
    assert Q("0.0012") < thin_min < thin_max < Q("0.0052")
    doppler = (y2+1)*big*hi/Y
    interior = (y2 + big*(y2+2))*hi/Y
    edges = (1+ratio**2)*doppler/(hmin*width)
    assert doppler < Q("0.000234")
    assert interior+edges < Q("0.016")

    print("Rational enclosures for present wavenumber b >= 10.")
    print("Per initial RMS log-volume amplitude. Display decimals rounded.")
    for label, value in [
        ("Doppler log-redshift upper", doppler),
        ("thin-shell RMS / b lower", thin_min),
        ("thin-shell RMS / b upper", thin_max),
        ("finite-bin interior upper", interior),
        ("finite-bin edge upper", edges),
        ("finite-bin total upper", interior+edges),
    ]:
        print(f"{label:<33} {float(value):.10g}")
    print("All rational comparisons passed.")


def pushforward_test():
    """Numerical check on an artificial background with constant conformal H.

    The central ray uses a real part of a rotated (X0+i X1)^n. Its gradients
    are longitudinal there. Push the flux to fixed log redshift without
    expanding the Doppler factors, then differentiate in wave amplitude.
    """
    n, h, d, phase = 37, 12.0, 0.65, 0.42
    ell = n*(n+2)
    freq = sqrt(ell-h*h)

    def fields(x):
        c, s = cos(freq*x), sin(freq*x)
        r = exp(h*x)*(c-d*s)
        rp = -h*r + freq*exp(h*x)*(s+d*c)
        y, dy = cos(n*x+phase), -n*sin(n*x+phase)
        return r*y, rp*dy/ell, r*dy, -rp*n*n*y/ell

    wo = fields(0)[1]
    max_error = 0.0
    for x in (0.0048, 0.017, 0.032, 0.045):
        m, ws, dm, grad_w = fields(x)
        a = 2/(tan(x)*h)
        exact = m - (grad_w+dm)/h - (1+a)*ws + (2+a)*wo

        def count(lam):
            bo = atanh(lam*wo)

            def bs(t):
                return atanh(lam*fields(t)[1])

            t = x
            for _ in range(10):
                t = x - (bs(t)-bo)/h
            assert abs(h*(t-x)+bs(t)-bo) < 1e-13
            e = 1e-7
            jac = h + (bs(t+e)-bs(t-e))/(2*e)
            return ((sin(t)/sin(x))**2*(1+lam*fields(t)[0])
                    * exp(bs(t)+2*bo)*h/jac)

        step = 1e-5
        measured = (count(step)-count(-step))/(2*step)
        max_error = max(max_error, abs(measured-exact))
    assert max_error < 1e-6
    print("Four numerical pushforwards passed with absolute error below 1e-6.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so the assertions are enabled.")
    certificate()
    pushforward_test()
