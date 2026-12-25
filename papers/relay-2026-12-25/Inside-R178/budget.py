"""Reproduce finite-budget inequalities and sample scattering checks in Budget.md.

No external dependencies. Rational comparisons certify the stated margins.
The finite-cutoff scattering table uses floating point for illustration.
"""
from fractions import Fraction as F
from math import factorial, sqrt

T = 100_000_000
EPS = F(1, 4000)
LOW, HIGH = F(5, 2), F(11, 4)


def speed_squared(z):
    return z * (4 - z)


def inequalities():
    assert F(1, 2) * 4 + 1 == 3
    assert (1 + F(1, 2) * 4) / (1 + F(1, 2)) == 2
    v0sq_min = speed_squared(HIGH)
    v2sq_min = speed_squared(LOW - 2)
    v2sq_max = speed_squared(HIGH - 2)
    assert (v0sq_min, v2sq_min, v2sq_max) == (F(55, 16), F(7, 4), F(39, 16))
    assert v0sq_min > F(185, 100)**2 and v2sq_max < F(157, 100)**2
    assert 4 - HIGH - F(1, 4) == 1
    eta2, w2 = F(2, 16), F(12, 16)
    assert F(5, 4) - F(1, 4) - w2 == F(1, 4)
    # Enclose the square roots in the lower bound for (3) outwards.
    assert F(196, 10)**2 < 385
    assert F(807, 100)**2 > 65
    p_lower = (F(196, 10) / 32) / (F(807, 200) + eta2)**2
    assert p_lower > F(1, 30)
    print("Pair bound (all retained levels L >= 2 and full oscillator):", p_lower, "> 1/30")
    # |v'| = |2-z|/v and |v''| = 4/v^3. Closed d_n is minimized at n=4, E=HIGH.
    assert F(3, 2)**2 / v2sq_min < 4 and 16 / v2sq_min**3 < 4
    d2_min = (4 - HIGH) * (8 - HIGH)
    assert d2_min == F(105, 16) and d2_min >= 4
    assert 1 + 4/d2_min < 4 and 16/d2_min**3 < 1
    # |d'| <= 2, |d''| <= 1, ||S|| <= 1.
    S1, S2 = 2, 1 + 2*2**2
    assert S2 == 9
    assert 2+w2*S1 <= 4 and 2+w2*S2 <= 9
    a0, a1, a2 = 2, 2 + 4*2, 2 + 9*2 + 2*4*10
    assert (a0, a1, a2) == (2, 10, 100)
    b0, b1, b2 = a0, a1 + S1*a0, a2 + 2*S1*a1 + S2*a0
    assert (b0, b1, b2) == (2, 14, 158)
    # Sum powers of j against x^j for j >= 1 via repeated x d/dx, at x=1/4.
    x = F(1, 4)
    power0 = x/(1-x)
    power2 = x*(1+x)/(1-x)**3
    power3 = x*(1+4*x+x*x)/(1-x)**4
    power4 = x*(1+11*x+11*x*x+x**3)/(1-x)**5
    assert 1+2*power0 <= 2**2
    assert 2*power2/4 <= 2**2
    assert 2*(power4/16+power3/4+power2/4) <= 8**2
    assert (2*b0, 2*b0+2*b1, 8*b0+4*b1+2*b2) == (4, 32, 388)
    pi_upper = F(22, 7)
    assert F(32, 3) < F(33, 10)**2
    assert F(33, 10)*4*pi_upper < 42
    assert F(33, 10)*32*pi_upper**2 < 1100
    # h=(2 pi v)^(-1/2) has bounds 1,1,4.
    assert 42+4 < 50 and 1100+2*42+4*4 < 1400
    assert 4*3 <= 12 and 50*3+4*10 <= 200
    assert 1400*3+2*50*10+4*100 <= 6000
    assert F(1400*4+2*50*32+4*388, 4) < 3000
    # Velocity margins as rational numbers.
    R = F(17, 10)
    assert F(99, 100)-R/F(185, 100) > (1+R)/40
    outer = R+F(1, T)
    assert F(99, 100)-outer/F(185, 100) > (1+outer)/40
    assert R/F(157, 100)-F(101, 100) > (1+R)/40
    assert F(23, 20)-1 > F(33, 10)/40
    tail = F(6000*40**2 + (6*200+10*12)*40**3 + 12*12*40**4, 4)
    assert tail == 115_680_000
    assert 4*tail**2 < EPS**2 * T**3
    assert F(3000, 1)/(F(99, 100)*T)**2 < EPS/10
    assert 64-F(23, 10) > 60
    assert F(8*3, 60) == F(2, 5)  # e < 3
    assert 4 * F(2, 5)**20 < EPS/10 and 60*T > 20
    assert 4+2*F(3, 2)+F(3, 10) < 8
    print("Open norm tail <= 231360000 / T^(3/2) < 1/4000; closed and end errors each < 1/40000")
    reference_tail = F(100, T)
    assert F(T//100, 4*T) == F(1, 400)
    assert F(4*6*T, 5*2**100) < F(2, 10**11)**2
    assert F(1825, 10000)**2 < F(1, 30)
    boundary = F(9, 4) * (9*EPS)**2
    assert boundary < F(12, 1_000_000)
    assert 2*(F(1825, 10000)-6*EPS)**2-boundary > F(65, 1000)
    print("Finite visible energy debit: coupled > 0.065, uncoupled absolute change < 0.000012")
    alt = (F(1825, 10000)-8*EPS)**2-reference_tail
    null = (8*EPS)**2+reference_tail
    assert alt > F(32, 1000) and null == F(5, 1_000_000)
    print("Accepted bit bounds: coupled >", alt, "uncoupled <=", null)
    exponent = 60_000 * F(32, 1000) / 400
    assert 1/sum(exponent**j/factorial(j) for j in range(16)) < F(9, 1000)
    assert 60_000*null/400 == F(75, 100_000)
    assert 4+F(1, 4)+2*pi_upper < 11
    assert 4+4+F(1, 2)+F(1, 4)+2*pi_upper < 16
    print("60000 fresh trials: miss < 0.009, false positive <= 0.00075")
    print("Per-trial mean < 11. L=2 hard ceiling < 16 including reference and shift.")


def scattering(energy, delta, cutoff):
    """Closed Jacobi inverse by a backwards continued fraction."""
    correction = 0.0
    for n in range(cutoff, 3, -2):
        d = sqrt((n-energy)*(n-energy+4))
        den = d+(2*n+1)/4+delta-correction
        assert den > 0
        correction = (n-1)*n/16/den
    u, z = 0.25+delta, 1.25+delta-correction
    assert -1e-14 <= u <= 0.25 and 0.25 <= z <= 1.25
    eta = -sqrt(2)/4
    v0, v2 = sqrt(speed_squared(energy)), sqrt(speed_squared(energy-2))
    det = (1j*v0-u)*(1j*v2-z)-eta**2
    a0 = 1j*v0*(1j*v2-z)/det
    a2 = 1j*v0*eta/det
    p2 = 2*v2/v0*abs(a2)**2
    assert abs((1j*v0-u)*a0-eta*a2-1j*v0) < 1e-12
    assert abs((1j*v2-z)*a2-eta*a0) < 1e-12
    assert abs(abs(a0)**2+abs(a0-1)**2+p2-1) < 1e-12
    assert p2 > 1/30
    return p2


def samples():
    print("Finite-cutoff scattering samples, floating point. Each row checks 257 energies.")
    print(" L     delta        min p2      max p2")
    for cutoff in (2, 4, 8, 32, 128):
        for delta in (-0.25, (1-sqrt(2))/2, 0.0):
            ps = [scattering(2.5+j/1024, delta, cutoff) for j in range(257)]
            print(f"{cutoff:3d}  {delta: .8f}  {min(ps):.8f}  {max(ps):.8f}")
    print("Bounds checked. Full scattering and propagation arguments are in Budget.md.")


if __name__ == "__main__":
    inequalities()
    samples()
