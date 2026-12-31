"""Exact Laurent coefficients and a negative control for Fourier aliasing."""
from fractions import Fraction as Q
from math import comb
from random import Random
from collections import defaultdict

rng = Random(496)


def transform(coeff, r):
    # Return Laurent coefficients for q(r*(z+1/z)/2)
    y = defaultdict(Q)
    for k, c in enumerate(coeff):
        t = c*(r/2)**k
        for j in range(k+1):
            y[2*j-k] += comb(k, j)*t
    return y


for k in range(41):
    for j in range(1, 9):
        r = Q(j, 16)
        a = [rng.randint(-11, 11) for _ in range(k)]
        a.append((-1)**j*j)
        y = transform(a, r)
        # Mean over the Nth roots after multiplying by z^(-k).
        N = 2*k+1
        top = sum(v for i, v in y.items() if (i-k) % N == 0)
        assert top == a[k]*(r/2)**k
        if k:
            alias = sum(v for i, v in y.items() if (i-k) % (N-1) == 0)
            assert alias == 2*top and alias != top
print("328 exact Laurent coefficient extractions passed, degrees 0 through 40.")
print("All 320 positive-degree controls alias the bottom frequency at 2k samples.")
