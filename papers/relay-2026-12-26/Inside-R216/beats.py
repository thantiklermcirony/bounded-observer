"""R216 mixed model. Exact rational checks for the two-frequency trial.

No floating-point computation enters any inequality. The polynomials below
use ascending coefficients. The perimeter formula, continuum estimates and
the averaging argument are in Beats.md.
"""
from fractions import Fraction as F


def multiply(p, q):
    r = [F(0)] * (len(p) + len(q) - 1)
    for i, u in enumerate(p):
        for j, v in enumerate(q):
            r[i + j] += u * v
    return r


def main():
    if not __debug__:
        raise RuntimeError("Run Python with assertions enabled.")
    gamma = F(1, 4)
    t = F(1, 101)
    r = F(10, 101)
    assert r ** 2 == t * (1 - t)
    D = (1 - 2 * t) * (1 + 2 * gamma * r)
    C = 1 + 3 * t
    M = 2 - 2 * r - 2 * gamma * r ** 2
    s = D * C ** 2 / (D * C + 3 * r * M)
    target = M * (1 - s / C)
    assert s == F(4729296, 6907289)
    assert target == F(420077780, 697636189)
    print("b^2 =", s, "   monochromatic minimum squared =", target)

    # With p = sqrt(z/(1-z)), h(z)-target has positive denominator
    # (1+p^2)^2(1+4p^2). Certify the numerator as square times quartic.
    mass = [2, -2, 4 - 2 * gamma, -2, 2]
    h_num = multiply(mass, [1 - s, 0, 4 - s])
    h_den = multiply([1, 0, 2, 0, 1], [1, 0, 4])
    diff = [u - target * v for u, v in zip(h_num, h_den)]
    quartic = [39753612, -84836932, 78351291, -80733592, 58909212]
    scale = 1395272378
    assert multiply([1, -20, 100], quartic) == [scale * v for v in diff]
    c0, c1, c2, c3, c4 = quartic
    remainder = c2 - F(c1 ** 2, 4 * c0) - F(c3 ** 2, 4 * c4)
    assert c0 > 0 and c4 > 0 and remainder > 0
    assert diff[-1] > 0  # z=1
    print("All monochromatic fractions covered. Quartic square remainder positive.")

    eps = F(1, 4)
    z = F(1, 2)
    Cz = 1 + 3 * z
    assert Cz != C  # Distinct wave numbers at this nonzero drift.
    Mz = 2 - 1 - 2 * gamma * z * (1 - z)
    tangent = Mz - 2 * gamma * (z - t) ** 2 - target * Cz / (Cz - s)
    # Squared cross coefficient before 2 eps cos(kx) in Y-tS.
    cross_sq = (1 - 11 * t) ** 2 / 202
    assert cross_sq == r ** 2 * F(81, 202)
    penalty = 2 * gamma * (eps ** 2 * (z - t) ** 2 + 2 * cross_sq) / (1 - eps) ** 2
    assert tangent == -F(76084009641, 1023276713812)
    assert penalty == F(167589, 8242408)
    assert tangent + penalty < -F(54, 1000)
    # The charge density averaged over one beat is sqrt(target)*charge_factor.
    charge_factor = C / (C - s) + eps ** 2 * Cz / (Cz - s)
    gain = -eps ** 2 * (tangent + penalty) / (2 * target * charge_factor)
    assert gain > F(1, 1200)
    print("Twice action per eps^2. Tangent =", tangent)
    print("Penalty upper bound =", penalty, "   sum below -0.054.")
    print("Two-frequency rate below 1199/1200 of every monochromatic rate.")

    # Rational guards for the two exact plane-wave windows.
    assert F(1, 5) * F(11, 5) ** 2 / (F(1, 5) * F(11, 5) + F(3, 2)) > F(49, 100)
    slow = F(9, 10) * (F(11, 5) - F(49, 100)) / (F(351, 100) * F(51, 100))
    assert slow < F(87, 100)
    assert F(1, 9999) < F(1001, 100000) ** 2
    assert F(101, 100) * F(10003, 10000) < F(1011, 1000)
    lower = 3 * (F(19799, 10000) - F(1001, 100000) * F(1011, 1000))
    lower /= F(1011, 1000) + F(6, 100)
    assert lower > F(27, 5)
    assert F(27, 5) ** 2 * F(9999, 10 ** 8) > F(1, 20) ** 2
    assert F(10000, 9999) / F(27, 5) ** 2 < F(35, 1000)
    assert F(5, 27) + F(105, 1000) * (1 + F(5, 27) / 20) < F(1, 3)
    print("Window arithmetic passed for b^2 <= 0.49 and 0.95 <= b^2 < 1.")


if __name__ == "__main__":
    main()
