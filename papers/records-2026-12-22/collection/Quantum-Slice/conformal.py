"""Exact checks for Conformal.md. Python 3.10+, standard library only."""
from collections import defaultdict
from fractions import Fraction as F
from functools import cache
from itertools import product
from math import comb


def monomials(budget, start=1):
    """Products of creation operators with total grade at most budget."""
    yield ()
    for k in range(start, budget + 1):
        for rest in monomials(budget - k, k):
            yield (k,) + rest


@cache
def mode(m, state, zero, cutoff):
    """L_m on one monomial. The rightmost oscillator acts first."""
    out = defaultdict(F)
    for k in range(-cutoff, cutoff + 1):
        if abs(m - k) > cutoff:
            continue
        basis, weight = list(state), F(1, 2)
        for j in sorted((k, m - k), reverse=True):
            if j < 0:
                basis.append(-j)
            elif j == 0:
                weight *= zero
            elif j in basis:
                weight *= j * basis.count(j)
                basis.remove(j)
            else:
                break
        else:
            if weight:
                out[tuple(sorted(basis))] += weight
    return dict(out)


def defect(m, n, state, zero, cutoff):
    """[L_m,L_n] minus its predicted operator and scalar terms."""
    diff = defaultdict(F)
    for a, b, sign in ((m, n, 1), (n, m, -1)):
        for mid, x in mode(b, state, zero, cutoff).items():
            for final, y in mode(a, mid, zero, cutoff).items():
                diff[final] += sign * x * y
    for final, x in mode(m + n, state, zero, cutoff).items():
        diff[final] -= (m - n) * x
    if m + n == 0:
        diff[state] -= F(m**3 - m, 12)
    return {key: x for key, x in diff.items() if x}


def oscillators():
    count = 0
    for m, n, state, z in product(range(-4, 5), range(-4, 5), monomials(5), (0, 2)):
        assert not defect(m, n, state, z, 13)
        count += 1
    assert defect(1, -1, (1,), 0, 1) == {(1,): -2}
    print("Oscillator commutators verified", count)
    print("Cutoff 1 defect on grade 1 for [L_1,L_-1] = -2")
    print("Vacuum central coefficients m=1..6",
          *[F(sum(k * (m - k) for k in range(1, m)), 2) for m in range(1, 7)])


# Exact integration on u = a cos(nx). For each sign put b = sign*a.
# A key (j,k) denotes p^j sin(nx)^k with p = 1 + b cos(nx).
a, r, n = F(3, 5), F(4, 5), 2


def term(j, k=0):
    return {(j, k): F(1)}


def add(*weighted):
    result = defaultdict(F)
    for factor, poly in weighted:
        for key, value in poly.items():
            result[key] += factor * value
    return {key: val for key, val in result.items() if val}


def mul(*polys):
    out = term(0)
    for poly in polys:
        tmp = defaultdict(F)
        for (j, k), v in out.items():
            for (l, h), w in poly.items():
                tmp[j + l, k + h] += v * w
        out = tmp
    return out


@cache
def moment(j):
    """Mean of p^j. Negative powers follow by integrating D(sin(nx) p^-k)."""
    if j >= 0:
        return sum(comb(j, 2*i) * comb(2*i, i) * (a/2)**(2*i)
                   for i in range(j//2 + 1))
    if j == -1:
        return 1/r
    k = -j - 1
    return ((2*k - 1)*moment(-k) - (k - 1)*moment(1-k)) / (k*r*r)


@cache
def monomial_mean(j, k):
    if k % 2:
        return F(0)
    if k == 0:
        return moment(j)
    return (monomial_mean(j, k-2)
            - (monomial_mean(j+2, k-2) - 2*monomial_mean(j+1, k-2)
               + monomial_mean(j, k-2)) / (a*a))


def mean(poly):
    return sum((v * monomial_mean(*key) for key, v in poly.items()), F(0))


def sector(s):
    b = s*a
    one, p, q, sine = term(0), term(1), term(-1), term(0, 1)
    cosine = add((1/b, p), (-1/b, one))

    def D(poly):
        terms = []
        for (j, k), v in poly.items():
            terms.append((-n*b*j*v, term(j-1, k+1)))
            if k:
                terms.extend([(n*k*v/b, term(j+1, k-1)), (-n*k*v/b, term(j, k-1))])
        return add(*terms)

    def curvature(f, g):
        w = mul(q, g)
        return s * mean(mul(q, f, add((1, D(D(D(w)))), (1, D(w))))) / 12

    # Differentiate the one-form density directly at fixed test function.
    density = add((1, one), (-1, q), (1, mul(term(-2), D(D(p)))),
                  (-1, mul(term(-3), D(p), D(p))))

    def variation(f, g):
        linearized = add((1, mul(term(-2), D(f))), (1, mul(term(-2), D(D(D(f))))),
                         (-2, mul(term(-3), D(D(p)), D(f))),
                         (-2, mul(term(-3), D(p), D(D(f)))),
                         (3, mul(term(-4), D(p), D(p), D(f))))
        return s * mean(mul(g, linearized)) / 24

    ramp = add((F(1, n), sine))
    probe = mul(ramp, cosine)
    u = add((a, cosine))
    tests = (one, ramp, probe, u, mul(sine, sine, sine), mul(cosine, cosine))
    for f, g in product(tests, repeat=2):
        assert curvature(f, g) + variation(f, g) - variation(g, f) == 0
    return curvature(ramp, one), curvature(probe, u), mean(density)/24


def graph():
    assert r*r == 1 - a*a
    time, shift, phase = map(sum, zip(sector(1), sector(-1)))
    assert time == -a * (n*n*(1 + a*a/2) - r*r) / (12*r**5) == F(-1275, 2048)
    assert shift == F(-12725, 18432)
    assert phase == (1 - 1/r + n*n*a*a/(2*r**3))/12 == F(37, 384)
    print("Graph T = t + (3/10) sin(2x)")
    print("Bare K(sin(2x)/2, 1) =", time)
    print("Bare K(sin(4x)/4, T') =", shift)
    print("Bare phase, ramp first minus wait first, unit wait =", phase)
    print("Corrected K = 0 for 36 ordered pairs in each sector")


def fifth_order():
    """Residual fifth-order scalar law on a spacelike two-mode rectangle."""
    side = F(1, 4)

    def coefficient(x, y, mode):
        # T = t+x cos(theta)+y cos(2 theta). Keep zero total frequency.
        # The ten derivatives in either product give i**10 = -1.
        t = {1: x/2, -1: x/2, 2: y/2, -2: y/2}
        total = F(0)
        for j, k, l in product(t, repeat=3):
            m = -(j+k+l)
            if abs(m) == mode:
                # The factor 2 in V cancels 1/2 from the test cosine.
                total -= t[j]*t[k]*t[l]*m*(j**3*k**3*l**3 + j**2*k**3*l**4)
        expected = -x**3/2 - 64*x*y*y if mode == 1 else -512*y**3 - 16*x*x*y
        assert total == expected
        return total

    def leg(mode, other):
        # Simpson's rule is exact for these cubics.
        def at(t):
            return coefficient(t, other, 1) if mode == 1 else coefficient(other, t, 2)
        return side * (at(F(0)) + 4*at(side/2) + at(side)) / 6

    path12 = leg(1, F(0)) + leg(2, side)
    path21 = leg(2, F(0)) + leg(1, side)
    assert path12 - path21 == F(3, 32)
    print("Fifth-order phase, a then c relative to c then a =", path21-path12)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    oscillators()
    graph()
    fifth_order()
