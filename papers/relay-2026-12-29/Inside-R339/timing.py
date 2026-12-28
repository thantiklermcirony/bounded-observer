"""R339. Integer certificate for the asynchronous pointer array. Python 3 + NumPy."""
from fractions import Fraction as F
from math import factorial, exp
from random import Random

import numpy as np


N = 6144
D = 8192                     # rates a/D
H = 16                       # grid step pi/H
L = H*D
SCALE = 10**6
LO, HI = F(333, 106), F(355, 113)


def pi_check():
    # Machin identity and alternating arctangent bounds.
    def series(n, terms):
        return sum(F((-1)**j, (2*j+1)*n**(2*j+1)) for j in range(terms))
    assert LO < 16*series(5, 6)-4*series(239, 7)
    assert HI > 16*series(5, 7)-4*series(239, 6)


def cos_table():
    # cos(2*pi*i/L). Reduce to one quadrant; use an exact degree-10
    # Taylor polynomial at the rational angle 2*HI*i/L and floor.
    pi_check()
    error = (HI-LO)/2 + (HI/2)**12 / factorial(12) + F(1, SCALE)
    assert error < F(1, 20000)
    denominator = HI.denominator * L
    divisor = denominator**10 * factorial(10)
    coeffs = [(-1)**j * (factorial(10)//factorial(2*j)) * denominator**(10-2*j)
              for j in range(6)]
    quarter = []
    for i in range(L//4+1):
        angle = 2*HI.numerator*i
        value = 0
        for term in reversed(coeffs):
            value = value*angle*angle+term
        quarter.append((value*SCALE)//divisor)
    table = []
    for i in range(L):
        j = min(i, L-i)
        table.append(quarter[j] if j <= L//4 else -quarter[L//2-j])
    assert max(map(abs, table))*N < 2**63 and D*L < 2**63
    return np.array(table, dtype=np.int64)


def main():
    # These are fixed rational rates. The proof verifies the chosen array
    # directly and assumes no statistical property of this generator.
    rng = Random(339)
    numerators = [2+sum(rng.randrange(2048) for _ in range(4)) for _ in range(N)]
    assert 0 < min(numerators) <= max(numerators) < D
    rates = np.array(numerators, dtype=np.int64)
    table = cos_table()
    peak = 0
    # Exact integer sums for x/pi = j/H in [4,D/2].
    for start in range(4*H, L//2+1, 128):
        grid = np.arange(start, min(start+128, L//2+1), dtype=np.int64)
        indices = (grid[:, None]*rates[None, :]) % L
        peak = max(peak, int(abs(table[indices].sum(axis=1)).max()))
    pointwise = F(peak, N*SCALE) + F(1, 20000)
    # Linear interpolation remainder <= max|F''|*(pi/H)^2/8.
    curvature = F(4*sum(a*a for a in numerators), N*D*D)
    remainder = curvature*(HI/H)**2/8
    assert pointwise+remainder < F(1, 20)
    # Reflection F(pi*D-x)=F(x) covers the second half of the period.
    assert 20*1800**2 <= (D-4)**2
    # Hoeffding 2 exp(-2 N/40^2) < 1/1000 by a rational lower bound for exp.
    exponent = F(2*N, 40**2)
    assert sum(exponent**j/factorial(j) for j in range(25)) > 2000
    print(f"Fixed rates: N={N}, denominator={D}, distinct={len(set(numerators))}")
    print(f"First eight numerators: {numerators[:8]}")
    print(f"Grid points={L//2-4*H+1}, peak absolute integer sum={peak}")
    print(f"Grid bound including cosine error: {float(pointwise):.9f}")
    print(f"Interpolation allowance: {float(remainder):.9f}")
    print(f"Certified Fourier bound on [4*pi,8188*pi]: {float(pointwise+remainder):.9f} < 1/20")
    print("For every gap and 4*pi <= g*t <= 1800*pi, absolute mean bias <= 1/40.")
    print(f"At one inspection, error <= 1/20 except with probability <= {2*exp(-float(exponent)):.9f}.")
    print("Zero-gap recurrence: all flips vanish at g*t = 8192*pi.")


if __name__ == "__main__":
    main()
