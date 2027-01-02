"""R572. Exact coefficient check for the regular 3D and 4D Kuhn symbols.

Python 3.11, standard library only. Run with assertions enabled.
No interpolation, random momenta, floating-point operations or numerical eigensolver.
"""
from fractions import Fraction as F
from itertools import combinations, permutations
from collections import Counter, defaultdict
from math import factorial

if not __debug__:
    raise RuntimeError("Enable Python assertions")


def simplex(d):
    """Return symmetrized squared-length Hessian entries divided by 6V."""
    vertices = range(d+1)
    edges = list(combinations(vertices, 2))

    def gram(i, j):
        return F(2 if i == j else -1 if (i-j) % (d+1) in (1, d) else 0)

    def length2(i, j):
        s = abs(i-j)
        return F(s*(d+1-s), d+1)

    def dg(i, j, edge):
        a, b = edge
        return (gram(i, a)*gram(j, b) + gram(i, b)*gram(j, a))/2

    def dlog_area(i, j, edge):
        r = [m for m in vertices if m not in (i, j)]
        if not set(edge).issubset(r):
            return 0
        x = length2(*edge)
        if d == 3:
            return 1/(2*x)
        k = next(a for a in r if a not in edge)
        y, z = length2(edge[0], k), length2(edge[1], k)
        return (y+z-x)/(2*(x*y+y*z+x*z)-x*x-y*y-z*z)

    def raw(e, f):
        return -F(d*(d-1), 6)*sum(
            dlog_area(i, j, e)*(dg(i, j, f) -
                                 gram(i, j)*(dg(i, i, f)+dg(j, j, f))/4)
            for i, j in edges)

    h = {(e, f): raw(e, f) for e in edges for f in edges}
    return edges, {(e, f): (h[e, f]+h[f, e])/2 for e, f in h}


def bits(mask, d):
    return tuple((mask >> j) & 1 for j in range(d))


def symbol(d):
    edges, block = simplex(d)
    out = defaultdict(Counter)
    for p in permutations(range(d)):
        # Each simplex is the chain of cumulative sums of the generators.
        t = {e: sum(1 << a for a in p[e[0]:e[1]]) for e in edges}
        o = {e: tuple(int(a in p[:e[0]]) for a in range(d)) for e in edges}
        for (e, f), weight in block.items():
            if weight:
                exponent = tuple(y-x for x, y in zip(o[e], o[f]))
                out[t[e], t[f]][exponent] += weight
    assert all(w.denominator == 1 for a in out.values() for w in a.values())
    return {ij: {k: int(w) for k, w in a.items() if w} for ij, a in out.items()}


def check_nulls(d, matrix):
    """Check Hermiticity, gauge identity as polynomials and constant cell strains."""
    masks = range(1, 2**d)
    vectors = {j: bits(j, d) for j in masks}
    for i in masks:
        for j in masks:
            for k, a in matrix[i, j].items():
                assert matrix[j, i][tuple(-x for x in k)] == a
        for l in range(d):
            c = Counter()
            for j in masks:
                if vectors[j][l]:
                    for k, a in matrix[i, j].items():
                        c[k] -= a
                        c[tuple(x+y for x, y in zip(k, vectors[j]))] += a
            assert not any(c.values())
            for m in range(l, d):
                assert sum(sum(matrix[i, j].values())*vectors[j][l]*vectors[j][m]
                           for j in masks) == 0


