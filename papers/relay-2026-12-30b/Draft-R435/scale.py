"""R435 integer/rational checks of the asymptotic construction in Scale.md.
Python 3.11.9 and NumPy. No external data or probabilistic test is needed.
"""
from fractions import Fraction as F
from math import factorial

import numpy as np


NUMERATORS = (
    1579, 4231, 3984, 2546, 426, 4626, 5025, 5668, 5696, 3955,
    2625, 4468, 4360, 1143, 646, 4600, 2438, 1889, 568, 3806,
    848, 5296, 3239, 2011, 4470,
)


def constants():
    # Classical rational brackets 3.14 < pi < 22/7 and e < 11/4.
    lo, hi = F(314, 100), F(22, 7)
    assert 3*hi**4 / 9**4 < F(1, 16)
    assert F(196, 2048) < F(1, 10)
    z = F(196, 100)
    assert z*z < 6 and z < lo
    sinc_upper = sum((-z*z)**j / factorial(2*j+1) for j in range(5))
    assert max(sinc_upper, 1/lo) < F(473, 1000)
    assert F(473, 1000)*600/599 < F(12, 25)
    assert 1/lo + F(1, 4) < F(7, 12)
    assert sum(F(3, 4)**i / factorial(i) for i in range(5)) > F(25, 12)
    assert F(7, 12)**2*3*hi*F(11, 4) < 9
    assert F(12, 25) + F(1, 100) + F(4, 800) == F(99, 200)
    floor = (1-F(99, 200))**2/4
    assert floor == F(10201, 160000) > F(1, 16)
    return floor


def parameters(L):
    # Square the probability inequality so both sides are integers.
    k = 10
    while (4*L+1)**2 * 9**k >= k**k:
        k += 1
    d = (2048*k-1).bit_length()
    m = 1+d+k
    p = (800*m*L-1).bit_length()
    assert 2**(d-1) < 2048*k <= 2**d
    assert 2**(p-1) < 800*m*L <= 2**p
    return k, d, m, p


def explicit():
    L, D = 65535, 1 << 24
    k, d, m, p = parameters(L)
    assert (k, d, m, p) == (25, 16, 42, 32)
    assert len(NUMERATORS) == k and min(NUMERATORS) >= 0
    assert 100*k*max(NUMERATORS) <= D
    last = [F(c, D) for c in NUMERATORS]
    weights = [F(3, 2)] + [F(49, 100*2**i) for i in range(1, d+1)] + last
    rounded = [F((w*2**p)//1, 2**p) for w in weights]
    assert len(rounded) == m and rounded[0] == F(3, 2)
    assert rounded[-k:] == last and sum(rounded[1:]) < F(1, 2)
    assert 4*L*sum(w-b for w, b in zip(weights, rounded)) <= F(1, 200)
    # At s=j/4, the closest multiple of pi has index at most 40.
    assert F(4*L, 100*k) < 105
    assert 105 / F(314, 100) + F(1, 2) < 40
    assert 40*(F(22,7)-F(314,100)) == F(4,35)
    # Bound the largest signed 64-bit intermediates before using arrays.
    assert 7*4*L*max(NUMERATORS) < 2**63
    assert 55*D < 2**63 and k*(2*65536)**2 < 2**63
    nodes = np.arange(400*k, 4*L+1, dtype=np.int64)
    totals = np.zeros_like(nodes)
    for c in NUMERATORS:
        jmod = (7*nodes*c) % (22*D)
        distance = np.minimum(jmod, 22*D-jmod)
        units = np.maximum(0, (5*distance-4*D)//(35*256))
        assert max(units) < 2*65536
        totals += units*units
    low = int(totals.min())
    assert low >= 3*(1 << 31)
    print("Certified explicit window [1, 65535] with", m, "coefficients.")
    print("Late grid points", len(nodes), "first minimum time", F(int(nodes[totals.argmin()]),4))
    print("Minimum certified sum of squared distances", F(low, 1 << 32))


def main():
    assert __debug__, "Run with assertions enabled"
    floor = constants()
    print("Sufficient construction sizes, including the baseline")
    print("L  k  d  m  fractional_bits")
    for L in (1, 10, 65535, 10**12, 10**50):
        print(L, *parameters(L))
    explicit()
    print("Readiness floor over the whole rounded window", floor, "> 1/16")


if __name__ == "__main__":
    main()
