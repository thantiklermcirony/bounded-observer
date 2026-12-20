"""Finite internal switch bounds. No hardware data or large matrix allocation."""
from math import sin, asin, pi, sqrt
from cmath import exp
from fractions import Fraction as F


def certify():
    lo, hi = F(314159, 100000), F(314160, 100000)
    def arctan(n):
        seq = [F((-1)**i, (2*i+1)*n**(2*i+1)) for i in range(10)]
        return sum(seq), sum(seq[:-1])
    u, v = arctan(5)
    x, y = arctan(239)
    assert lo < 16*u-4*y < 16*v-4*x < hi
    N, w = 10**12, F(1, 100000)
    assert F(5, 4)+hi/3+2*w < F(5, 2) and F(3, 4) > 2*w and lo/6 > 4*w
    assert hi**2 < 12 and hi**4 < 54*2
    assert 6+16+4*hi+16 < 51
    tail = 102/(lo*N*w/4)**2
    truncation = (2+12/w)*tail
    total = 6*hi*w+truncation
    assert total < F(2, 10000)
    K = F(811, 1000)**2
    R, s = 1-K, K/2-F(9, 1000)
    assert 0 < s < R
    low, high = F(866025, 10**6), F(866026, 10**6)
    assert low**2 < F(3, 4) < high**2
    assert (K*high-F(34190, 10**5))**2 < 4*s*s*(1-(s/R)**2) < (K*low-F(34188, 10**5))**2
    assert K*low > F(34190, 10**5)
    assert (F(326243439, 10**9)-F(1, 100))*3/hi > F(3019, 10000)
    print(f"Pointer dimension each {2*N+1}, finite Hamiltonian width cap {float(hi*N+8/w+4):.7g}")
    print(f"Fourier tail cap {float(tail):.8g}, projection error cap {float(truncation):.8g}")
    print(f"Total bit error cap {float(total):.9g} < 0.0002")


def read():
    k = .811
    b = sqrt(1-k*k)
    a = pi/6
    lam = asin((k*k/2-.009)/(1-k*k))/a
    def A(v):
        x, y, z, t = v
        return (k*y+b*z, k*x-b*t, b*x+k*t, -b*y+k*z)
    def B(v):
        x, y, z, t = v
        return (k*y-b*z, k*x-b*t, -b*x-k*t, -b*y-k*z)
    def distance(u, v):
        return max(abs(x-y) for x, y in zip(u, v))
    for j in range(4):
        v = [int(j == i) for i in range(4)]
        for C in (A, B):
            assert distance(C(C(v)), v) < 1e-14
        assert distance(A(B(v)), B(A(v))) < 1e-14
    def probability(D, state, d):
        u = [x*exp(-1j*f*d) for x, f in zip(state, (0, 1, lam, 1+lam))]
        return sum(abs(x+y)**2 for x, y in zip(u, D(u)))/4
    vac = [1, 0, 0, 0]
    for C, D in ((A, B), (B, A)):
        vals = []
        for case, d in (("contrast", a), ("early", a), ("late", 2*a)):
            p = []
            for sign in (1, -1):
                if case == "contrast":
                    v = [1, sign*exp(1j*a), 0, 0]
                else:
                    v = [x+1j*sign*y for x, y in zip(vac, C(vac))]
                p.append(probability(D, [x/sqrt(2) for x in v], d))
            vals.append(p[0]-p[1])
        assert distance(vals, [.811, .009, .3418898052762467]) < 1e-13
        print(f"{C.__name__} to {D.__name__}. Ideal contrast, early, late:", *(f"{x:.9f}" for x in vals))
        assert vals[0]-.0004 > .81 and abs(vals[1])+.0004 < .01 and vals[2]-.0004 > .34


if __name__ == "__main__":
    certify()
    read()
    print("No external triggers during the modeled run. No trial data.")
