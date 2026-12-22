"""Rational Fourier and Gaussian checks for Leak.md, no sampled products."""
from fractions import Fraction as Q
from math import comb


def product(a, b):
    out = {}
    for i, ai in a.items():
        for j, bj in b.items():
            out[i+j] = out.get(i+j, 0) + ai*bj
    return out


def cosine(k, amplitude=1):
    return {k: Q(amplitude, 2), -k: Q(amplitude, 2)}


def decimal(x, up=False, digits=10):
    den = 10**digits
    v = -((-x*den)//1) if up else (x*den)//1
    return f"{v//den}.{v%den:0{digits}}"


def check(n):
    # Coefficients before the common Gaussian factor.
    p = cosine(n)
    u = cosine(1) | cosine(n, Q(1, n))
    sq = product(u, u)
    high = {k: v/2 for k, v in sq.items() if abs(k) > n}
    leak = product(p, high)
    assert leak.get(0, 0) == 0
    assert leak[1] == leak[-1] == Q(1, 8*n)
    assert sum(leak.values()) == Q(1, 2*n) + Q(1, 4*n*n)
    modes = 2*n+1
    D = 2*modes + 4*n*(n+1)*(2*n+1)//6
    energy = Q(5, 4) + Q(1, 2*n*n) + Q(D+3*modes, 4*D)
    assert energy < 2
    # Alternating series for exp(-modes/(4D)).
    z = Q(modes, 4*D)
    assert 0 < z < Q(1, 4)
    value = term = Q(1)
    for j in range(1, 11):
        term *= -z/j
        value += term
    upper = 2*leak[1]*value
    lower = 2*leak[1]*(value-term*z/11)
    assert lower >= Q(3, 16*n)
    # The 2n-th forward difference of the required current multiplier.
    diff = sum(Q((-1)**k*comb(2*n, k), n+k) for k in range(2*n+1))
    assert diff == Q(1, n*comb(3*n, n))
    print(n, D, decimal(energy, True), decimal(lower), decimal(upper, True),
          decimal(n*lower), 2*n)


if __name__ == "__main__":
    print("N D energy_upper cos1_lower cos1_upper N_cos1_lower jet_order")
    for n in (3, 4, 8, 16, 32, 64, 128, 256):
        check(n)
    print("All mean leaks vanish. All current differences are nonzero.")
