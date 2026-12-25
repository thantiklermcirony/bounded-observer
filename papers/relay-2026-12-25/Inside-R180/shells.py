"""Common shells. Exact discrete checks, then separate quadrature illustrations."""
from fractions import Fraction as F
from itertools import permutations
from math import sqrt, log1p, exp, expm1, fsum, prod

a = (2, 4, 1)  # b in units of 1/32
b = (4, 1, 2)
u = (F(1, 4), F(1), F(4))  # masses squared in units k0^2


def check(ok):
    if not ok:
        raise AssertionError("common shell check failed")


def exact_pair():
    def gamma2(row, s):
        return sorted(c*c*(s+t) for c, t in zip(row, u))
    check(gamma2(a, 0) == gamma2(b, 0) == [1, 4, 16])
    def fourth(row, s):
        return sum(x*x for x in gamma2(row, s))
    slope = 2*sum((j**4-i**4)*t for i, j, t in zip(a, b, u))
    for s in (0, F(1, 777), 1, 2, 10, 10**7):
        check(fourth(b, s)-fourth(a, s) == slope*s)
        rows = [p for p in permutations(a) if gamma2(p, 0) == [1, 4, 16]
                and gamma2(p, s) == gamma2(a, s)]
        check(len(rows) == (2 if s == 0 else 1))
    c = F(sum(a), 64)
    diff = sum((j-i)*t for i, j, t in zip(a, b, u))/128
    check(c == F(7, 64) and diff == F(3, 256))
    check(diff/c == F(3, 28) and diff/c**2 == F(48, 49))
    print("Zero-shell products agree. Fourth-power slope B-A, b scaled by 32:", slope)
    print("Leading coefficients c, delta, delta/c, delta/c^2:", c, diff, diff/c, diff/c**2)
    check(F(2236, 1000)**2 < 5 < F(2237, 1000)**2)
    check(F(1415, 1000)**2 > 2)
    mean_gap = (2*F(2236, 1000)-3*F(1415, 1000))/64
    mean_b = (7+4*F(2237, 1000)+F(1415, 1000))/64
    gap = mean_gap/(1+3*mean_b)**2
    check(gap > F(1, 1000))
    p, e = F(1, 64), F(1, 10**8)
    err = max(p*p/(1-p*p), F(1, 8)*p*p/4)+4*e/(p*p)
    check(2*err < F(1, 1000))
    print("Two-shell response gap >", gap, "| one estimate error <=", err)


def switch(levels):
    masses = (2, 5, 11, 19, 37, 71)[:len(levels)+2]
    worlds = [[], []]
    for p in permutations(masses):
        odd = sum(y>x for j, x in enumerate(p) for y in p[:j]) % 2
        coef = prod(s+t for s, t in zip(levels, p[2:]))
        worlds[odd].append((coef, p[0]))
    X, Y = worlds
    def obs(W, f):
        return sorted(f(c, t) for c, t in W)
    check(sorted(X) != sorted(Y))
    check(obs(X, lambda c, t: c) == obs(Y, lambda c, t: c))
    check(obs(X, lambda c, t: t) == obs(Y, lambda c, t: t))
    for s in levels:
        f = lambda c, t: c*(s+t)
        check(obs(X, f) == obs(Y, f))
    check(obs(X, lambda c, t: c*(7+t)) != obs(Y, lambda c, t: c*(7+t)))
    print("Different assignments matching shells", levels, "| modes per side", len(X))


def infinite_alias():
    X = [(8, 1), (9, 2), (4, 4), (6, 2), (3, 3)]
    Y = [(8, 2), (9, 1), (4, 2), (6, 3), (3, 4)]
    def keys(W):
        return (sorted(c for c, t in W), sorted(t for c, t in W),
                sorted(c*t for c, t in W),
                sorted(c*k for c, t in W for k in range(1, t)))
    check(keys(X) == keys(Y) and sorted(X) != sorted(Y))
    check(sorted(c*(1+t) for c, t in X) != sorted(c*(1+t) for c, t in Y))
    print("Infinite unlabelled alias verified by exact missing prefixes:", keys(X)[-1])


def quadrature(limit, smooth, steps):
    # Shell n has multiplicity n^2, zero shell multiplicity one.
    # x = (M+c W_1)t. Simpson on [0,48]. No certified tail claim.
    rows = []
    W, U = 0., 0.
    for n in range(limit+1):
        d = max(1, n*n)
        w = (1-n/limit) if smooth else 1.
        if n:
            W += w*d*n
            U += w*d/n
        x, y, z = (sqrt(n*n+v) for v in (.25, 1., 4.))
        gap1 = 3/(z+y)-1.5/(x+y)
        gap2 = 2*(6*x/(y+z)-.75*z/(x+y))
        rows.append((d, w/32, 2*x+4*y+z, 8*x*y+2*x*z+4*y*z, 8*x*y*z, gap1, gap2))
    scale = 1 + W*7/64
    fa, diff = [], []
    for j in range(steps+1):
        coef = 1 if j in (0, steps) else (4 if j % 2 else 2)
        t = (48*j/steps)/scale
        sa, sd = 0., 0.
        for d, w, e1, e2, e3, g1, g2 in rows:
            v = t*w
            value = v*(e1+v*(e2+v*e3))
            sa += d*log1p(value)
            sd += d*log1p(v*(g1+v*g2)/(1+value))
        f = coef*exp(-t-.5*sa)
        fa.append(f)
        diff.append(-f*expm1(-.5*sd))
    ratio = fsum(diff)/fsum(fa)
    return limit**2*ratio, W/U*ratio


if __name__ == "__main__":
    exact_pair()
    switch((0, 1))
    switch((0, 1, 4))
    infinite_alias()
    print("Numerical only. profile, L, L^2 * relative contrast, W_1/W_-1 * relative contrast")
    for smooth in (False, True):
        for limit in (16, 64, 256):
            lo = quadrature(limit, smooth, 256)
            hi = quadrature(limit, smooth, 512)
            check(max(abs(x-y) for x, y in zip(hi, lo)) < .0001)
            print("linear" if smooth else "sharp ", limit, *(format(x, ".6f") for x in hi))
    print("Asymptotic targets 3/14 sharp, 5/14 linear, 3/28 calibrated.")
    print("PASS. Exact finite checks and separate floating-point illustrations.")
