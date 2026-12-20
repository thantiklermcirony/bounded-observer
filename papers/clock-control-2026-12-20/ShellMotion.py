"""ShellMotion.md. Exact rational margins and one radial conservation check."""
from fractions import Fraction as F
from math import factorial


def margins():
    pi0, pi1 = F("3.14"), F(22, 7)
    xi, ell, width = F("1.04"), F(".92"), F(".04")
    assert F(".96")**2 > ell
    for r in (F(1), F("1.68")):
        volume = 4*pi0*((r+width)**3-(r-width)**3)/3
        assert 1/volume < F("1.1")  # L-infinity and L2 squared
    k, rmin = F("1e-33")/3, F(".768")
    gain = F("1.001")
    assert 1/(1-k/rmin) < gain
    assert gain*k/rmin < F("5e-34")
    db = k*xi/rmin**2
    assert gain*db < F("7e-34")
    assert gain*(db**2+20*db+2*k*xi**2/rmin**3) < F("2e-32")
    assert gain**2*F("1.1")**2/F(".8")**3 < 4
    assert gain**2/(4*pi0*rmin*F(".99")) < 1
    dual_sq = (F("1.1")*gain*xi)**2/(F(".8")**3*F(".99"))
    assert dual_sq < F("2.9")**2
    assert F("1e-32")**2/(4*pi0*rmin*F(".99")) < F(".1")**2
    change = 4*pi1*F("1.74")**2*F("2.2")*xi
    assert change*F("1.1") < 100
    assert 3*gain/F(".99")**4+F("7e-34")/F(".99")**3 < 4
    assert 4*F("1.1")/F(".99")**2 < 5
    assert 10+5*F(".1") < 40 and 40*F(".1") >= 2+2
    print("Both layer profiles, static lapse and moving smear bounds checked")

    # Free source gradient over the extended comparison slab.
    end, om, p, x = F("1.5"), F("6.29"), F("1.4e6"), F("1.8e6")
    assert 2*pi1 < om
    assert x+2*end*p < 10**8
    assert om*x+2*(1+end*om)*p < 10**8
    assert 10**8+(2+end)*F("1e-4")/F(".99") < 2*10**8
    assert (end*2*F("1.7")*F("1.1"))**2/2 < 25

    beta, w = F("1e-50"), F("1e-22")
    h0, h1 = F(".3"), F("1.7")
    m0, m1 = h0/beta, h1/beta
    assert [h1+h1, h1+h0, h0+h1, h0+h0] == [F("3.4"), 2, 2, F(".6")]
    # Variance of q is w^2, fourth moment is 3 w^4.
    # chi'' = (q^2/(4w^4)-1/(2w^2))*chi
    assert F(3, 16)-F(1, 4)+F(1, 4) == F(3, 16)
    p1, p2 = 1/(2*w), F(".434")/w**2
    assert F(".434")**2 > F(3, 16)
    kinetic, lapse = F("2e-6"), F("1.2e-5")
    assert p2/(2*m0*ell) < kinetic
    assert m1*F("7e-34")*w < lapse
    vel = xi**2/(m0*ell)**2
    vel_cap = F("8e-56")
    assert vel*p2 < vel_cap
    mixed = vel*(F("5e-34")*p2+F("14e-34")*p1+F("2e-32"))
    assert m1*(mixed+F("5e-34")*vel_cap)/2 < F("1e-30")
    print("Rest coefficients 3.4, 2, 2, 0.6 times 1e50")
    print(f"Per layer  mean kinetic <= {float(1/(8*m0*ell*w**2)):.9g}"
          f"  absolute mean static shift <= {float(m1*F('1e-32')*w*w):.6g}")
    print("Kinetic norm < 2e-6  lapse variation norm < 1.2e-5"
          "  velocity square multiplier norm on packet < 8e-56")

    # RMS of sqrt(60)*|q|^(3/4) is bounded by sqrt(60)*w^(3/4).
    assert (2*10**8+10+1) < 3*10**8
    assert 60**2*w**3 < F("1e-15")**4
    assert (6*10**8+30)*w+F("1e-15") < F("1e-13")
    assert h1*(2*F("1e-13")+3*10**8*vel_cap) < F("1e-11")
    err = 2*end*(kinetic+lapse+F("1e-30")+F("1e-11"))
    assert err < F("5e-5")
    print("Two-layer joint vector error < 5e-5 up through t=1.5")
    assert F("1.25")*F(389, 9900) < F(".05")
    theta = F("1.12")
    assert F("1.316") < pi0/2
    assert sum((-1)**n*theta**(2*n+1)/factorial(2*n+1)
               for n in range(4)) > F(".90")
    score = (1-F(".98")*F(".05"))*F(".9")-F(".0001")
    assert score > F(".85")
    print("Nominal opposite pair, calibrated score > 0.85")


# Rational polynomials, keys are powers of the instantaneous radius.
def add(*args):
    out = {}
    for poly in args:
        for n, coeff in poly.items():
            out[n] = out.get(n, 0)+coeff
    return {n: c for n, c in out.items() if c}


def mul(a, b):
    return add(*({i+j: x*y} for i, x in a.items() for j, y in b.items()))


def scale(p, c, shift=0):
    return add({n+shift: F(c)*x for n, x in p.items()})


def deriv(p):
    return {n-1: n*c for n, c in p.items() if n}


def value(p, r):
    return sum(c*r**n for n, c in p.items())


def primitive(p):
    ans = {n+1: F(c)/(n+1) for n, c in p.items()}
    return add(ans, {0: -value(ans, 1)})


def moment(p, n):
    return value(primitive(scale(p, 1, n)), 2)


def balance():
    # At t=0 a shell [1,2] expands by A(t)=1+h*t. F(t,r)=f(r/A),
    # u(t,r)=A^-5 u0(r/A). L0(0)=0 and L0'=-h A^5 int r^5 f(r) dr.
    h = F(1, 10)
    base = {0: F(1)}
    for _ in range(3):
        base = mul(base, {0: -2, 1: 3, 2: -1})
    f = mul(base, {1: 1, 0: -moment(base, 4)/moment(base, 3)})
    u = mul(base, {1: 1, 0: -moment(base, 3)/moment(base, 2)})
    u = scale(u, 1/moment(u, 4))
    assert moment(f, 3) == moment(u, 2) == 0 and moment(u, 4) == 1
    ldot = -h*moment(f, 5)
    ut = add(scale(u, -5*h), scale(deriv(u), -h, 1))
    et = scale(u, ldot)
    ett = add(scale(u, 5*h*ldot), scale(ut, 2*ldot))
    vf = scale(f, h, 1)
    vf_t = add(scale(f, -h*h, 1), scale(deriv(f), -h*h, 2))
    j2 = primitive(scale(add(vf, et), -1, 2))
    j2_t = primitive(scale(add(vf_t, ett), -1, 2))
    p3 = primitive(add(scale(f, -1, 3), scale(j2_t, -1, 1)))
    assert ldot and j2 and p3 and moment(j2, 1) == 0
    for p in (j2, j2_t, p3):
        assert value(p, 1) == value(p, 2) == 0
    assert not add(deriv(j2), scale(add(vf, et), 1, 2))
    assert not add(deriv(p3), scale(f, 1, 3), scale(j2_t, 1, 1))
    print("Trace-free reaction example  both balances and both edges verified")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    margins()
    balance()
