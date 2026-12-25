"""R180 Local.md. Standard library checks for the nested local model."""
from fractions import Fraction as Q
from math import cos, exp, fsum, pi, sin, sqrt


def rational_checks():
    # All torus lengths, masses, hbar, M and b are one. kappa1=1/16.
    smax = Q(13, 25)
    assert Q(17, 16) < 4*smax**2
    pi_upper = Q(22, 7)
    sq2_upper = Q(99, 70)
    assert sq2_upper**2 > 2
    assert Q(4, 5)+Q(1, 12) < 1
    f2 = Q(1, 2)
    f1 = f2/(4*9)
    f0 = f1/(17**2*9)
    mu_gap = f0/(4*9*pi_upper)
    inv_mass_gap = mu_gap/(pi_upper*(1+2*smax+3*smax**2))
    assert mu_gap > Q(4, 10**8)
    assert inv_mass_gap > Q(4, 10**9)
    print("Exact inequalities with pi < 22/7")
    print("  Bulk coupling raises mu by > 4e-8")
    print("  Inverse clock mass falls by > 4e-9")
    lam = Q(49, 50)
    assert Q(99, 100)**2 > lam
    assert lam+1 > 3*smax**2
    pair = lam/(pi_upper*sq2_upper*(lam+1+1+Q(3, 4)))
    assert pair > Q(59, 1000)
    proj = Q(93, 100)
    assert proj**2 < Q(7, 8)
    t = Q(1, 2)
    sinc = 1-(3*t/2)**2/6
    remainder = t*t/32
    low_error = t*Q(1, 20)**2/2
    distance = t*Q(59, 1000)*proj*sinc - remainder - low_error
    assert distance > 0 and distance**2/4 > Q(1, 15000)
    print("  Two-quanta column > 0.059, projection norm factor > 0.93")
    print(f"  Distance bound {distance}, two-copy probability > 1/15000")


def dressing(cutoff, use_bulk):
    """Return F0(t)-t^2 by eliminating the truncated trace springs."""
    squared = [(2*pi)**2*j for j in range(3*cutoff**2+1)]
    axis = [(i*i, 2 if i else 1) for i in range(cutoff+1)]
    sheet = {i+j for i, _ in axis for j, _ in axis}
    wire = {i for i, _ in axis}

    def corrections(t2):
        above = {}
        for spring, tangential in ((int(use_bulk), sheet), (1, wire), (1/16, [0])):
            if not spring:
                above = {}
                continue
            below = {}
            for j in tangential:
                r = fsum(mult/(t2+1+squared[j+i]+above.get(j+i, 0))
                         for i, mult in axis)
                below[j] = spring/(1+spring*r)
            above = below
        return 1+above[0]
    return corrections


def simpson(fn, lo, hi, count):
    assert count > 0 and count % 2 == 0
    h = (hi-lo)/count
    inner = fsum((2 if i % 2 == 0 else 4)*fn(lo+i*h) for i in range(1, count))
    return h*(fn(lo)+fn(hi)+inner)/3


def spectrum(cutoff, bulk, count):
    dress = dressing(cutoff, bulk)

    def integrand(theta):
        if theta == pi/2:
            return 1 + 1/16
        c2 = cos(theta)**2
        s2 = sin(theta)**2
        d = dress(s2/c2)
        return d/(s2 + d*c2)
    return (2/pi)*simpson(integrand, 0, pi/2, count)


def curvature(mu):
    # E[(1+s Z^2)^-1] for a standard Gaussian Z and s=mu/2.
    s = mu/2
    return sqrt(2/pi)*simpson(lambda t: exp(-t*t/2)/(1+s*t*t), 0, 12, 1024)


def spectral_checks():
    print("Fourier truncations, illustrative quadrature, no fit to data")
    print(" N   mu without bulk   mu with bulk     inverse mass drop")
    previous = (float("inf"), float("inf"))
    for n in (0, 1, 2, 4, 8, 16, 24):
        vals = tuple(spectrum(n, bulk, 192) for bulk in (False, True))
        if n == 0:
            # Direct elimination of the 4x4 constant-mode stiffness at t=0.
            assert abs(dressing(0, True)(0) - (1+Q(1,16)/(1+Q(1,16)*Q(5,8)))) < 1e-12
        assert all(1 <= x < y for x, y in zip(vals, previous))
        assert vals[0] < vals[1] < sqrt(17/16)
        diff = curvature(vals[0]) - curvature(vals[1])
        assert diff > 4e-9
        print(f"{n:2d}   {vals[0]:.10f}      {vals[1]:.10f}     {diff:.10f}")
        previous = vals
    for bulk, val in enumerate(previous):
        check = spectrum(24, bool(bulk), 384)
        assert abs(check-val) < 1e-6
    print("N=24 angle-grid doubling difference < 1e-6")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Use ordinary Python with assertions enabled")
    rational_checks()
    spectral_checks()
    print("PASS. The continuum result is a written proof.")
