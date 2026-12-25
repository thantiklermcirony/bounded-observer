"""Reproduce the sufficient bounds in Local.md. Python 3, standard library.
No quantum device is simulated. Inequalities use exact rational arithmetic.
"""
from fractions import Fraction as F
from math import ceil, isqrt, comb


def moment(p, j=0):
    return sum((c / F(i + j + 1) for i, c in enumerate(p)), F(0))


def square_integral(p):
    return sum(c * moment(p, i) for i, c in enumerate(p))


def derivative(p):
    return [i * p[i] for i in range(1, len(p))]


def sqrt_up(x):
    n = isqrt(ceil(x))
    return n if n * n >= x else n + 1


def legendre2(cos_squared):
    return (3 * cos_squared - 1) / 2



def causal_kernel():
    # Differentiate d^{-k} delta^{(j)}(u-d) twice by d and subtract
    # its second u derivative. Axial tensor projection acts twice.
    terms = {(1, 0): 1}
    for _ in range(2):
        new = {}
        for (k, j), c in terms.items():
            for term, coeff in [((k + 2, j), k * (k + 1)), ((k + 1, j + 1), 2 * k)]:
                new[term] = new.get(term, 0) + c * coeff
        terms = new
    assert terms == {(5, 0): 24, (4, 1): 24, (3, 2): 8}
    return terms


def exact_phase(b, d, radius, t, g_over_pi, offset):
    # C(s) on the interval 0 <= s <= T. Exact expansion of
    # T integral b(v+s/T) b(v) dv from 0 to 1-s/T.
    assert d + offset - 2 * radius >= 0 and d + offset + 2 * radius <= t
    poly = [F(0)] * (2 * len(b))
    for i, a in enumerate(b):
        for j, c in enumerate(b):
            for l in range(i + 1):
                power = j + l + 1
                for m in range(power + 1):
                    n = i - l + m
                    poly[n] += (a * c * comb(i, l) * comb(power, m) * (-1)**m
                                * t**(1-n) / power)
    assert poly[0] == t * square_integral(b) and poly[1] == 0
    assert 2 * poly[2] == -square_integral(derivative(b)) / t
    # Two four-ball convolutions. Project each uniform ball onto one axis.
    moments = [(d + offset)**k for k in range(len(poly))]
    ball = [F(3, (k+1)*(k+3)) * (radius / 4)**k if k % 2 == 0 else F(0)
            for k in range(len(poly))]
    for _ in range(8):
        moments = [sum(comb(k, m) * moments[k-m] * ball[m] for m in range(k+1))
                   for k in range(len(poly))]
    total = F(0)
    for (k, j), coeff in causal_kernel().items():
        deriv = poly
        for _ in range(j):
            deriv = derivative(deriv)
        total += (-1)**j * coeff / d**k * sum(v * m for v, m in zip(deriv, moments))
    return g_over_pi * total


def main():
    pi_low, pi_high = F(3), F(22, 7)
    d, radius, delta = F(1), F(1, 8), F(1, 16)
    t, period, horizon = F(32), F(48), F(37)
    p = [0, 0, 0, 64, -192, 192, -64]
    area = moment(p)
    assert area == F(16, 35)
    b = p
    i = []
    for _ in range(4):
        i.append(square_integral(p))
        p = derivative(p)
    print("I0..I3 =", *(str(x) for x in i))
    assert 2 * radius < d and t + 5 + delta < period
    assert F(1, 2) > 2 * delta
    assert pi_high / (2 * area) < 4
    assert 2 * pi_high * F(3, 4) / area < 12
    assert legendre2(F(1, 3)) == 0
    assert legendre2(F(0)) == -F(1, 2)
    c = d**5 / (96 * t * i[0])  # G Q^2 / pi
    assert 24 * c * t * i[0] / d**5 == F(1, 4)
    s = d + 2 * (radius + delta)
    assert d == 1 and s - d <= F(1, 2)
    rel = (i[1] / (6 * t**2 * i[0])
           + (s**4 / 24 + d*s**3 / 6 + d**2*s**2 / 6) * i[2] / (t**4 * i[0]))
    for offset in [-2*delta, F(0), 2*delta]:
        phase = exact_phase(b, d, radius, t, c, offset)
        print("relative clock offset", offset, "4 K_AB / pi =", float(4 * phase))
        assert abs(4 * phase - 1) <= rel
    n = 8 * pi_high * c * sqrt_up(i[2] * i[3]) / (15 * t**4)
    energy = 8 * pi_high * c * i[3] / (15 * t**5)
    score = 1 - 2 * n - (pi_high * rel / 2)**2 / 2
    print("G Q^2 / pi =", c, "relative response error <=", float(rel))
    print("single pulse N <=", float(n), "energy <=", float(energy))
    print("ideal aligned score >=", float(score))

    length = 12 / radius
    k = sqrt_up(8 * c / 15 * length**6 * (F(1, 6) + F(1, 10)))
    j = sqrt_up(8 * c / 15 * length**5 * (F(1, 5) + F(1, 11)))
    u = 2 * k * horizon
    D = 4 * ((pi_high / (2 * delta) + 12) * (1 + u)
             + 4 * k * u * (1 + u) + 2 * k * (u**2 + 2))
    # 3/2 > sqrt(2).  Absolute residual includes both free clock tails.
    cost = 2 + (4 * k + 8) * horizon
    numerator = F(3, 2) * period * D / (2 * pi_low)
    M = ceil(10_000 * cost * numerator)
    err = cost * numerator / (M + 1)
    assert err < F(1, 10_000)
    finite = score - 2 * err
    transverse = pi_high * rel / 4 + 2 * n + 2 * err
    print("K, J =", k, j, "sufficient cutoff M =", M)
    print("finite aligned score >=", float(finite))
    print("finite transverse absolute error about -1/sqrt(2) <=", float(transverse))
    print("finite null connected score = 0 (factorization, product launches)")
    assert finite > F(99977, 100_000) and transverse < F(3, 1000)


if __name__ == "__main__":
    main()
