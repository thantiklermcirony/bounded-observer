"""Cost.md. Standard library only. Rigorous inequalities use Fraction."""

from fractions import Fraction as Q
from math import erfc, exp, isqrt, pi, sqrt


def upper_sqrt(x):
    scale = 10**24
    root = isqrt(x.numerator * scale**2 // x.denominator)
    assert root**2 * x.denominator <= x.numerator * scale**2
    ans = Q(root+1, scale)
    assert ans**2 > x
    return ans


A, C, s = Q("0.00080594"), Q("0.00034124"), Q("1e-7")
Y, eps = 10600, Q("3e-5")
error, gain = Q("9e-5"), Q("0.6")
sqrt2, wick = upper_sqrt(Q(2)), upper_sqrt(Q(8, 3))
Qmax = Q(8, 5)  # max ell/(ell-3), attained at n=2


def wave_and_density():
    # Transfer through the full interval, with an arbitrary signed input.
    fast = Q("4.4e-7")
    assert Q(30**4*Y, 6*10**22)/C * (1 + Q("4.6")*fast) < Q("5e-10")
    c = Q("4.6")*fast + 250*2*fast/3 + Q("5e-10")
    assert (c + 7*fast)/(1-c) < error
    # Early z-integral via the envelope u <= 0.54 b exp(N/2).
    assert 1/(C*Y*(1-eps)) < Q("0.54")**2
    # F(log 10)=9-4(1-10^-1.5)/3+(1-10^-4)/4.
    assert 9 - Q(4, 3)*(1 - Q(1, 30)) + Q(1, 4) < 8
    assert 8*(Q("0.54")/Q("2.5"))**2 < Q("0.374")
    assert 1/(Q("6.25")*C*(1-eps)) < 469


def limits(y, L):
    Jmax = Q(1, 4) + 3*L*s*Qmax
    gamma = 2*s/(3*C*y*(1 if y == 1 else 1-eps))
    cost = gamma*(gain + error)*wick*Jmax
    grad = gamma*(gain + error)*wick*L*Qmax*9*(A/Y**2 + C*Y*(1+eps))
    mu = 2*gamma*gain*Jmax
    monopole = 2*gamma*gain*sqrt2*(upper_sqrt(L*s)/2 + L*s*Qmax)
    remainder = gamma*error*wick*Jmax
    print(f"\ny={y}   L={float(L):g}   max weighted J <= {float(Jmax):.12g}")
    print(f"RMS density / initial log-volume variance   {float(cost):.10g}")
    if y == 1060:
        assert cost < Q("4.52e-8") and grad < Q("3.52e-6")
        assert mu < Q("5.53e-8") and monopole + remainder < Q("3.71e-11")
        print(f"RMS density / initial clock gradient ratio^2 {float(grad):.10g}")
        print(f"mean local cold signal / variance           {float(mu):.10g}")
        print(f"RMS homogeneous fluctuation / variance      {float(monopole):.10g}")
        print(f"RMS transfer error / variance               {float(remainder):.10g}")
    else:
        assert cost < Q("4.80e-5")
    return cost, grad


def skew_floor(x):
    # x is the required RMS density per unit initial log-volume variance.
    h = Q("3.71e-11")/x
    assert h < 1
    return (2*x*(1-h)**4/Q("5.53e-8")
            - 2*sqrt2*h*(1 + (1+h) + (1+h)**2))


def finite_moments():
    # For the two positive roots of q^2-6q+3=0, demand E q = 1.
    moments = [1, 1]
    for _ in range(2):
        moments.append(6*moments[-1] - 3*moments[-2])
    assert moments == [1, 1, 3, 15]
    print("Bounded symmetric surrogate verified through moment six.")


def display_diagnostics():
    print("\nRounded illustrations from the outward paper limits")
    print("y=1060, linear marker-clock slope against the light cone")
    print("target RMS    min RMS log volume   min slope RMS   Gaussian tail")
    for target in [1e-9, 1e-8, 1e-7, 1e-6, 1e-5]:
        vol, ratio = sqrt(target/4.52e-8), sqrt(target/3.52e-6)
        t = sqrt(1.5)/ratio
        tail = erfc(t) + 2*t*exp(-t*t)/sqrt(pi)
        label = "<1e-12" if tail < 1e-12 else f"{tail:.6f}"
        print(f"{target:10g} {vol:20.6f} {ratio:15.6f} {label:>15}")
    print("Tail evaluated at the minimum slope. It tests linear extrapolation.")
    print("\ny=1060, lower skewness at a specified efficiency")
    for x, floor in [("5e-9", "0.11"), ("1e-8", "0.32"),
                     ("2e-8", "0.70"), ("4e-8", "1.43")]:
        val = skew_floor(Q(x))
        assert val > Q(floor)
        print(f"{x:>8} {float(val):14.8f}")
    # Reference fit in ../Structure/growth.txt. This is a comparison target.
    fit, sigma = Q("0.842544"), Q("0.043494")
    print("\ny=1, conditional SDSS pressureless density benchmark")
    for x, lo in [(fit, 132), (fit - 2*sigma, 125), (Q("0.01"), 14)]:
        value = x/Q("4.80e-5")
        assert value > lo**2
        print(f"target {float(x):.6f}   min RMS log volume {sqrt(value):.6f}")


def pair_window():
    # The low-angle sinc finite difference is bounded for all frequencies.
    d = Q(2, 13)
    assert 1/Q(24) - Q("2.5")**2/720 == Q(19, 576)
    assert Q(96, 19*9) < Q("0.8")**2
    assert d**2 / 6 < Q("0.004")
    high = upper_sqrt(d**4/(1-d**2)**2 + d**2*Q("0.8")**2/(1-d**2))
    correction = 2*(1/(1-Q("0.001")**2/6) - 1)
    assert high < Q("0.127") and high + correction < Q("0.128")
    print("\nConditional nine-centre pair window at z=0.61")
    print(f"Uniform signal / tracer variance cap     {float(high+correction):.10g}")
    y = Q("1.61")
    gamma = 2*s/(3*C*y*(1-eps))
    Jmax = Q(1, 4) + 3*469*s*Qmax
    assert gamma*(gain+error)*wick*Jmax < Q("4.80e-5")/y
    # Targets in survey.txt, table z_eff=0.61, centre 102.5, width 15.
    for target, floor in [(Q("0.0021108"), 4300), (Q("0.00089138"), 2790)]:
        ratio_squared = target/Q("0.128") * (y/Q("4.80e-5"))**2
        assert ratio_squared > floor**2
        print(f"B={float(target):.8f}   min RMS gain times P {sqrt(ratio_squared):.5f}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so the assertions are enabled.")
    wave_and_density()
    finite_moments()
    print("Rational upper bounds, decimal display rounded")
    limits(1060, Q("0.374"))
    limits(1, Q(469))
    display_diagnostics()
    pair_window()
    print("\nAll inequalities passed.")
