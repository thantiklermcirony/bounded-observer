"""R391. Exchange routing on a specimen and its measuring hardware.

Standard library only. Coefficient checks use exact integer Pauli polynomials.
No input files, stochastic sampling or real device data.
"""
from collections import Counter
from fractions import Fraction
from itertools import combinations, product
from math import cos, fsum


def pairs(n):
    return tuple(10*i+j for i, j in combinations(range(1, n+1), 2))


def slots(p):
    return divmod(p, 10)


def swap(i, p):
    return sum(slots(p))-i if i in slots(p) else i


# Position 0 and 1 form A, 2 and 3 form B, 4 is unobserved.
blocks = tuple(a+b for a in ((0,), (1,), (0, 1))
               for b in ((2,), (3,), (2, 3)))


def gamma(h, route, n):
    """Squared norm of (I-Ad_B)(I-Ad_A) G / 2 in the Z-string basis."""
    coeffs = Counter()
    for sites, weight in h.items():
        for l in range(1, n+1):
            for a, b in product((False, True), repeat=2):
                key = tuple((i, swap(l, route[i]) if
                             ((i < 2 and a) or (2 <= i < 4 and b)) else l)
                            for i in sites)
                coeffs[key] += weight if a == b else -weight
    return Fraction(sum(x*x for x in coeffs.values()), 4)


def invert(g):
    """Explicit inverse of the eighteen routed measurements in the note."""
    def read(a, b, i=0, j=2):
        return g(a[::1 if i == 0 else -1]+b[::1 if j == 2 else -1])
    same = (12, 12)
    s = read(same, (13, 13))
    r = {i: read((13, 34), same, i=i) for i in (0, 1)}
    c = {j: read(same, (13, 34), j=j) for j in (2, 3)}
    ps = {(0, 1, 2, 3): read(same, same)/2-s}
    for i in (0, 1):
        ps[(i, 2, 3)] = read((12, 34), same, i=i)/2-r[i]
    for j in (2, 3):
        ps[(0, 1, j)] = read(same, (12, 34), j=j)/2-c[j]
    w = {}
    for i, j in product((0, 1), (2, 3)):
        d = read((12, 13), (24, 14), i, j)-c[5-j]
        w[(1-i, 5-j)] = s-r[i]-c[j]+d
        ps[(i, j)] = (read((12, 13), (12, 24), i, j)-r[i]-c[j])/2
    for i in (0, 1):
        w[(i, 2, 3)] = s-r[1-i]-w[(i, 2)]-w[(i, 3)]
    for j in (2, 3):
        w[(0, 1, j)] = s-c[5-j]-w[(0, j)]-w[(1, j)]
    w[(0, 1, 2, 3)] = s-sum(w.values())
    p = {}
    for u in sorted(ps, key=len):
        p[u] = ps[u]-sum(v for t, v in p.items() if set(t) < set(u))
    return p, w


def finite(route, t):
    """Direct tracial sum for the mixed specimen / hardware example."""
    def energy(x):
        return sum(x[0][k]*x[2][k]+2*x[0][k]*x[3][k]
                   + x[0][k]*x[1][k]*x[2][k] for k in range(4))
    def flip(x, i):
        for slot in (i, i+1):
            j, k = slots(route[slot])
            w = x[slot]
            w[j-1], w[k-1] = w[k-1], w[j-1]
    def evaluate(bits):
        x = [list(bits[i:i+4]) for i in range(0, 16, 4)]
        e = energy(x)
        flip(x, 0)
        d = e-energy(x)
        flip(x, 2)
        d2 = -energy(x)
        flip(x, 0)
        d2 += energy(x)
        return (cos(2*t*d)-cos(t*(d+d2)))/2
    return fsum(evaluate(x) for x in product((-1, 1), repeat=16))/2**16


def test():
    h = {}
    for k, u in enumerate(blocks, 1):
        h[u], h[u+(4,)] = k, 19-k
    observed = set()
    def read(route):
        observed.add(route)
        return gamma(h, route, 4)
    p, w = invert(read)
    assert len(observed) == 18
    assert all(p[u] == h[u]**2 and w[u]-p[u] == h[u+(4,)]**2 for u in blocks)
    print("18 settings recover all 18 weights exactly, total", sum(w.values()))
    # The two Hamiltonians use amplitudes 1 and sqrt(3).
    # Supports are orthogonal so squared masses suffice.
    def rivals(route, n):
        def g(u):
            return gamma({u: 1}, route, n)
        return g((0, 2))+3*g((1, 2, 4)), g((1, 2))+3*g((0, 2, 4))
    for n in (2, 3):
        rows = [rivals(route, n) for route in product(pairs(n), repeat=4)]
        assert all(x == y for x, y in rows)
        print(n, "copies, indistinguishable rival settings", len(rows))
    for z in (0, 1):
        result = invert(lambda route: rivals(route, 4)[z])[0][(0, 2)]
        assert result == 1-z
        print("4 copies, rival", z+1, "pure specimen weight", result)
    t = 0.0001
    raw = [finite(x, t) for x in
           [(12, 13, 12, 24), (13, 34, 12, 12), (12, 12, 13, 34)]]
    estimate = -(raw[0]-raw[1]-raw[2])/(2*t*t)
    bound = 1.5*(2*32*t)**4/(24*t*t)
    assert abs(estimate-1) < bound
    print("direct finite tracial sum, t =", t, "target 1 estimate %.8f" % estimate,
          "error bound %.8f" % bound)
    # A conserved random sign shared with probability kappa. Independent
    # signs otherwise. Conditional trace over signs is either a direct term
    # or its product with a fresh hidden Z in each copy.
    for kappa in (Fraction(0), Fraction(1, 3), Fraction(1)):
        def mixed(route):
            return (kappa*gamma({(0, 2): 1}, route, 4)
                    + (1-kappa)*gamma({(0, 2, 4): 1}, route, 4))
        p, w = invert(mixed)
        assert p[(0, 2)] == kappa and w[(0, 2)] == 1
        print("common fraction", kappa, "true pure 0 inferred", p[(0, 2)])


if __name__ == "__main__":
    test()
