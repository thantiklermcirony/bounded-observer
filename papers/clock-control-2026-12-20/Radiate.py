"""Radiation from finite switches. Standard library only, run with assertions."""
from fractions import Fraction as F
from itertools import product
from math import comb, factorial, isqrt

Z = F(0)
one = [F(1)]


# Ordinary polynomials with rational coefficients in ascending order.
def add(*ps):
    out = [Z]*max(map(len, ps))
    for p in ps:
        for i, a in enumerate(p):
            out[i] += a
    return out


def scale(p, a):
    return [a*b for b in p]


def mul(*ps):
    out = one
    for p in ps:
        out = add(*([Z]*j + scale(out, a) for j, a in enumerate(p)))
    return out


def power(p, n):
    return mul(*([p]*n))


def deriv(p, n=1):
    for _ in range(n):
        p = [i*a for i, a in enumerate(p) if i]
    return p


def moment(p, j=0):
    return sum(a/(i+1+j) for i, a in enumerate(p))


def coeff(j, p):
    m = j+p
    return (factorial(m)//factorial(j)*comb(2*m, m))**2*(2*m+1)


def extremal(j, p):
    m = j+p
    poly = [Z]*m + power([F(1), F(-1)], m)
    factor = F((-1)**j*factorial(2*m+1), factorial(j)*factorial(m)**2)
    return scale(deriv(poly, j), factor)


def piJ(h):
    # Zero extension from [0,1]. Integrate the squared divided difference.
    assert h[0] == sum(h) == 0
    dd = [(i, k-1-i, a) for k, a in enumerate(h) for i in range(k)]
    inner = sum(a*b/((i+r+1)*(j+s+1))
                for i, j, a in dd for r, s, b in dd)
    edges = harmonic = Z
    for i, a in enumerate(mul(h, h)):
        if i:
            harmonic += F(1, i)
            edges += a*(F(1, i)-harmonic)
    return inner/2 + edges


def lower_num(j):
    m = j+2
    return 2**(4*m+3)*(m+1)*(m*(m-1))**2


def variations():
    tc, uc = one, one
    tn, un = [Z, F(1)], [Z, F(2)]
    for k in range(8):
        assert deriv(tn) == scale(uc, k+1)
        assert uc[-1] == 2**k
        tc, tn = tn, add([Z]+scale(tn, 2), scale(tc, -1))
        uc, un = un, add([Z]+scale(un, 2), scale(uc, -1))
    for j in range(6):
        p = extremal(j, 3)
        assert [moment(p, k) for k in range(j+1)] == [Z]*j+[F(1)]
        for k in range(3):
            assert deriv(p, k)[0] == sum(deriv(p, k)) == 0
        r = deriv(p, 3)
        extra = deriv(extremal(j+1, 3), 3)
        assert moment(mul(r, r)) == coeff(j, 3)
        assert moment(mul(r, extra)) == 0
        assert piJ(deriv(p, 2)) > lower_num(j)
    assert [coeff(j, 3) for j in range(3)] == [100800, 25401600, 2514758400]
    assert lower_num(0) == 24576
    print("Orders 0 through 5. Jerk extrema and fractional bounds on polynomial pulses.")
    print("First three energy coefficients", *(coeff(j, 3) for j in range(3)))
    print("First three number coefficients times pi", *(lower_num(j) for j in range(3)))


def projector_checks():
    def transpose(A):
        return list(zip(*A))
    def sandwich(R, A):
        return [[sum(v[i]*w[j]*A[i][j] for i, j in pairs)
                 for v in R] for w in R]
    pairs = list(product(range(3), repeat=2))
    unit = set()
    for a in product(range(-4, 5), repeat=3):
        d2 = sum(v*v for v in a)
        d = isqrt(d2)
        if d and d*d == d2:
            unit.add(tuple(F(v, d) for v in a))
    for n in unit:
        x, y, z = n
        C = [(Z, -z, y), (z, Z, -x), (-y, x, Z)]
        P = [[(i == j)-n[i]*n[j] for j in range(3)] for i in range(3)]
        def tt(A):
            B = sandwich(P, A)
            tr = sum(B[k][k] for k in range(3))
            return [B[i][j]-P[i][j]*tr/2 for i, j in pairs]
        for a, b in pairs:
            if a > b:
                continue
            A = [[F((i, j) in ((a, b), (b, a))) for i in range(3)]
                 for j in range(3)]
            J = sandwich(C, A)
            assert tt(J) == scale(tt(A), -1)
            for row in transpose(J):
                assert sum(v*w for v, w in zip(n, row)) == 0
    print(6*len(unit), "null-direction stress comparisons. All TT contrasts cancel.")


def root_bound():
    def test(x):
        # Sine and cosine through degree 47, with integral Taylor remainder.
        total = sum((-1)**j*x**(2*j+1)*(F(1, factorial(2*j+1))
                                        -F(1, factorial(2*j))) for j in range(24))
        err = (1+x)*x**48/factorial(48)
        assert abs(total) > err
        return total > 0
    lo, hi = F("4.49340945790906"), F("4.49340945790907")
    assert test(lo) and not test(hi)
    def log_bounds(x):
        z = (x-1)/(x+1)
        assert 0 < z < 1
        a = sum(2*z**j/j for j in range(1, 41, 2))
        return a, a+2*z**41/(41*(1-z*z))
    a, b = log_bounds(F(2))
    r, s = log_bounds(F(625, 396))
    left, right = lo*(4*a+r)/2, hi*(4*b+s)/2
    assert right-left < F(1, 10**12)
    assert F("7.2544436747375") < left < right < F("7.2544436747385")
    print("beta ~ %.12f. At 1%% error, mean energy coefficient ~ %.12f" %
          (float(2*lo), float(left)))
    return 2*lo

def axis(beta):
    tau, T, a = F(1, 2), F(1, 4), F(1, 8)
    q = power([Z, F(2), F(-4)], 2)
    h = deriv(q)
    area = 4*a*a*moment([Z, Z, F(1), F(-2), F(1)])*tau
    norm2 = area**2*F(2, 3)
    assert area == F(1, 960) and norm2 == F(1, 1382400)
    assert tau+2*T == 1
    floor = coeff(0, 3)*norm2/5
    assert floor == F(7, 480)

    # Correlation C(s) = integral h(t)h(t+s), 0 <= s <= tau.
    def C(s):
        stop = add([tau], scale(s, -1))
        terms = []
        for i, x in enumerate(h):
            for j, y in enumerate(h):
                for k in range(j+1):
                    u = mul(power(s, j-k), power(stop, i+k+1))
                    terms.append(scale(u, x*y*comb(j, k)/(i+k+1)))
        return add(*terms)
    C0 = C([Z])[0]
    assert C0 == F(2, 105)/tau and C([2*T]) == [Z]
    W = add([4*C0], scale(C([T, a]), -4), scale(C([T, -a]), -4),
            scale(C([Z, 2*a]), 2))
    poly = scale(mul(W, power([F(1), Z, F(-1)], 2)), F(1, 4))
    # Expand (1-mu^2/4)^-2. Positive integrand, W <= 16 C0.
    n = 36
    lo = sum(F(i+1, 4**i)*moment(poly, 2*i) for i in range(n))
    hi = lo + 4*C0*F(12*n+16, 9*4**n)
    assert hi-lo < F(1, 10**19) and lo > floor
    assert F("0.045425622652455") < lo < hi < F("0.045425622652465")
    nmin_pi = lower_num(0)*norm2/5
    assert nmin_pi == F(4, 1125) and nmin_pi*beta < 3*hi
    assert hi/beta < F("0.005054695")
    print("Axis pulse, dimensionless c=1 units. Energy/G >= %s." % floor)
    print("Direct retarded integral, energy/G ~ %.14f." % float(lo))
    print("Number times hbar/G >= (%s)/pi and <= 0.005054695." % nmin_pi)


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions.")
    variations()
    projector_checks()
    axis(root_bound())
