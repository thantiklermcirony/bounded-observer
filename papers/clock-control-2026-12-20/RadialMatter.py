"""RadialMatter.md. Python standard library only. Run without -O."""
from fractions import Fraction as F
from math import exp, factorial, fsum, pi, sin, sqrt


def bounds():
    """Rational certificates using 3.14159 < pi < 22/7."""
    low_pi = F(314159, 100000)
    high_pi = F(22, 7)
    gap_low = 2 * low_pi
    d = F(1, 20)
    for radius, cap, need in [(d, F(149, 100000), 113000),
                              (F(11, 160), F(24, 10000), 43500)]:
        assert radius**3 / (9 * gap_low) < cap**2
        assert 9 * gap_low / (4 * radius**3) > need
        print(f"d={float(radius):.6f}  Qmax(C=1)<{float(cap):.6f}"
              f"  Cmin(Q=1/2)>{need}")
    assert 9 * gap_low / (8 * F(1, 10000) * d**2) > 28000000
    # sinc(r/120)^12 >= (1 - 4/(6*120^2))^12 throughout the band
    q2_low = F(63, 6) * (1 - F(4, 6 * 120**2))**12 / high_pi
    assert q2_low > F(18, 10)**2
    residual = F(1, 50)
    required = F(18, 20) - residual
    slope_cap = F(744, 1000000)
    assert d**3 / (36 * gap_low) < slope_cap**2
    pressure2 = ((3 * (2 * high_pi)**2 - 1) * slope_cap)**2 * 3 / (2 * low_pi)
    assert pressure2 < F(61, 1000)**2
    assert required - F(61, 1000) == F(819, 1000)
    w_slope = F(6, 120**2) / 6
    cost = F(3343, 100000)
    assert 8 * high_pi / 9 * residual**2 < cost**2
    y2 = 6 * ((1 - 8 * w_slope) / 2 - cost - slope_cap)
    assert y2 > F(279, 100) and y2 / d**2 > 1116
    print("B(transition)>0.88  B(isotropic term)<0.061  B(other terms)>0.819")
    print("Y2>2.79  variation>1116 for d=1/20")


def oscillator():
    """Act in the unnormalized basis (a_x^dag)^nx ... |g>, exact integers."""
    ground = {(0, 0, 0): 1}

    def apply(state, component):
        result = {}
        for n, value in state.items():
            for step, coeff in ((1, 1), (-1, n[component])):
                if coeff:
                    m = list(n)
                    m[component] += step
                    key = tuple(m)
                    result[key] = result.get(key, 0) + value * coeff
        return result

    def r2(state):
        terms = [apply(apply(state, i), i) for i in range(3)]
        keys = set().union(*terms)
        return {n: sum(term.get(n, 0) for term in terms) for n in keys}

    def inner(v, w):
        return sum(c * w.get((x, y, z), 0) * factorial(x) * factorial(y) *
                   factorial(z) for (x, y, z), c in v.items())

    def shell(state, order):
        return {n: c for n, c in state.items() if sum(n) == order}

    rg = r2(ground)
    ex = shell(rg, 2)
    re = r2(ex)
    higher = shell(re, 4)
    assert inner(ground, rg) == 3
    assert inner(ex, ex) == 6 and inner(ex, rg) == 6
    assert inner(ex, re) == 7 * inner(ex, ex)
    assert inner(higher, higher) == 20 * inner(ex, ex)
    assert set(re) == set(ground) | set(ex) | set(higher)
    # With Q/(epsilon/omega) = r2/3, q^2 coefficient is 6/9.
    assert F(inner(ex, rg)**2, 9 * inner(ex, ex)) == F(2, 3)
    print("Oscillator  Q/(epsilon/omega)  diagonal 1, 7/3"
          "  upward squares 2/3, 20/9")


def simpson(f, a=0., b=1., n=256):
    assert n % 2 == 0
    h = (b - a) / n
    return h / 3 * (f(a) + f(b) + fsum((2 if i % 2 == 0 else 4) * f(a + h * i)
                                       for i in range(1, n)))


def gaussian(u):
    return exp(-u / 2), simpson(lambda t: exp(-u * t * t / 2))


def flux_check():
    """Resolve the Hessian along the bond, and both kinetic components."""
    for u in (0., 1.e-8, 0.05, 1., 2., 7., 12.):
        h, integral = gaussian(u)
        for parallel in (False, True):
            def second(w):
                # b=1. Hessian of sqrt(6)*D in an axis parallel/perpendicular to c.
                return (w - 2 + parallel * w * (4 - w)) * exp(-w / 2)

            bond = simpson(lambda t: second(t * t * u), n=1024) / 2
            expected_bond = -(1 - u / 2) * h if parallel else -(h + integral) / 2
            assert abs(bond - expected_bond) < 2.e-10
            amplitude = -u * h
            c_grad = parallel * u * (u - 2) * h
            kinetic = 2 * (amplitude / 2 + second(u) / 4 + c_grad / 2
                           + parallel * u * amplitude / 4)
            assert abs(kinetic + (1 + u / 2) * h) < 2.e-13
            if parallel:
                assert abs(kinetic + bond + 2 * h) < 2.e-10
    print("Momentum balance and straight bond components checked at 7 wavelengths")


def example():
    eps, mass, gap = 1.e-8, 1.e-3, 2 * pi
    q = sqrt(2 / 3) * eps / gap
    d = sqrt(3 * eps / (mass * gap))
    speed = sqrt(3 * eps * gap / (4 * mass))
    print(f"Model  d_g={d:.9g}  v_rms/c={speed:.9g}  C_g={2*eps*mass/d:.9g}"
          f"  Q_eg={q:.9g}")
    assert abs(1 - 9 * gap * q**2 / (2 * eps * mass * d**2)) < 5.e-15

    def source(r, include_energy=False):
        u = eps * r**2 / (mass * gap)
        h, integral = gaussian(u)
        rho = -q * r**2 * h / 2
        if include_energy:
            rho *= 1 + 5 * eps * gap / (4 * mass)
        return rho + (gap / 2)**2 * q * ((5 + u) * h + integral)

    def target(r):
        return r**2 * (sin(r / 120) / (r / 120))**6 / 2

    def norm(f):
        def integrand(r):
            return r * f(r)**2 / pi

        a, b = (sqrt(simpson(integrand, 1., 2., n)) for n in (128, 256))
        assert abs(a - b) < 1.e-9 * b
        return b

    assert abs(source(0.) / (1.5 * gap**2 * q) - 1) < 1.e-14
    print(f"Resonant trace / (omega^2 q)={source(gap)/(gap**2*q):.10f}")
    band = norm(source)
    full = norm(lambda r: source(r, True))
    err = min(norm(lambda r: source(r) + z * target(r)) for z in (-1., 1.))
    assert 5.e-8 < band < 5.4e-8 and err > 0.88
    print(f"B(trace)={band:.10g}  B(with endpoint energy)={full:.10g}")
    print(f"B(target)={norm(target):.12g}  Best signed B(error)={err:.12g}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    bounds()
    oscillator()
    flux_check()
    example()
