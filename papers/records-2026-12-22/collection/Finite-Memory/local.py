"""Strictly local current readout. Standard Python 3, no external data.

q = width * incident energy / hbar.  k = width * outgoing energy / hbar.
All advantages are 2*success - 1. The profile is supported on [0,1].
"""

from fractions import Fraction as F
from math import exp, expm1, pi, sin, sqrt


NORM = 6930
BASE = [0, 0, 1, -4, 5, -2]  # times sqrt(NORM)


def integral(p):
    return sum(x*F(1, i+1) for i, x in enumerate(p))


def norm2(p):
    return NORM*sum(x*y*F(1, i+j+1)
                    for i, x in enumerate(p) for j, y in enumerate(p))


def triangle(m, n):
    """Integral of -x^m y^n log(x-y) over 0 < y < x < 1."""
    harmonic = sum(F(1, j) for j in range(1, n+2))
    return (harmonic + F(1, m+n+2))/(n+1)/(m+n+2)


def log_norm(p):
    return NORM*sum(x*y*(triangle(i,j)+triangle(j,i))
                    for i, x in enumerate(p) for j, y in enumerate(p))


derivative = [i*x for i, x in enumerate(BASE) if i]
primitive = [0] + [x*F(1, i+1) for i, x in enumerate(BASE)]
D2 = norm2(derivative)
G = log_norm(BASE)
G1 = log_norm(derivative)
gamma = G/pi
variance = G1/(4*pi)
overlap = 3*NORM*integral(primitive)**2/(4*G)


def full(q):
    return sqrt(-expm1(-4*gamma*q))


def ramsey(q, coupling):
    added = D2*coupling**2/4
    advantage = exp(-2*variance*coupling**2)*abs(sin(2*coupling*sqrt(q)))
    return added, advantage


def finite_ratio(q, k):
    """One right-half-line witness, using an analytic bound on the tail."""
    zeta = 1-max(0., float(overlap)-2*sqrt(2*k))**2/8
    return min(1., zeta + full(q) + 2*sqrt(gamma*q))


def main():
    assert integral(BASE) == 0 and norm2(BASE) == 1
    assert D2 == 44 and G == F(77,120) and G1 == F(77,4)
    assert norm2(primitive) == F(5,78) and overlap == F(9,196)
    print(f"Exact D^2 = {D2}, G = {G}, G1 = {G1}, overlap lower bound = {overlap}")
    print(f"N/q = {gamma:.10f}, V = {variance:.10f}")
    # Set hbar and I to one. Then width = q. Compare fixed added energy
    # against fixed rescaled added energy, at the optimal weak-signal coupling.
    best = 1/(2*sqrt(variance))
    cost, _ = ramsey(1., best)
    limit = best*exp(-.5)/sqrt(gamma)
    print(f"lambda = {best:.9f}, k_added = {cost:.9f}, limiting fraction = {limit:.9f}")
    print("     q        full        fixed K=1   fraction   fixed k_added  fraction")
    for q in (1., .1, .01, .001, 1e-5, 1e-7, 1e-9):
        k1, a1 = ramsey(q, 2*sqrt(q/D2))
        k2, a2 = ramsey(q, best)
        f = full(q)
        assert abs(k1-q) < 1e-14 and abs(k2-cost) < 1e-14
        assert 0 < max(a1, a2) <= f
        assert a1 <= 4*sqrt(q*k1*norm2(primitive))
        print(f"{q:8g}  {f:11.5g}  {a1:11.5g}  {a1/f:9.6f}   {a2:11.5g}  {a2/f:.7f}")
    assert abs(a2/f-limit) < 1e-8 and a1/f < 1e-4
    q, k = 1e-10, 1e-5
    upper = finite_ratio(q,k)
    assert upper < .9999
    print(f"One explicit witness at q={q:g}, k={k:g} bounds the fraction by {upper:.9f}.")
    print("All checks passed.")


if __name__ == "__main__":
    main()
