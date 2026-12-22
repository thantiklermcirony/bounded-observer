"""Exact inequalities and separate numerical cross-checks for Clock.md."""

from fractions import Fraction as Q
from math import cos, isqrt, log, pi, sin, sqrt, tan


def sqrt_bounds(x):
    """Rational outward bounds, including exact roots."""
    scale = 10**18
    u = isqrt((x.numerator * scale**2) // x.denominator)
    lo, hi = Q(u, scale), Q(u + 1, scale)
    assert 0 <= lo and lo**2 <= x < hi**2
    return lo, hi


def show(label, x):
    print(f"{label:<46} {float(x):.10g}")


A, C, s = Q("0.00080594"), Q("0.00034124"), Q("1e-7")
H2, V0 = A + C, 3 * C
Hlo, Hhi = sqrt_bounds(H2)
ilo, ihi = sqrt_bounds(s)  # lower and upper bounds on 1/a


def growing_slice():
    k, d, eta = 102, Q("0.01"), Q("0.001")
    assert k % 4 == 2 and 0 < d < 1 and eta > 0
    p, P = 1 - d, 1 + d
    # r = psi^2 sin(chi). x = eta r^2.
    xmax = eta * P**4
    dxmax = eta * (4 * P**3 * d * k + 2 * P**4)
    E = 12 * s * d * k**2 / p**5
    dE = E * (k + 5 * d * k / p)
    Vmin = V0 - E
    Vmax = V0 + H2 * (10*xmax + 7*xmax**2) + E
    assert Vmin > 0
    dV = H2 * (10 + 14*xmax) * dxmax + dE
    grad_b = ihi * dV / (p**2 * Vmin)
    rate_b = 6*Hlo - 3*sqrt_bounds(A + Vmax/3)[1]
    grad_j = 6*ihi*d*k / p**3
    rate_j = 3*Hlo
    assert grad_b < rate_b and grad_j < rate_j

    x_eq = eta * p**4
    Vpole = V0 + 12 * s * d * k**2 / P**5
    Veq = V0 + H2 * (10*x_eq + 7*x_eq**2) - 4*s*d*k**2 / p**5
    assert Vmax >= Vpole > Veq >= Vmin
    rate_e_ratio = 10 * Hlo * x_eq
    rate_b_ratio = rate_e_ratio + 3 * (
        sqrt_bounds(A + Vpole/3)[0] - sqrt_bounds(A + Veq/3)[1]
    )
    assert 0 < rate_e_ratio < rate_b_ratio
    print("GROWING CONTRAST   k=102, d=0.01, eta=0.001")
    show("min v^2 lower bound", Vmin)
    show("max v^2 upper bound", Vmax)
    show("max |D log b| upper bound", grad_b)
    show("min -n log b lower bound", rate_b)
    show("max |D log j| upper bound", grad_j)
    show("min -n log j lower bound", rate_j)
    show("pole/equator phase energy ratio", Vpole / Veq)
    show("log energy ratio derivative lower bound", rate_e_ratio)
    show("log b ratio derivative lower bound", rate_b_ratio)


def conformal_slice():
    k, d = 10**6, Q("0.5")
    p = 1 - 3*d/(2*k**2)
    assert p > 0
    delta = 4*s*d*(3 + Q(6, k))/p**5
    grad_b = 12*s*ilo*d*k / V0
    grad_j = 12*ihi*d/(k*p**3)
    assert delta/V0 < Q("0.001")
    assert grad_b > 3*Hhi and grad_j < 3*Hlo
    print("\nCONFORMAL RIPPLE   k=1000000, d=0.5")
    show("max |v^2/V0 - 1| upper bound", delta/V0)
    show("equatorial |D log b| lower bound", grad_b)
    show("equatorial -n log b upper bound", 3*Hhi)
    show("max |D log j| upper bound", grad_j)
    show("min -n log j lower bound", 3*Hlo)


def rod_slice():
    k, d = 10**8, Q("0.02")
    assert 0 < d < Q(1, 3)
    delta = 3*s*((1+3*d)**2 - 1)
    grad_b = 2*s*ilo*d*k / V0
    grad_j = ilo*d*k
    assert delta / V0 < Q("0.00004")
    assert min(grad_b, grad_j) > 3*Hhi
    print("\nROD RIPPLE         k=100000000, d=0.02")
    show("max |v^2/V0 - 1| upper bound", delta/V0)
    show("equatorial |D log b| lower bound", grad_b)
    show("equatorial |D log j| lower bound", grad_j)
    show("equatorial -n log b and -n log j upper", 3*Hhi)


def cross_check():
    """Floating checks independent of the rational bounds above."""
    inv2, reference, hubble = float(s), float(V0), sqrt(H2)
    a = 1 / sqrt(inv2)
    k, d, eta = 102, 0.01, 0.001

    def data(chi):
        p = 1 + d*cos(k*chi)
        dp, ddp = -d*k*sin(k*chi), -d*k*k*cos(k*chi)
        # In proper radial distance l the spatial metric is dl^2 + R^2 dOmega^2.
        R = a*p**2*sin(chi)
        Rl = cos(chi) + 2*dp*sin(chi)/p
        Rll = (-sin(chi) + 2*((ddp/p - dp**2/p**2)*sin(chi)
                               + dp*cos(chi)/p)) / (a*p**2)
        curvature = -4*Rll/R + 2*(1 - Rl**2)/R**2
        x = eta*(R/a)**2
        B, L = hubble*(1+x), hubble*(1+3*x)
        V = ((curvature + (2*B+L)**2 - 2*B**2 - L**2)/2
             - 3*float(A) - 3*inv2/p**4)
        predicted = (hubble**2*(3 + 10*x + 7*x**2) - 3*float(A)
                     - 4*inv2*(ddp + 2*dp/tan(chi))/p**5)
        assert abs(V - predicted) < 1e-12
        return B, L, V, p, Rl/R

    step = 1e-6
    for i in range(1, 12001):
        chi = i*pi/12001
        B, L, _, p, ratio = data(chi)
        bm, _, vm, pm, _ = data(chi - step)
        bp, _, vp, pp, _ = data(chi + step)
        scale = 1/(2*step*a*p**2)
        assert abs((bp-bm)*scale - ratio*(L-B)) < 1e-10
        assert abs(log(vp/vm)*scale) < 0.00512
        assert 6*abs(log(pp/pm)*scale) < 0.002

    # Use the small displacement from the equator as coordinate to avoid
    # subtracting close angles at very large k. Values returned are V, j*a^3.
    def ripple(x, metric, k, d):
        u = -sin(x)
        if metric:
            p = 1 + d/k**2*(sin(k*u) - 0.5*sin(2*k*u))
            pu = d/k*(cos(k*u) - cos(2*k*u))
            puu = d*(-sin(k*u) + 2*sin(2*k*u))
            return reference - 4*inv2*((1-u**2)*puu - 3*u*pu)/p**5, p**-6
        df = 1 + d/k*u*(1-cos(k*u)) - d*cos(x)**2*sin(k*u)
        y = cos(x + d/k*cos(x)*(1-cos(k*u))) / cos(x)
        return reference + inv2*(3 - df**2 - 2*y**2), df*y**2

    for metric, freq, amp in [(True, 10**6, 0.5), (False, 10**8, 0.02)]:
        step = 1e-3/freq
        vp, jp = ripple(step, metric, freq, amp)
        vm, jm = ripple(-step, metric, freq, amp)
        grad_b = abs(log(vp/vm)/(2*a*step))
        grad_j = abs(log(jp/jm)/(2*a*step))
        assert grad_b > 3*hubble
        if not metric:
            assert grad_j > 3*hubble
    print("Numerical cross-check passed for 12000 radial points and both ripples.")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Use Python without -O, so the assertions run.")
    print("Rational checks. Display values rounded to 10 significant figures.")
    growing_slice()
    conformal_slice()
    rod_slice()
    print("\nAll strict inequalities passed.")
    cross_check()
