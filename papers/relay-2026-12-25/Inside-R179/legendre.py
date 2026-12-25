"""Finite checks for Legendre.md, in exact rational arithmetic.

Coefficients are model inputs. The script exercises the analytic inequalities,
without claiming that sampling establishes the continuum results.
"""
from fractions import Fraction as F
from math import prod
from random import Random


def stationary_samples():
    rng = Random(179)
    count, unique, nonconvex = 1024, 0, 0
    for run in range(count):
        n = 1 + run % 4
        M = F(rng.randint(1, 15), rng.randint(1, 5))
        v = F(rng.randint(-16, 16), rng.randint(1, 12))
        # Choose exact square couplings so S is rational.
        roots = [F(rng.randint(0, 6), rng.randint(1, 5)) for i in range(n)]
        b = [t*t for t in roots]
        P = [F(rng.randint(-20, 20), rng.randint(1, 9)) for i in range(n)]
        B = sum(c*q*q for c, q in zip(b, P))
        S = sum(t*q*q for t, q in zip(roots, P))
        L2 = F(27, 256)*S*S

        def g(x):
            return sum(q*q/(2*(1+c*x*x)) for c, q in zip(b, P))

        def gp(x):
            return -x*sum(c*q*q/(1+c*x*x)**2 for c, q in zip(b, P))

        w = [q/(1+c*v*v) for c, q in zip(b, P)]
        p = v*(M+sum(c*r*r for c, r in zip(b, w)))
        assert p == M*v-gp(v)
        J = p*v-M*v*v/2+g(v)
        E = M*v*v/2+sum((1+3*c*v*v)*r*r/2 for c, r in zip(b, w))
        assert J == E and E >= 0
        schur = M+sum(c*r*r-(2*c*v*r)**2/(1+c*v*v) for c, r in zip(b, w))
        deriv = M+sum(c*q*q*(1-3*c*v*v)/(1+c*v*v)**3 for c, q in zip(b, P))
        assert schur == deriv and M-B/4 <= deriv <= M+B
        if deriv < 0:
            nonconvex += 1
        x = max(b)*v*v
        assert 4*(1-3*x)+(1+x)**3 == (x-1)**2*(x+5)
        assert 16*x**3-4*(3*x-1)**2 == 4*(x-1)**2*(4*x-1)
        v0 = p/M
        assert abs(v) <= abs(v0)
        if v:
            assert deriv/M >= 1+(abs(v0/v)-1)*(1-3*x)/(1+x)
        K0 = p*p/(2*M)+g(v0)
        assert gp(v)**2 <= L2 and gp(v0)**2 <= L2
        assert abs(J-K0) <= L2/(2*M)
        if B >= 4*M:
            assert L2/M <= F(27, 1024)*B*S*S/(M*M)
        if B < 4*M or max(b)*v0*v0 < 4:
            unique += 1
            assert deriv > 0
            assert 0 <= J-K0 <= min(g(0)-g(v0), L2/(2*M))
            assert J-K0 >= gp(v0)**2/(2*(M+B))
            if B < 4*M:
                assert J-K0 <= gp(v0)**2/(2*(M-B/4))
            assert abs(J-K0-gp(v0)**2/(2*M)) <= B*L2/(2*M*M)
            assert 0 <= J-g(0)-p*p/(2*(M+B)) <= max(b)*p**4/(8*M**3)
    assert nonconvex > 0 and unique > 0
    print("Stationary momentum, Hessian, energy and absolute error checks:", count)
    print("Negative Schur complements in sample:", nonconvex)
    print("Certified unique sample roots passing all stronger inequalities:", unique)


def branches():
    # Equal-height stationary pair and its quartic normal form.
    for y in (F(1), F(2), F(5, 2), F(10, 3), F(-5, 2)):
        for j in range(-16, 17):
            x = F(j, 4)
            J = y*x-x*x/2+y*y/(2*(1+x*x))
            assert J == (y*y+1)/2 - (x*x-y*x+1)**2/(2*(1+x*x))
    for v, w in ((F(1, 2), F(2)), (F(2), F(1, 2))):
        assert v*(1+w*w) == w*(1+v*v) == F(5, 2)
        assert (v*v+w*w+3*v*v*w*w)/2 == F(29, 8)
        assert 1+F(25, 4)*(1-3*v*v)/(1+v*v)**3 > 0
    assert 1+F(4)*(1-3)/(1+1)**3 == 0
    assert 1+F(100)*(1-3)/(1+1)**3 == -24
    assert F(101, 2) < F(26**2, 2)+F(100, 2*(1+26**2))
    print("Equal maxima at (v,w) = (1/2,2),(2,1/2) with p=P=5/2, energy 29/8")
    # Approach the sharp quartic constant from below with b=3, P=1, v0=1/3.
    M = 10**6
    v0 = F(1, 3)
    g = lambda x: 1/(2*(1+3*x*x))
    d = -F(9, 16*M)
    trial = g(v0+d)-g(v0)-M*d*d/2
    upper = F(27*3, 512*M)
    assert F(99999, 100000)*upper < trial <= upper
    print("Sharp quartic coefficient: trial attains > 99.999 percent of bound")


def vacuum_mass():
    # Exact LDL elimination from the highest retained even level down.
    L = 128
    z, residual2 = F(0), F(1)
    for j in range(L, -1, -1):
        diagonal = 1+F(3*(4*j+1), 2)
        coupling2 = F(9*(2*j+1)*(2*j+2), 4)
        pivot = diagonal-coupling2*z
        assert pivot > 0
        z = 1/pivot
        residual2 *= coupling2*z*z
    assert 0 < residual2 < F(445, 10**12)
    assert F(5915700706, 10**10) < z < z+residual2 < F(5915700712, 10**10)
    assert F(2, 5) < z < z+residual2 < 1
    assert 1-F(3, 2) == -F(1, 2)
    print("Vacuum M=hbar=k=1, b=3: 0.5915700706 < inverse effective mass < 0.5915700712")
    print("129 even levels, residual squared < 4.45e-10; approximate curvature -1/2")


def support_certificate():
    # Exercise the logarithmic-derivative certificate on distinct poles.
    reference = (F(1, 3), F(1), F(7, 3))
    nodes = tuple(F(i, 4) for i in range(1, 2*len(reference)+2))

    def numerator(x):
        return prod((x-a)**2 for a in reference)

    def direct(x):
        return numerator(x)/prod(x+t for t in nodes)

    c = [numerator(-s)/prod(t-s for t in nodes if t != s) for s in nodes]
    for x in reference+(F(1, 2), F(2), F(11, 3)):
        assert direct(x) == sum(a/(x+s) for a, s in zip(c, nodes))
        assert (direct(x) == 0) == (x in reference)
    changes = {reference[0]: -3, reference[1]: 1, reference[2]: -2, F(1, 2): 7}
    log_derivative = [sum(n/(x+t) for x, n in changes.items()) for t in nodes]
    assert sum(a*h for a, h in zip(c, log_derivative)) == 7*direct(F(1, 2)) > 0
    print("Three reference locations, seven derivative probes: extra-support witness positive")


if __name__ == "__main__":
    stationary_samples()
    branches()
    vacuum_mass()
    support_certificate()
