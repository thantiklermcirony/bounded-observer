"""R190. Exact sufficient bounds for the density packet, budget and reflected flux.

No hidden clock, differential operator or gravitational apparatus is simulated.
"""
from fractions import Fraction as F

if not __debug__:
    raise RuntimeError("Run with assertions enabled.")


def limits(residual, eps):
    # Scan all loads at once. Their second nominal line is at most -2.
    t = residual / eps
    assert 0 < t < 1
    w = residual / (2 - eps)
    scan_lo = (1 - t*t - 4*w) / 5
    scan_hi = (1 + 4*w + 4*w*w) / 5

    # Joint selector. Use 1-t^2 as a lower bound for sqrt(1-t^2).
    g = residual / (1 - t*t)
    q = t / (1 - t*t)
    j = g / 1024
    assert 32 * F(16, 5) > 10**2 and j < 1
    flux_error = (2*g + q/2) / (32*10) + (g + q/2) / 1024
    amp_error = (flux_error + j) / (1 - j)
    prob_error = t*t + 2*amp_error
    return scan_lo, scan_hi, prob_error


def run():
    # Fractions throughout. In binary64, these distinct carrier energies coincide.
    k, length = 2**60, 2**22
    a, c = k + 2, k + 6
    ta, tc = F(a*a, 2*k), F(c*c, 2*k)
    delta = tc - ta
    m0, m1 = ta - F(1, 2), tc - 2
    e = m1 + F(3, 4)
    cap = F(5, 4)
    assert tc - e == cap and delta == 4 + F(16, k)
    assert m0 - F(k, 2) == F(3, 2) + F(2, k)
    assert m1 - F(k, 2) == 4 + F(18, k)
    X = length + 2
    eps = F(1, 4096)
    assert k - 2*eps - 4*X > 0
    assert (32*32 == 1024 and eps / F(k, 2) == F(1, 2**71))

    # The 64 scan settings and selector endpoint.
    for j in range(65):
        t = F(j, 128)
        b = 1 - 2*t/5
        low = m1 + 4*t/5 - tc
        high = m0 + t/5 - ta
        assert 2*high + b == 0 and 2*b + low == 0
        assert -high + 2*b == F(5, 2) - t
        assert -b + 2*low == 2*(t-F(5, 2))
        assert low == -2*b and F(4, 5) <= b <= 1
        assert t-F(5, 2) <= -2
        # Both positive clocks agree on the central kinetic values.
        assert max(tc-ta, 0) == (delta/16)*(c-a)**2
        assert max(tc-tc, 0) == (delta/16)*(c-c)**2
        assert (ta-tc)**2/delta == delta and (tc-tc)**2/delta == 0

    # Standard pi < 22/7. The second-derivative bound includes the envelope ends.
    upper_pi, lower_sqrt3 = F(22, 7), F(17, 10)
    assert lower_sqrt3**2 < 3
    d1 = 2*upper_pi/(lower_sqrt3*length)
    d2 = 4*upper_pi**2/(lower_sqrt3*length**2)
    r = F(1, 10**6)
    assert F(c, k)*d1 + d2/(2*k) < r
    assert (delta/16)*(8*d1 + d2) < 2*r
    quartic = 2 + 3/(2*delta) + F(5, 12)
    assert quartic < F(28, 10) and quartic + F(2, 6) < F(32, 10)
    # Universal necessary condition from the successful launch.
    t = r/eps
    sqrt5_hi = F(2237, 1000)
    assert sqrt5_hi**2 > 5 and 1-t*t-2*t > 0
    miss = (sqrt5_hi*eps + 5*t)/(1-t*t-2*t)
    assert cap - miss > F(122879, 100000)
    print("65 loads, both central modes, dilation margin and packet residuals pass.")
    print("Necessary extra budget > 1.22879. Sufficient for the clipped clock: 1.25.")
    print("Target launch acceptance >= %.12f." % float(1-t*t))

    check0, check1, check2 = (limits(q*r, eps) for q in (1, 2, F(32, 10)))
    for name, (lo, hi, err) in (("Density and clipped", check0), ("Local shifted", check1),
                                ("Local even", check2)):
        print("%s: scan bounds %.12f, %.12f. Flip error bound %.12f."
              % (name, float(lo), float(hi), float(err)))
    assert F(199996, 10**6) < check0[0] and check0[1] < F(200001, 10**6)
    assert F(199985, 10**6) < check1[0] and check1[1] < F(200001, 10**6)
    assert F(199964, 10**6) < check2[0] and check2[1] < F(200002, 10**6)
    assert check0[2] < F(34, 10**6) and check1[2] < F(101, 10**6)
    assert check2[2] < F(226, 10**6)
    assert 2*check0[2] < F(68, 10**6)
    assert check0[2]+check1[2] < F(135, 10**6)
    assert check0[2]+check2[2] < F(260, 10**6)
    l0, l1 = F(16, 5), F(320)
    assert (l1-l0)/(l1+l0) == F(99, 101)
    for h in (F(32), F(34)):
        gain2 = (l1-l0)**2*h*h/((l0*l0+h*h)*(l1*l1+h*h))
        assert gain2 == 1/(1+((h+1024/h)/(l1-l0))**2)
        assert gain2 - max(check0[2], check1[2], check2[2]) > F(96, 100)
    print("Flip differences < 0.000068 clipped, 0.000135 shifted and 0.000260 even.")
    print("Contraction ratio for the impedance series: 99/101.")


if __name__ == "__main__":
    run()