def cofactor(d, matrix):
    """Expand the determinant by row subsets with packed integer exponents."""
    retained = [i for i in range(1, 2**d) if i.bit_count() >= 2]
    r = len(retained)
    base = 2*r+1
    steps = [base**i for i in range(d)]

    def encode(k):
        assert max(map(abs, k)) <= 1
        return sum(a*b for a, b in zip(k, steps))

    def decode(n):
        u = n+r*sum(steps)
        assert 0 <= u < base**d
        return tuple(u//b % base - r for b in steps)

    # Every intermediate coordinate is in [-r,r], hence no collisions.
    packed = {ij: [(encode(k), c) for k, c in a.items()] for ij, a in matrix.items()}
    layer = {0: {0: 1}}
    for i in retained:
        stage = {}
        for mask, p in layer.items():
            for j in retained:
                if mask & (1 << j):
                    continue
                dest = stage.setdefault(mask | (1 << j), {})
                sign = (-1)**((mask >> j).bit_count())
                for k, w in packed[i, j]:
                    coeff = sign*w
                    for l, a in p.items():
                        dest[k+l] = dest.get(k+l, 0)+coeff*a
        layer = {m: {l: a for l, a in p.items() if a} for m, p in stage.items()}
    assert len(layer) == 1
    return {decode(k): a for k, a in next(iter(layer.values())).items()}


# Minimal Laurent arithmetic for constructing the predicted polynomial separately.
def add(*args):
    p = Counter()
    for term in args:
        p.update(term)
    return {k: c for k, c in p.items() if c}


def scale(c, p):
    return {k: c*w for k, w in p.items() if c*w}


def mul(p, q):
    a = Counter()
    for k, c in p.items():
        for l, w in q.items():
            a[tuple(x+y for x, y in zip(k, l))] += c*w
    return {k: c for k, c in a.items() if c}


def predicted(d):
    one = {(0,)*d: F(1)}
    units = [bits(1 << i, d) for i in range(d)]
    axes = units+[(-1,)*d]

    def elementary(j, sign):
        return Counter(tuple(sign*sum(z) for z in zip(*subset))
                       for subset in combinations(axes, j))

    def real_imag(j):
        u, v = elementary(j, 1), elementary(j, -1)
        # Return Re e_j and i Im e_j, avoiding complex arithmetic.
        return scale(F(1, 2), add(u, v)), scale(F(1, 2), add(u, scale(-1, v)))

    if d == 3:
        quotient = scale(-1, one)
    else:
        u, ix = real_imag(1)
        v, iy = real_imag(2)
        a = add(scale(5, one), scale(-1, u))
        b = add(scale(10, one), scale(-1, v))
        aa, ab, bb = mul(a, a), mul(a, b), mul(b, b)
        # ix*ix = -x², ix*iy = -xy, iy*iy = -y².
        xx, xy, yy = mul(ix, ix), mul(ix, iy), mul(iy, iy)
        p = add(scale(194400, aa), scale(86400, ab), scale(9600, bb),
                scale(3600, mul(a, aa)), scale(600, mul(b, aa)),
                mul(a, add(scale(2544, xx), scale(896, xy), scale(16, yy))),
                mul(b, add(scale(552, xx), scale(208, xy), scale(8, yy))))
        quotient = scale(6, p)
    total = quotient
    for t in units:
        total = mul(total, add(scale(2, one), {t: -1}, {tuple(-x for x in t): -1}))
    assert all(q.denominator == 1 for q in total.values())
    return quotient, total


def check_signs(d, matrix):
    """Rational congruence at the all-pi momentum and at zero."""
    for phase, min_weight in ((-1, 2), (1, 3)):
        retain = sorted((i for i in range(1, 2**d) if i.bit_count() >= min_weight),
                        key=lambda i: (i.bit_count(), i))
        a = [[sum(F(c)*(-1 if phase == -1 and sum(k) % 2 else 1)
                  for k, c in matrix[i, j].items()) for j in retain] for i in retain]
        if d == 3 and phase == -1:
            # Weight-two submatrix 2*ones - 4*I. The weight-three edge decouples.
            assert a == [[-2,2,2,0],[2,-2,2,0],[2,2,-2,0],[0,0,0,-2]]
            print("  pi quotient eigenvalues 2,-4,-4,-2")
            continue
        if d == 4:
            # Verify the small hand-readable block decomposition in Global.md.
            for r,i in enumerate(retain):
                for s,j in enumerate(retain):
                    u,v=sorted([i.bit_count(),j.bit_count()])
                    if v==4:
                        target=-12 if u==4 else (6 if phase==1 else (4 if u==2 else 0))
                    elif u!=v:
                        target=0
                    elif phase==1:
                        target=-2-6*int(i==j)
                    else:
                        target=2-10*int(i==j)+2*int(u==2 and i+j==15)
                    assert a[r][s]==target
        pivots = []
        while a:
            x = a[0][0]
            assert x
            pivots.append(x)
            a = [[a[i][j]-a[i][0]*a[0][j]/x for j in range(1, len(a))]
                 for i in range(1, len(a))]
        assert sum(x > 0 for x in pivots) == int(phase == -1)
        print("  "+("pi" if phase == -1 else "zero")+" pivots", *pivots)


if __name__ == "__main__":
    for d in (3, 4):
        matrix = symbol(d)
        check_nulls(d, matrix)
        direct = cofactor(d, matrix)
        quotient, total = predicted(d)
        assert direct == total
        print(d, "dimensions,", factorial(d), "simplices. Gauge and strain identities passed.")
        print("  Laurent determinant matched", len(direct), "nonzero terms.",
              len(quotient), "in quotient.")
        check_signs(d, matrix)
