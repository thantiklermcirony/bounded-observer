"""Four-snapshot design, exact integer comparisons and synthetic channels."""
from math import pi, comb, sqrt, sin, cos
import numpy as np
from dilation import apparatus, I, axis, Z, UNITS, check


def bound(M, k, a, b):
    # Upper tail at k inclusive, p=a/b. Ratios of successive masses decrease.
    den = (k+1)*(b-a)
    num = (M-k)*a
    assert den > num
    A = den * comb(M, k) * a**k * (b-a)**(M-k)
    B = (den-num) * b**M
    assert 100*A < B
    if k == 73600:
        assert 500*A < B
    else:
        assert 10000*A < 47*B
    return A/B


if __name__ == '__main__':
    delta = pi/60
    eta = (2/3+sqrt(3)-1)/2
    ts = [i*delta for i in range(57, 61)]
    evolve = apparatus(3, 3*delta, eta)
    rz = np.trace(Z @ evolve(ts[0])(I/2)).real
    signs = [np.trace(Z @ evolve(t)(axis(j*pi/3))).real/2
             for j, t in enumerate(ts[1:])]
    W = sum(signs)/3
    check(rz, cos(pi/40)**2)
    check(W, eta*(1+cos(pi/60)**2+cos(pi/120)**2)/3)
    for x in UNITS:
        check(evolve(2*pi)(x), x)
    prob = (2+W+rz)/4
    assert (W+rz)/2 > 5/6 and prob > .923
    print(f"s_z={rz:.10f}, W={W:.10f}, signed mean={(W+rz)/2:.10f}, p_plus={prob:.10f}.")
    # Conservative rational lower bound. pi < 22/7, sqrt(3)>173205/100000.
    from fractions import Fraction as F
    eta_lo = (F(2, 3)+F(173205, 100000)-1)/2
    assert F(173205, 100000)**2 < 3
    pi_hi = F(22, 7)
    rz_lo = 1-(pi_hi/40)**2
    W_lo = eta_lo*(1-((pi_hi/60)**2+(pi_hi/120)**2)/3)
    assert (2+rz_lo+W_lo)/4 > F(923, 1000)
    # Absolute calibration allowance 1/2000 in p_plus.
    # Null <= 11/12 + 1/2000 = 5503/6000. Model >= 369/400.
    M, k = 80000, 73600
    assert F(5503, 6000) == F(11, 12)+F(1, 2000)
    assert F(369, 400) == F(923, 1000)-F(1, 2000)
    false_pos = bound(M, k, 5503, 6000)
    miss = bound(M, M-k+1, 31, 400)
    print(f"At least {k} plus outcomes in {M} independent trials.")
    print(f"Classical tail <= {false_pos:.8g} (rounded display).")
    print(f"Specified model miss <= {miss:.8g} (rounded display).")
    print("Exact integer comparisons both below 1%. The return at 2 pi passed.")
    print("Design probabilities only. No experimental trials have taken place.")
