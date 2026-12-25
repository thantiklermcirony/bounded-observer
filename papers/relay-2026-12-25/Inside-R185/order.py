"""Exact rational certificates for Order.md. Display floats are not used in tests."""
from fractions import Fraction as F
from math import factorial

LAM = 165325


def atan_interval(z, terms=16):
    a = sum((-1)**j * z**(2*j+1) / (2*j+1) for j in range(terms))
    b = a + (-1)**terms * z**(2*terms+1) / (2*terms+1)
    return min(a, b), max(a, b)


a, b = atan_interval(F(1, 5))
c, d = atan_interval(F(1, 239))
PI_LO, PI_HI = 16*a-4*d, 16*b-4*c
assert F(314, 100) < PI_LO < PI_HI < F(16, 5)


def log2_interval(terms=34):
    z = F(1, 3)
    a = 2 * sum(z**(2*j+1) / (2*j+1) for j in range(terms))
    return a, a + 2*z**(2*terms+1) / ((2*terms+1)*(1-z*z))


def phase_interval(A, B, C, terms=36):
    # q/25=1+y, polynomial in 1/a with |y|<1/3 on [1,2].
    assert min(A, B, C) > 0
    assert F(50, 3) < A+B/2+C/4 < A+B+C < F(100, 3)
    y = [A/25-1, B/25, C/25]
    p, coeff = [F(1)], F(1)
    l_part, exact = F(0), F(0)
    for j in range(terms):
        # Integrate the current power of y. Keep the log(2) term separate.
        exact += coeff * (p[0] + sum(p[r]*(1-F(1, 2**(r-1)))/(r-1)
                                     for r in range(2, len(p))))
        if j:
            l_part += coeff*p[1]
        out = [F(0)]*(len(p)+2)
        for i, v in enumerate(p):
            for k, w in enumerate(y):
                out[i+k] += v*w
        p = out
        coeff *= (F(1, 2)-j)/(j+1)
    ends = [5*LAM*(exact+l_part*t) for t in log2_interval()]
    err = 5*LAM*F(1, 3)**terms / F(2, 3)
    return min(ends)-err, max(ends)+err


def common_boundary():
    phases, endpoints = [], set()
    b0, b1, D = F(0), F(0), F(0)
    for ell in range(3):
        A = 2*F(16561, 4176) + ell
        B = 2*F(159049, 29928) + 6 - 3*ell
        C = 2*F(1531441, 727272) + 2*ell
        left, right = A+B+C, A+B/2+C/4
        endpoints.add((left, right))
        assert left > 28 and right > 17 and min(A, B, C) > 0
        d0, d1 = B+2*C, B/4+C/4  # |q'(1)| and |q'(2)|
        b0 = max(b0, d0/(4*LAM*28*5))
        b1 = max(b1, d1/(4*LAM*17*4))
        D = max(D, (d0-d1)/(4*LAM*17*4))
        phases.append(phase_interval(A, B, C))
    assert len(endpoints) == 1
    print("Return two-qubit benchmark, common q(1), q(2)", float(left), float(right))
    lo = 2*phases[1][0] - phases[0][1] - phases[2][1] - PI_HI
    hi = 2*phases[1][1] - phases[0][0] - phases[2][0] - PI_LO
    assert -F(6, 10**6) < lo <= hi < 0
    print("Delta - pi, lower and upper rounded for display", float(lo), float(hi))
    l_lo = phases[1][0] - phases[0][1] + 448*PI_LO
    l_hi = phases[1][1] - phases[0][0] + 448*PI_HI
    assert 0 < l_lo < l_hi < F(282, 1000)
    win = 1 - (l_hi-lo)**2/4 - F(2, 10**6)
    assert win > F(98, 100)
    print("common lower bound for the trusted win rate", float(win))
    print("uniform |b0|, |b1|, flat D bounds", float(b0), float(b1), float(D))
    for cmax, cap in [(F(0), F(5, 10**7)), (F(1, 4), F(6, 10**7))]:
        Dc = D + cmax/(8*LAM)
        assert Dc < 1
        M = (1+b0)/(1-Dc)
        eps = (b0 + (Dc+b1)*M)/2
        polar = 2*(b0+Dc*M)
        assert eps < cap and polar < F(2, 10**6)
        gap = F(3, 10**6) + eps + eps**2
        assert gap**2 < F(14, 10**12)
        if cmax == 0:
            assert gap**2 < F(13, 10**12)
            assert polar < F(16, 10**7)
        print("max |c|", cmax, "epsilon", float(eps), "reflected probability",
              float(eps**2), "polar norm error", float(polar))
        print("Bell infidelity upper bounds, transmission and polar",
              float(gap**2), float((F(3, 10**6)+polar)**2))


def slow_region():
    # e=sum 1/j!, using a geometric bound on the tail.
    e_lo = sum(F(1, factorial(j)) for j in range(9))
    e_hi = e_lo + F(1, factorial(9))*F(10, 9)
    k = F(1, 10**10)
    eta = F(1, 1000)
    assert k * e_hi**16 < eta
    assert F(1, 4) - F(1, 8) - eta**2 > F(1, 9)
    assert F(1, 4) - F(1, 16) == F(3, 16)
    L3 = 5*PI_LO/3
    sinh_lo = sum(L3**(2*j+1)/factorial(2*j+1) for j in range(9))
    assert sinh_lo > 90
    tmax = F(8, 3)/sinh_lo
    assert tmax < F(3, 100)
    conditional_zero = 1/(1+3*tmax**2)
    conditional_end = (1+3*tmax)**2/4
    assert conditional_zero > F(997, 1000)
    assert conditional_end < F(3, 10)
    # Polar phase bounds from sqrt(3)/4*coth(5) < 0.44 and t<2/3.
    assert F(434, 1000)**2 > F(3, 16)
    assert F(434, 1000)*(1+2/(e_lo**10-1)) < F(44, 100)
    assert F(56, 100)**2 > F(4, 13) and F(83, 100)**2 < F(9, 13)
    polar_end = (F(212, 100)**2+F(1171, 1000)**2)/16
    assert polar_end < F(37, 100)
    # sqrt(2) in (1.414,1.415), angles in the required quadrants.
    rlo, rhi = F(1414, 1000), F(1415, 1000)
    assert rlo**2 < 2 < rhi**2
    assert F(3, 2) < 5*rlo/4 < 5*rhi/4 < 2
    assert F(1, 2) < 5*(rlo-1)/4 < 5*(rhi-1)/4 < 1
    reduced_end = (6+2*rlo)/16 - eta
    assert reduced_end > F(55, 100)
    print("Slow region, |t| upper bound on both positive channels", float(tmax))
    print("K=0 fraction lower bound, transmitted", float(conditional_zero))
    print("endpoint probability bounds, reduced lower / transmitted upper / polar upper")
    print(float(reduced_end), float(conditional_end), float(polar_end))


if __name__ == "__main__":
    common_boundary()
    slow_region()
    print("All rational inequalities passed.")
