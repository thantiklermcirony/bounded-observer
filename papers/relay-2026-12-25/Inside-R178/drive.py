"""Exact finite checks for Drive.md, using only Python standard library."""
from fractions import Fraction as F
from math import factorial, isqrt


def roots(x):
    """Outward rational square-root interval."""
    x, d = F(x), 10**16
    n = isqrt(x.numerator*d*d // x.denominator)
    return F(n, d), F(n+1, d)


def up(x):
    return roots(x)[1]


def down(x):
    return roots(x)[0]


def pi_bounds():
    # Machin identity. The two tangent doublings give 5/12 then 120/119.
    assert (F(120, 119)-F(1, 239))/(1+F(120, 119*239)) == 1

    def atan(q):
        tiny = sum((-1)**n * F(1, (2*n+1)*q**(2*n+1)) for n in range(14))
        return tiny, tiny+F(1, 29*q**29)

    a, b = atan(5)
    c, d = atan(239)
    lo, hi = 16*a-4*d, 16*b-4*c
    assert F(3141592, 10**6) < lo < hi < F(3141593, 10**6)
    return F(3141592, 10**6), F(3141593, 10**6)


def small_packet():
    # Polynomial packet (1-x^2)^3 on [-1,1] for an exact cell check.
    f = [1, 0, -3, 0, 3, 0, -1]

    def derivative(p):
        return [i*c for i, c in enumerate(p)][1:]

    def square_norm(p):
        return sum(F(2*c*d, i+j+1) for i, c in enumerate(p)
                   for j, d in enumerate(p) if (i+j) % 2 == 0)

    def cell(p, j, a):
        # Unscaled cell integral. The inner product contributes 1/a.
        l, r = max(-1, (j-F(1, 2))*a), min(1, (j+F(1, 2))*a)
        if l >= r:
            return F(0)
        return sum(F(c, i+1)*(r**(i+1)-l**(i+1)) for i, c in enumerate(p))

    df = derivative(f)
    for n in (4, 8, 16):
        a = F(1, n)
        js = range(-n-2, n+3)
        norm2 = sum(cell(f, j, a)**2/a for j in js)
        err2 = sum(((cell(f, j+1, a)-cell(f, j-1, a))/(2*a)-cell(df, j, a))**2/a
                   for j in js)
        assert 0 <= square_norm(f)-norm2 <= a*a*square_norm(df)
        assert 0 < err2 <= a*a*square_norm(derivative(df))/4
    print("Cell projection and centered derivative bounds: 3 exact polynomial tests")


def main():
    small_packet()
    pi0, pi = pi_bounds()
    a, sigma = F(1, 10**12), F(1, 10**4)
    s, h = F(1, 36), F(1)
    tau0, tau1 = 2*pi0, 2*pi
    u0, u1 = pi0*down(5)/4, pi*up(5)/4
    R0, R1 = 2+tau0+u0, 2+tau1+u1
    w = sigma+a
    assert 10 < R0 <= R1 < F(101, 10)
    assert R1+F(1, 2) < 11 and 11+w+a < 13
    # The two programmed intervals of centers with c=h each have two edges.
    # Check endpoints using outward enclosures. The last switch precedes
    # the whole read window, even including cell and packet widths.
    for onset0, onset1 in ((F(1), F(1)), (1+u0, 1+u1)):
        assert onset0 > w
        assert onset1+tau1+w < R0-F(1, 2)
        assert onset1+w < onset0+tau0-w
        assert onset0-a > 0 and onset1+tau1+a < 11
    assert tau1+(11-tau0)/6 < 16
    # Sum of high and baseline dwell readings commutes for either order.
    for t, u in ((tau0, u0), (tau1, u1)):
        assert F(1, 6)+t+(u+1)/6 == (1+u)/6+t+F(1, 6)
    print("Nominal finish in (10,10.1); both switch pairs clear width-one read window")

    nu_max = 0
    switch = 0
    for hypothesis in ((3,), (9, F(3, 7))):
        cost = 0
        for b in hypothesis:
            ms, mh = 1+b*s, 1+b*h
            ratio = mh/ms
            assert 1 <= ratio <= 8
            cost += up(3)*up(1/ms)*(ratio-1)/4
            nu_max = max(nu_max, (ratio-1)**2/(4*ratio))
        switch = max(switch, cost)
    assert switch < F(29, 10)
    assert nu_max == F(49, 32)
    clock = F(5, 6)*15*pi/8
    assert clock < F(491, 100)
    duration = 4*w
    switch_error = duration*(F(29, 10)+F(491, 100))
    assert switch_error < F(313, 100000)
    print("Switching: oscillator < 2.9, clock < 4.91, integrated error < 0.00313")

    L = 256
    q = nu_max/(1+nu_max)
    assert q == F(49, 81)
    # Even tail amplitude exactly bounded by (7/9)^129, not q^129.
    m = L//2+1
    amp = F(7, 9)**m
    assert amp*amp == q**129
    projected = 11*2*up((L+2)*(L+1))/4*amp
    omitted = up(2/(1-q))*amp
    assert F(117, 10**13) < projected < F(118, 10**13)
    assert F(187, 10**16) < omitted < F(188, 10**16)
    print("Number cutoff 256: projected residual < 1.18e-11, omitted norm < 1.88e-14")

    normalization = 2*a*pi/(down(3)*sigma)
    transport = 11*a*pi*pi/(2*down(3)*sigma**2)
    assert normalization < F(364, 10**10)
    assert transport < F(314, 100000)
    eps = F(63, 10000)
    assert normalization+transport+switch_error+projected+omitted < eps
    assert 2*eps == F(126, 10000)
    print("Each branch: norm error < 0.0063, direct visibility error < 0.0126")

    # The b=9 sine lies between sin(pi/2) and sin(3 pi/4) in angle.
    assert F(1, 2) < 2/up(10) <= 2/down(10) < F(3, 4)
    nu_floor = nu_max/2
    assert nu_floor == F(49, 64)
    amp_floor = down(1-1/down(1+nu_floor))
    assert (4/up(5))*(amp_floor-eps)**2 - eps**2 > F(41, 100)
    assert (L+6)*eps**2 < F(11, 1000)
    assert 2*L+1+15*pi/8 < 520
    assert 15/a + 1 == 15_000_000_000_001
    print("Kinetic energy: two-field debit > 0.41; one-field absolute change < 0.011")
    print("Track sites 15000000000001; nonnegative spectrum below 2000000000520")

    inner = F(4, 5)-2*w
    assert F(2, 5)+w < F(1, 2)
    accepted = inner*(1-eps**2)
    err = (inner*(2*eps+eps**2)+16*w*eps+22*eps**2)/accepted
    assert accepted/11 > F(72, 1000) and err < F(14, 1000)
    print("Coarse read: acceptance > 0.072; conditional error < 0.014")
    n, needed = 18_000, 900
    assert F(needed, 3)-n*F(72, 1000)*F(5, 18) == -60

    def exp_neg_upper(x):
        return 1/sum(x**k/factorial(k) for k in range(32))

    assert 4*exp_neg_upper(F(9, 2))+2*exp_neg_upper(F(60)) < F(45, 1000)
    err_total = F(14, 1000)+up(2)/10
    assert up(32)/9+err_total < F(81, 100) < 1-err_total
    print("18000 attempts per quadrature: failure bound < 0.045 at threshold 0.81")
    print("Finite arithmetic checks only. Propagation and comparison are proved in Drive.md.")


if __name__ == "__main__":
    main()
