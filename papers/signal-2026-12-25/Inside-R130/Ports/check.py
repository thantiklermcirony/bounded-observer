"""Three anchors, two-site exact checks and two independent-site blind spots."""
from fractions import Fraction as F
from itertools import combinations, product
from math import isqrt
from math import prod

# Flat row-major symmetric two by two matrices, stored with one off-diagonal.
def apply(k, v):
    a, b, c = k
    x, y = v
    return (a*x + b*y, b*x + c*y)


def dot(v, w):
    return sum(x*y for x, y in zip(v, w))


def pair(k, v):
    return dot(v, apply(k, v))


def pos(k):
    a, b, c = k
    return a > 0 and a*c > b*b


def inv(k):
    assert pos(k)
    a, b, c = k
    det = a*c - b*b
    return F(c, det), F(-b, det), F(a, det)


def shift(k, t, form):
    return tuple(x+t*y for x, y in zip(k, form))


def outer(b):
    x, y = b
    return (x*x, x*y, y*y)


def rational_sqrt(x):
    y = F(isqrt(x.numerator), isqrt(x.denominator))
    assert y*y == x
    return y


def calibrate(k, values, h):
    """Recover L from K0 and the two diag entries of inverse(K0+hL)."""
    y1, y2 = values
    # det = y1*y2*det**2 - k[1]**2, take the unique positive root.
    det = (1 + rational_sqrt(1+4*y1*y2*k[1]**2))/(2*y1*y2)
    return (F(y2*det-k[0], h), F(0), F(y1*det-k[2], h))


def printed(v):
    return "(" + ", ".join(map(str, v)) + ")"


lo, mid, hi = F(2), F(3), F(4)
bound = F(3, 2)
e1, e2 = (1, 0), (0, 1)
basis = (e1, e2)


def trial(g1, g2, edge, c, b, delta, report=False):
    # K(x) of a closed two-site candidate in the calibrated port coordinates.
    slope = (F(g1), F(0), F(g2))

    def closed(x):
        return (x*g1, edge, x*g2)

    def competitor(x):
        w = -delta*(x-mid)*(x-hi)/((x-c)*(mid-c)*(hi-c))
        assert w == delta*(-1/(x-c)+1/(mid-c)-(x-mid)/((mid-c)*(hi-c)))
        return shift(closed(x), w, outer(b))

    actual_slope = shift(slope, -delta/((mid-c)*(hi-c)), outer(b))
    assert pos(actual_slope) and bound > c and pos(competitor(bound))
    assert pos(closed(bound))
    assert competitor(mid) == closed(mid) and competitor(hi) == closed(hi)

    # Reconstruct K0 from three real scalar readings at the middle anchor.
    m0 = inv(competitor(mid))
    a, d = (pair(m0, e) for e in basis)
    off = (pair(m0, (1, 1))-a-d)/2
    k0 = inv((a, off, d))
    yup = tuple(pair(inv(competitor(hi)), e) for e in basis)
    fit = calibrate(k0, yup, hi-mid)
    assert k0 == closed(mid) and fit == slope
    y = inv(shift(k0, hi-mid, fit))
    tests = []
    total = F(0)
    for e in basis:
        z = apply(y, e)
        u = apply(k0, z)
        v = apply(shift(k0, lo-mid, fit), z)
        assert tuple((l+r)/2 for l, r in zip(v, e)) == u
        tests.append(printed(v))
        gap = (pair(inv(competitor(lo)), v)+pair(inv(competitor(hi)), e))/2-pair(m0, u)
        assert gap >= 0
        assert (gap == 0) == (delta*dot(b, z) == 0)
        # Same gap by exact completion of the square in the three-site pencil.
        # The positive symmetric pencil represents S*(xI-H)S, input [v;0].
        # z is the observable part of the center solution. Hidden coordinate
        # sqrt(delta)*dot(b,z)/(mid-c) allows us to keep all arithmetic rational.
        def cost(x, p):
            m = apply(inv(competitor(x)), p)
            diff = tuple(r-s for r, s in zip(m, z))
            return pair(competitor(x), diff) + (
                delta*(x-c)*dot(b, z)**2*(1/(x-c)-1/(mid-c))**2
            )
        assert gap == (cost(lo, v)+cost(hi, e))/2
        total += gap
    assert (total == 0) == (delta == 0)
    if report:
        print("middle K, high site readings, fitted slope:", printed(k0), printed(yup), printed(fit))
        print("low test vectors:", *tests)
        print(f"hidden strength {delta}, pole {c}, vector {printed(b)}, exact residual {total}")
    return total


