"""R189. Bounds on the constrained round trip and independent ideal-circuit check.

Only the rational inequalities certify the quoted margins. The floating-point
part checks conventions and the circuit, not the transfer ODE.
"""

from cmath import exp
from fractions import Fraction as Q
from math import comb, cos, fsum, pi, sin, sqrt

A = 100_000_000


def moment(j):
    return Q(4 ** (3 * j), (6 * j + 1) * comb(6 * j, 3 * j))


B1, B2 = moment(1), moment(2)


def margins():
    assert (B1, B2) == (Q(16, 35), Q(1024, 3003))
    r, pi_max, x = Q(1, 2048), Q(22, 7), 11
    assert 2 * pi_max / (4 * B1) < 4
    assert 16 * (pi_max * A / (8 * B2)) < (r * A) ** 2
    assert Q(8, A) < r < 1
    assert 1 - (1 + 4 * x) * r > 0
    assert 4 - (4 + 16 * x + 24 * x**2) * r > 0
    assert 8 - (8 + 4 * x + 24 * x**2) * r > 0
    delta = 10 * (6 * r / (1 - r)**2 + 5 * r**2 / (1 - r)**3) / A
    assert 0 < delta < 1
    e = delta / (1 - delta) + 8 * 16 / (2 * A * (1 - r)**2)
    eta = 5 * A * r**4 / (64 * (1 - r)**4)
    low = 1 - eta**2 / 2 - 8 * e
    root_zeta = Q(1, 20)
    ref_low = low - 4 * root_zeta
    ref_high = 4 * root_zeta + Q(4 * 6 * 4 * 8, A)
    assert low > Q(999994, 10**6) and low / 2 > Q(499997, 10**6)
    assert ref_low > Q(799994, 10**6)
    assert ref_high < Q(200008, 10**6)
    ceiling = Q(1, 2) + Q(768, A)
    controlled_low = ref_low - 8 * root_zeta**2
    scalar_low = low - 32 * e**2
    assert ceiling < Q(500008, 10**6)
    assert controlled_low > Q(779994, 10**6)
    assert scalar_low > Q(999994, 10**6)
    # Compare coefficients of the two quadratics as polynomials in sqrt(zeta).
    assert (0, 4, -8) == (Q(1, 2) - 8 * Q(1, 4)**2, 16 * Q(1, 4), -8)
    # A shell has half weight in each direction and equal selector sectors.
    for fail in [Q(0), Q(1, 400), Q(1, 16), Q(1)]:
        for score in (-2, 0, 2):
            shell = Q(1, 4) * (4 * score + 32 * (1 - fail)) - 8
            assert shell == score - 8 * fail
    print("delta, transfer bound, phase bound:", *(float(v) for v in (delta, e, eta)))
    print("outgoing lower bound and integer-shell lower bound:", float(low), float(low / 2))
    print("calibrated constrained lower, common upper:", float(ref_low), float(ref_high))
    print("selector constrained lower, scalar lower, common upper:",
          float(controlled_low), float(scalar_low), float(ceiling))
    return float(eta)


def phase(steps=4096):
    """Midpoint quadrature for the even phase, rationalized to avoid cancellation."""
    h = sqrt(pi * A / (8 * B2))

    def integrand(t):
        u = (4 * h / A) * (4 * t * (1 - t)) ** 3
        return A * u**2 / 2 * ((1 + sqrt(1 + u))**-2 + (1 + sqrt(1 - u))**-2)

    return fsum(integrand((j + 0.5) / steps) for j in range(steps)) / steps


# Bit masks in order flag, probe, choice, pointer.
blocks = [(1, 2, 4, 8), (16, 32, 64, 128)]


def rotate(v, bit, angle, flag=0, pauli_x=False):
    c, s = cos(angle), sin(angle)
    for j in range(256):
        if j & bit or (flag and not j & flag):
            continue
        a, b = v[j], v[j | bit]
        if pauli_x:
            v[j], v[j | bit] = c * a - 1j * s * b, c * b - 1j * s * a
        else:
            v[j], v[j | bit] = c * a - s * b, c * b + s * a


def copy_sign(v, flag, probe, choice, pointer):
    """On a blank pointer the sign gate maps u to (I+M)u/2 and (I-M)u/2."""
    for j in range(256):
        if not j & flag or j & (probe | pointer):
            continue
        a, b = v[j], v[j | probe]
        assert v[j | pointer] == v[j | pointer | probe] == 0
        # Choice 0 measures -Y, choice 1 measures Z.
        ma, mb = (a, -b) if j & choice else (1j * b, -1j * a)
        v[j], v[j | probe] = (a + ma) / 2, (b + mb) / 2
        v[j | pointer], v[j | pointer | probe] = (a - ma) / 2, (b - mb) / 2


def circuit(F):
    v = [0j] * 256
    v[0] = 1
    # All incoming gates above x=3 act trivially on the all-zero input.
    for flag, *_ in blocks[::-1] + blocks:
        rotate(v, flag, pi / 4, pauli_x=True)
    assert abs(v[17] + 1) < 1e-14
    for flag, probe, *_ in blocks:
        rotate(v, probe, pi / 4, flag)
    for j in range(256):
        m = sum((1 - 2 * bool(j & q)) for f, q, _, _ in blocks if j & f)
        if m:
            v[j] *= exp(1j * F if abs(m) == 2 else 0j)
    for flag, _, choice, _ in blocks:
        rotate(v, choice, pi / 4, flag)
    for block in blocks:
        copy_sign(v, *block)
    probs = [abs(a)**2 for a in v]
    assert abs(fsum(probs) - 1) < 1e-14
    assert abs(fsum(p for j, p in enumerate(probs) if j & 17 == 17) - 1) < 1e-14
    for choices in (0, 4, 64, 68):
        assert abs(fsum(p for j, p in enumerate(probs) if j & 68 == choices) - 0.25) < 1e-14
    score = fsum((-2 if bool(j & 8) != bool(j & 128) else 2) * p
                 for j, p in enumerate(probs) if j & 17 == 17 and j & 68 in (4, 64))
    assert abs(score - sin(F)) < 1e-14
    return score


if __name__ == "__main__":
    eta = margins()
    F = phase()
    assert abs(F - pi / 2) < eta and abs(F - phase(8192)) < 1e-12
    for angle in (-pi / 2, -0.2, 0.4, pi):
        circuit(angle)
    print("quadrature phase:", F)
    print("ideal outgoing constrained, common:", circuit(F), circuit(0))
