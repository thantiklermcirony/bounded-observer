"""R267. Check constants and test two common finite-range clock directions.

The bounds in Noise.md are analytic. This replay checks rational upper
estimates and computes the two adverse examples on the proposed speed grid.
"""

from fractions import Fraction as F
from math import cos, pi, sqrt


def check_constants():
    # Use pi < 22/7 and rational bounds for the square roots.
    nu = F(2237, 2000)
    root2, root3 = F(1414, 1000), F(1732, 1000)
    assert 4 * nu**2 > 5 and root2**2 < 2 and root3**2 < 3
    h = F(22, 7) / 64
    beta = 1 / (1 - h)
    assert 1 + 2 / root3 + F(1, 6) < F(5, 2)
    assert 5 * h * beta * nu * F(6, 5) < F(7, 20)
    assert F(4, 5) - nu / 200 > F(79, 100)
    assert 3 * F(22, 7) / root2 * 4 * beta * nu < 32
    assert beta * (1 + (1 + 2 / root3) * nu) < 4
    assert beta * (1 + 2 * nu) < 4 and 15 * beta * nu < 18
    # Dyadic inverse on each nonconstant even power through degree 64.
    for n in range(2, 65, 2):
        u = F(1, 2**n)
        assert (1 - 3 * u + 2 * u**2) * (2 / (1 - 2 * u) - 1 / (1 - u)) == 1


def cheb(d, x):
    a, b = 1, x
    for _ in range(d):
        a, b = b, 2 * x * b - a
    return a


def cusp(n, x):
    # Truncated cosine series for |x|, re-centred at zero.
    return 4 / pi * sum(
        (1 - (-1)**j * cheb(2 * j, x)) / (4 * j * j - 1)
        for j in range(1, n // 2 + 1)
    )


def polynomials(case, d, eps, x):
    """Return A(x), Z(x). Both examples have t = 0."""
    if case == "cusp":
        n = d - d % 2
        zeta = pi * (n + 1) * eps / 32
        return 1, 2 * zeta * cusp(n, x) / x if x else 0
    t0 = cheb(d, 0)
    j = (cheb(d, 2 * x) - t0) / (1 + abs(t0))
    j_over_x = j / x if x else 2 * d * cheb(d - 1, 0)
    eta = eps / 6
    return 1 - eta * j, 2 * eta * j_over_x


def audit(case, d, eps):
    # Samples with |p| = y/2. The two signs of sin(k) coincide here
    # since A and Z depend only on x = cos(k).
    N = 32 * d
    mesh = [cos(j * pi / N) for j in range(N // 2)] + [0.0]
    worst_spread = 0.0
    for scale in (1, 0.5):
        for node in mesh:
            y = scale * node
            rates = []
            for r in (1, 2, 4):
                for x in (y / r, -y / r):
                    a, z = polynomials(case, d, eps, x)
                    p = r * x / 2
                    for band in (-1, 1):
                        rates.append(abs(band * (a + p * z) / sqrt(1 + p * p)))
            assert min(rates) >= 0.8 and max(rates) <= 1.2
            if y == 0:
                assert all(rate == 1 for rate in rates)
            worst_spread = max(worst_spread, max(rates) - min(rates))
    assert worst_spread <= eps + 1e-14
    a, z = polynomials(case, d, eps, 1)
    if case == "cusp":
        error = (abs(a + z / 2) - 1) / sqrt(1.25)
        n = d - d % 2
        assert error >= (pi * (n + 1) - 4) * eps / (32 * sqrt(1.25)) - 1e-14
    else:
        error = (abs(a + 2 * z) - 1) / sqrt(5)
        j1 = (cheb(d, 2) - cheb(d, 0)) / (1 + abs(cheb(d, 0)))
        assert abs(error - eps * j1 / (2 * sqrt(5))) < 1e-12
    return worst_spread, error


def main():
    check_constants()
    print("Rational constant checks and even-power inverse through degree 64 passed.")
    eps = delta = 1e-5
    print("Hypothetical true spread and rest error budgets both 1e-5")
    print("m  d   T_d(2)  shared bound   full bound")
    degrees = (2, 3, 4, 5, 6, 8, 10, 12)
    for d in degrees:
        w = cheb(d, 2)
        shared = delta + (32 * d + 4) * eps
        full = delta + (544 * d + 4 + 18 * w) * eps
        print(f"{d-1:2d} {d:2d} {w:8d}  {shared:12.6f} {full:12.6f}")
    print("Synthetic common generators with exact rest calibration")
    print("Each row gives maximum sampled spread and departure from the")
    print("dynamic law at x=1 for carrier 1 (cusp) and carrier 3 (growth).")
    print("m  d    cusp spread   departure   growth spread   departure")
    for d in degrees:
        a, b = audit("cusp", d, eps)
        c, e = audit("growth", d, eps)
        print(f"{d-1:2d} {d:2d}    {a:.4e}  {b:.4e}      {c:.4e}  {e:.4e}")


if __name__ == "__main__":
    main()