trial(1, 1, -1, 0, e1, 0, True)
trial(1, 1, -1, 0, e1, 1, True)
small = trial(1, 1, -1, -100, e1, 1, True)
assert small < F(1, 10**6)
count = 0
for args in product((1, 2), (1, 3), (-1, F(1, 2), 0), (0, -1, -5),
                    (e1, e2, (1, 1), (1, -1)), (0, F(1, 2), 1)):
    trial(*args)
    count += 1
print("exact two-site fits and three-site comparisons:", count)

# One extra query at the low anchor can be hidden along a perpendicular row.
low = (lo, -1, lo)
v = (7, -2)
w = apply(inv(low), v)
b = (w[1], -w[0])
trial(1, 1, -1, 0, b, F(1, 10))
fake = shift(low, -F(1, 120), outer(b))
assert fake != low and apply(inv(fake), v) == w
print("one low query fooled exactly:", printed(v), "hidden row", printed(b))

# Triangle. Integer real and imaginary arithmetic below is exact at these sizes.
def matvec(a, v):
    return tuple(dot(row, v) for row in a)


def triangle(sign):
    a = ((0, 1, -sign*1j), (1, 0, 1), (sign*1j, 1, 0))
    assert a[0][1]*a[1][2]*a[2][0] == sign*1j
    x = 3
    data = []
    for v in [(1, 0, 0), (0, 1, 0), (0, 0, 1), (1, 1j, 0)]:
        w = matvec(a, v)
        s = matvec(a, w)
        assert matvec(a, s) == tuple(3*z for z in w)
        # (xI-A)^-1 = ((x*x-3)I+xA+A^2)/(x*(x*x-3)).
        top = tuple((x*x-3)*r+x*t+u for r, t, u in zip(v, w, s))
        val = dot(tuple(z.conjugate() for z in v), top)
        assert val.imag == 0 and val.real == int(val.real)
        data.append(F(int(val.real), x*(x*x-3)))
    return data


t1, t2 = triangle(1), triangle(-1)
assert t1[:3] == t2[:3] and t1[-1] != t2[-1]
print("triangle at x=3, three site probes and one coherent probe:", printed(t1), printed(t2))

# Two nonisomorphic regular graphs. Verify A^2=4I+2J and count 4-cliques.
def graph(rook):
    vertices = list(product(range(4), repeat=2))
    rows = []
    for i, j in vertices:
        adj = set()
        for u, v in vertices:
            a, b = (u-i) % 4, (v-j) % 4
            on = ((a == 0) != (b == 0)) if rook else (
                (a, b) in {(1, 0), (3, 0), (0, 1), (0, 3), (1, 1), (3, 3)})
            if on:
                adj.add((u, v))
        rows.append(adj)
    assert all(len(s) == 6 for s in rows)
    assert all(len(s & t) == 2 for s, t in combinations(rows, 2))
    cliques = sum(all(vertices[j] in rows[i] for i, j in combinations(group, 2))
                  for group in combinations(range(16), 4))
    # x=7. Inverse = (xI+A+2J/(x-6))/(x^2-4).
    return cliques, F(9, 45), F(18+4+2*int((1, 1) in rows[0]), 45)


r, s = graph(True), graph(False)
assert (r[0], s[0]) == (8, 0) and r[1] == s[1] and r[2] != s[2]
print("rook and Shrikhande four-clique counts:", r[0], s[0])
print("at x=7, site and coherent-pair readings:", printed(r[1:]), printed(s[1:]))

# Two observed sites and an unlabelled hidden pair. The observable resolvent
# is (x I - B B^T/x)^-1 in both systems. Invertible B excludes dark states.
def left_gram(rows):
    a, b = rows
    assert a[0]*b[1] != a[1]*b[0]
    return dot(a, a), dot(a, b), dot(b, b)


path = ((1, 0), (1, 1))
cycle = ((F(4, 5), F(3, 5)), (F(1, 5), F(7, 5)))
assert left_gram(path) == left_gram(cycle) == (1, 1, 2)
print("path and cycle share left Gram:", printed(left_gram(path)))

# The trace witness needs 2r+1 simple poles for r proposed support points.
energies = (-3, -1, 1)
anchors = range(2, 2 + 2*len(energies)+1)


def numerator(x):
    return prod((x-t)**2 for t in energies)


weights = [F(numerator(x), prod(y-x for y in anchors if y != x)) for x in anchors]
for t in range(-30, 2):
    f = F(numerator(t), prod(x-t for x in anchors))
    assert f == sum(a/(x-t) for a, x in zip(weights, anchors))
    assert f >= 0 and (f == 0) == (t in energies)
print("trace witness for support", printed(energies), "passes at 32 test points")
