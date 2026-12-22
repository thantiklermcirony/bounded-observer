"""Exact checks for the scalar reference examples in Rods.md."""
from fractions import Fraction as F
from itertools import product
from math import isqrt


def check(actual, expected):
    if actual != expected:
        raise AssertionError((actual, expected))


def root(v):
    r = F(isqrt(v.numerator), isqrt(v.denominator))
    check(r * r, v)
    return r


def nonlinear(q, y, beta):
    # Apply the first and second derivatives of sqrt to its radicand.
    r = root((1 + q*q) * (1 + 2*beta*y))
    sq, sy = 2*q*(1 + 2*beta*y), 2*beta*(1 + q*q)
    sqq, sqy, syy = 2*(1 + 2*beta*y), 4*beta*q, F(0)

    def second(sij, si, sj):
        return sij/(2*r) - si*sj/(4*r**3)

    return (sq/(2*r), sy/(2*r), second(sqq, sq, sq),
            second(sqy, sq, sy), second(syy, sy, sy))


def quadratic(q, beta, b):
    return beta*q/b, b, beta/b, F(0), F(0)


def symbol(partials, q, beta, d):
    """Return mean root and squared half-difference from the 2 by 2 system."""
    hq, hy, hqq, hqy, hyy = partials
    check(hq*hy, beta*q)
    return -hqy*d, hqq*(hy + hyy*d*d)


def slice_check(q, g, a2):
    # Signed gradients of the first rod and clock point along axis one.
    q0 = F(3, 4)
    g0 = -q*g/q0
    check(q*g + q0*g0, F(0))

    def energy(p, gradient):
        return root((1 + p*p)*(1 + gradient*gradient)) - 1

    total = energy(q, g) + energy(q0, g0) + 2*energy(F(0), F(3, 4))
    gravity = 2*(3*a2 - 9*a2/2)
    check(gravity + total, F(0))
    if g:
        clock = nonlinear(q0, g0*g0/2, F(1))[0]
        rod = nonlinear(q, g*g/2, F(1))[0]
        check(clock + q/q0*rod > 0, True)


def main():
    loads = [F(0), F(3, 4), F(5, 12)]
    momenta = loads + [-x for x in loads[1:]]
    directions = [F(-1), F(-3, 5), F(0), F(3, 5), F(1)]
    cases = 0
    for c, q, cg, cosine in product([F(1), F(2), F(3, 5)], momenta, loads, directions):
        beta, g = c*c, cg/c
        y, d = g*g/2, g*cosine
        r = root((1 + q*q)*(1 + 2*beta*y))
        nonlinear_pair = symbol(nonlinear(q, y, beta), q, beta, d)
        check(nonlinear_pair, (-beta*q*d/r, beta/(1 + q*q)*(1 - beta*d*d/(1 + 2*beta*y))))
        for b in [F(1), F(7, 5)]:
            check(symbol(quadratic(q, beta, b), q, beta, d), (F(0), beta))
        cases += 1
    print(cases, "combinations of calibration, momentum, gradient and direction passed")
    print("Flux and wave coefficients checked for one nonlinear law and two quadratic normalizations")

    def speeds(q, g, d):
        mean, gap2 = symbol(nonlinear(q, g*g/2, F(1)), q, F(1), d)
        gap = root(gap2)
        return mean - gap, mean + gap

    full = (F(-1), F(1))
    slow = (F(-4, 5), F(4, 5))
    shifted = (F(-1), F(7, 25))
    table = [(full, full), (slow, full), (slow, slow), (shifted, slow)]
    print("beta = 1")
    print("q    |g|  parallel    transverse")
    a2_values = [F(1, 4), F(1, 3), F(1, 3), F(13, 24)]
    for (q, g), expected, a2 in zip(product(loads[:2], repeat=2), table, a2_values):
        slice_check(q, g, a2)
        along, across = speeds(q, g, g), speeds(q, g, F(0))
        check((along, across), expected)
        check(speeds(q, g, -g), (-along[1], -along[0]))
        print(f"{str(q):4} {str(g):4} {along[0]}, {along[1]}".ljust(22)
              + f"{across[0]}, {across[1]}")
    print("All four rows and reversed directions passed")
    print("Flat initial constraints passed for A^2 =", ", ".join(map(str, a2_values)))


if __name__ == "__main__":
    main()
