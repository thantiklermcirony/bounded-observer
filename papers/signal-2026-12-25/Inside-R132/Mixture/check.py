"""Exact identities and separate floating-point checks for R132 Mixture.
Python 3.10+, standard library only. Run without -O.
"""
from fractions import Fraction as Q
from itertools import product
from math import atan, fsum, pi, prod

if not __debug__:
    raise RuntimeError("Assertions are needed. Run without -O.")


def beta_moment(a, b, k):
    return prod(((a+j)/(a+b+j) for j in range(k)), start=Q(1))


def mixed():
    # Third-degree mixed moments and beyond for two non-collinear gain vectors.
    gains = [(Q(1), Q(4)), (Q(3), Q(1))]
    num = 0
    for r, s in [(Q(1, 2), Q(1)), (Q(7, 5), Q(17, 9))]:
        for i, j in product(range(10), repeat=2):
            k = i+j
            moment = sum(x**i * y**j for x, y in gains) / 2
            rising = lambda t: prod(t+l for l in range(k))
            assert rising(s)*beta_moment(r, s-r, k)*moment == rising(r)*moment
            num += 1
    print("Common scale, exact mixed derivative matches:", num)


def two_biases():
    # r=1/2, s=1, kappa=1/3. Check the integrand change and sixth powers.
    count = 0
    for i, q, p, t in product(range(21), [0, 15, 3], range(7), range(9)):
        u, alpha = Q(i, 20), Q(1, 15)
        h = Q(2*p+7*t, 3)
        d = u + alpha*(1-u)
        assert 1 <= 1/d <= 15
        assert d*(1/d+q+u*h/d) == u*(1+q+h)+(1-u)*(1+alpha*q)
        target6 = 1 / ((1+q)*(1+q+h)**2)
        rival6 = 1 / ((1+alpha*q)**4*(1+q+h)**2)
        if q == 3:
            assert rival6 > target6
        else:
            assert rival6 == target6
        count += 1
    print("Physical scaling and sixth powers at q=0,15 and held-out q=3:", count)
    print("Min required mass for target (1+t+q)^(-1/2), q=0,3")
    for j in [1, 2, 10, 1000]:
        # (Q^-1-P^-1) = sqrt(j^2+3)-j; enforce lower bound 2*j.
        assert (j+Q(3, 2*j))**2 > j*j+3
        print(" t=%d, mass > %d" % (j*j-1, 2*j))


def setup(z, u):
    # Floor L=1-u^2. For even N the formula ignores the floor.
    odd = len(z) % 2
    b = prod((v-u)/(v+u) for v in z)
    c = u*(1-b)/(1+b) if odd else Q(0)
    coeff = []
    for v in z:
        ci = v*v*prod((v+w)/(v-w) for w in z if w != v)
        if odd:
            ci *= (v-c)**2 / (v*v-u*u)
        coeff.append(ci)
    return c, coeff


def exact_certificate(z, u):
    n = len(z)
    odd = n % 2
    c, coeff = setup(z, u)
    assert sum(ci/v for v, ci in zip(z, coeff)) == sum(z)-c
    for v in z:
        den = prod(v+w for w in z)*(v-c)**odd
        num = prod(v-w for w in z)*(v+c)**odd
        assert den > 0 and (den-num)/(v*(den+num)) == 1/v
    # Identity after clearing denominators has degree <=2*(n+1) in h.
    # Verify at 2*n+3 distinct rationals where no denominator vanishes.
    for k in range(2*n+3):
        h = max(z)+1+k
        x = 1-h*h
        den = prod(h+w for w in z)*(h-c)**odd
        num = prod(h-w for w in z)*(h+c)**odd
        poly = ((den+num)/2)**2
        rhs = poly/((x-1+u*u)**odd*prod(x+v*v-1 for v in z))
        lhs = 1-sum(ci/(x+v*v-1) for ci, v in zip(coeff, z))
        assert lhs == rhs
    return coeff


def atoms(z, u):
    """Floating-point evaluation only. Assumes u<1."""
    n = len(z)
    odd = n % 2
    c, _ = setup(z, u)
    u = float(u)
    c = float(c)
    z = list(map(float, z))
    result = []
    if odd:
        mass = (1/fsum(1/v for v in z) if not u else
                2/(fsum(v/(v*v-u*u) for v in z)+c/(u*u-c*c)))
        result.append((1-u*u, mass))
    for k in range(1, n//2+1):
        lo, hi = 0.0, 2*sum(z)
        for _ in range(80):
            w = (lo+hi)/2
            angle = fsum(atan(v/w) for v in z)-atan(c/w)
            if angle > (k-0.5)*pi:
                lo = w
            else:
                hi = w
        mass = 2/(fsum(v/(v*v+w*w) for v in z)-c/(c*c+w*w))
        result.append((1+w*w, mass))
    assert all(x >= 1-u*u and w > 0 for x, w in result)
    assert len(result) == (n+1)//2
    assert abs(fsum(w for _, w in result)-(sum(z)-c)) < 1e-10
    err = max(abs(fsum(w/(x+v*v-1) for x, w in result)-1/v) for v in z)
    assert err < 1e-10
    return sorted(result), err


def calibration():
    worst, cases = 0, 0
    for n in range(1, 13):
        for z in [[Q(k) for k in range(1, n+1)],
                  [1+Q(k*k, 13) for k in range(1, n+1)]]:
            for u in [Q(0), Q(1, 2), Q(4, 5)]:
                exact_certificate(z, u)
                _, err = atoms(z, u)
                worst = max(worst, err)
                cases += 1
    print("Exact interpolation, optimal cost and polynomial certificates:", cases)
    print("Separate floating-point atom reconstructions, max abs error < 1e-10:", worst < 1e-10)
    z = list(map(Q, range(1, 5)))
    c = exact_certificate(z, Q(0))
    assert c == [-10, 180, -630, 560]
    print("Four-point certificate:", *c)
    print("Min mass:", sum(z), "uniform abs error multiplier:", sum(map(abs, c)))
    for a, w in atoms(z, Q(0))[0]:
        print(" base %.8f mass %.8f" % (a, w))


def robust():
    cases = [
        ([0, 3, 8, 15], [-28, 385, -1140, 867], [1, 2, 3, 4], Q(1, 2000), Q(1, 25)),
        ([99, 399, 899], [-215, 1144, -929], [10, 20, 30], Q(1, 500), Q(59, 375)),
    ]
    for q, c, den, eps, margin in cases:
        score = sum(Q(a, b) for a, b in zip(c, den))
        assert score - sum(map(abs, c)) * eps == margin
        for x in range(1, 41):
            poly = sum(a*prod(x+p for p in q if p != r) for a, r in zip(c, q))
            if len(q) == 3:
                assert sum(c) == 0
                assert poly == 400000*(x-30)
            else:
                assert poly == 84*(x-30)*(x-2)**2
        print("Cap 30, settings", q, "score", score, "minimum with errors", margin)


if __name__ == "__main__":
    mixed()
    two_biases()
    calibration()
    robust()
