"""Exact finite checks and prospective binomial calculations for Channels.md."""

from fractions import Fraction as F
from itertools import combinations, product
from math import comb, isqrt


signs = (-1, 1)
pairs = list(product(signs, repeat=2))


def mean(f):
    return sum((f(s, t) for s, t in pairs), F()) / 4


def corrected(left, right, response):
    """Compute the active mean before and after the independent mask average."""
    a, b = left
    c, d = right

    def per_pair(s, t):
        x, y = response[s, t]
        re, im = a*c-s*t*b*d, s*b*c+t*a*d
        assert re**2 + im**2 <= 1 and x**2 + y**2 <= 1
        # A diagonal offset allowed by the contraction bound cancels.
        val = (x*re-y*im)
        offset = (1-x*x-y*y)*F(1, 2)
        masked = sum(f*(offset+f*val) for f in signs) * F(1, 2)
        assert masked == val
        return -s*t*masked

    return mean(per_pair)


def diversions():
    one, i = (1, 0), (0, 1)
    points = [one, i, (-1, 0), (0, -1), (F(3, 5), F(4, 5)),
              (F(4, 5), F(-3, 5)), (F(-3, 5), F(1, 5))]
    count = 0
    for left, right in product(points, repeat=2):
        a, b = left
        c, d = right
        h = 1 + b*d
        for j, k in product(range(7), repeat=2):
            response = {p: points[(j+k*l) % 7] for l, p in enumerate(pairs)}
            beta = mean(lambda s, t: response[s, t][0])
            parity = mean(lambda s, t: s*t*response[s, t][0])
            q2 = mean(lambda s, t: t*response[s, t][1])
            alpha = corrected(left, right, response)
            v1 = corrected(one, right, response)
            v2 = corrected(left, one, response)
            assert beta+alpha-a*v1 == h*beta+b*c*q2
            assert beta+alpha-a*v1-c*v2 == h*beta+a*c*parity <= h
            count += 1
    print(f"One- and two-diversion identities: {count} rational settings")

    # A branch-independent response with two different diversion means.
    resp = {(s, t): (F(4, 5), F(3*t, 5)) for s, t in pairs}
    assert corrected(one, one, resp) == 0
    assert corrected(i, one, resp) == F(3, 5)
    p = (2 + F(4, 5) + corrected(i, one, resp))/4
    assert p == F(17, 20)
    # These response phases can also be encoded as two pure control states.
    # Their half-difference has eigenvalues +/- 3/10.
    D = F(3, 5)
    assert (4*p-2-D)**2 == 1-D**2
    assert (4*p-2-1+D)**2 > 2*D**2  # beats the readout-only chord
    print(f"Single-route example: p={p}, diversion means 0 and 3/5")


def determinant(rows):
    a, b, c = rows
    x, y, z = a[:3]
    return (x*(b[1]*c[2]-b[2]*c[1]) - y*(b[0]*c[2]-b[2]*c[0])
            + z*(b[0]*c[1]-b[1]*c[0]))


def posterior_geometry():
    # Intersect all triples of coordinate planes and tetrahedron faces.
    vertices = {(s, t, s*t) for s, t in pairs}
    planes = [(*v, -1) for v in vertices]
    planes += [(1, 0, 0, 0), (0, 1, 0, 0), (0, 0, 1, 0)]
    points = set()
    for rows in combinations(planes, 3):
        den = determinant(rows)
        if not den:
            continue
        vec = [F(determinant([r[:k]+(r[3],)+r[k+1:] for r in rows]), den)
               for k in range(3)]
        x, y, z = vec
        if min(1+s*x+t*y+s*t*z for s, t in pairs) >= 0:
            points.add(tuple(vec))
    axes = {v for v in product((-1, 0, 1), repeat=3) if sum(map(abs, v)) == 1}
    assert points == vertices | axes | {(0, 0, 0)}
    print(f"Posterior linear program: {len(points)} vertices verified")


def distances(records):
    """Records are (s1, s2, observed symbol, joint probability)."""
    assert sum(w for _, _, _, w in records) == 1
    vals = []
    for feature in (lambda s, t: s, lambda s, t: t, lambda s, t: s*t):
        mass = {}
        for s, t, label, weight in records:
            mass[label] = mass.get(label, 0) + feature(s, t)*weight
        vals.append(sum(map(abs, mass.values())))
    return tuple(vals)


def records():
    d, e = F(1, 3), F(2, 5)
    data = [(s, t, (a, b), u*v/4) for s, t in pairs
            for a, u in ((s, d), (0, 1-d)) for b, v in ((t, e), (0, 1-e))]
    assert distances(data) == (d, e, d*e)
    joint = [(s, t, (r, r*t), F(1, 8)) for s, t in pairs for r in signs]
    assert distances(joint) == (0, 1, 0)
    for j in (0, 1):
        assert distances([(s, t, l[j], w) for s, t, l, w in joint]) == (0, 0, 0)
    print("Product distances: 1/3, 2/5, 2/15; joint second-sign distance 1, locals 0")

    # Conditional qubit states [[x, +/- y], [ +/- y, z]] are noncommuting.
    # For h=c2=1, K=[[x,-iy],[-iy,z]]. Its squared trace norm is
    # the squared Frobenius norm plus twice the determinant modulus.
    x, y, z = F(4, 5), F(2, 5), F(1, 5)
    assert x+z == 1 and x*z == y*y and (x-z)*y != 0
    norm2 = x*x + z*z + 2*y*y + 2*(x*z+y*y)
    delta2 = (2*y)**2
    overlap = sum(F(s*t, 4)*(x*x+z*z+2*s*t*y*y) for s, t in pairs)
    assert norm2 == 1+delta2 == F(41, 25)
    assert 2*overlap == delta2 == F(16, 25)
    print(f"Noncommuting qubit states: squared trace norm {norm2}, swap mean {overlap}")


def root_interval(x):
    scale = 10**10
    j = isqrt(x.numerator * scale**2 // x.denominator)
    lo, hi = F(j, scale), F(j+1, scale)
    assert lo**2 <= x < hi**2
    return lo, hi


def four_levels():
    # (a,b) denotes a + i b sqrt(3), so both components are rational.
    tri = [(F(1), F(0)), (F(-1, 8), F(3, 8)), (F(-1, 8), F(-3, 8))]
    for (a, b), (c, d) in product(tri, repeat=2):
        h, A = 1+3*b*d, a*c
        squares = [(h-s*A)**2 + 3*(a*d + s*b*c)**2 for s in signs]
        lo, hi = zip(*(root_interval(q) for q in squares))
        if b*d > 0:
            assert squares == [F(92**2, 64**2), F(8208, 64**2)]
            assert F("0.856636") < F(1, 2) + sum(lo)/8
        else:
            assert F(1, 2) + sum(hi)/8 < F("0.856636")
        assert F(1, 2) + sum(hi)/8 < F("0.856637")
    assert F(1, 2) + root_interval(2)[1]/4 < F("0.853554")
    assert F(3, 4) + 3*root_interval(3)[0]/32 > F("0.912379")
    print("Nine vertex pairs: split ceiling in (0.856636, 0.856637)")


def upper(n, k, p):
    a, b = p.numerator, p.denominator
    return F(sum(comb(n, j)*a**j*(b-a)**(n-j) for j in range(k, n+1)), b**n)


def trials():
    costs = F(1, 200)
    tests = [(64, 61, "0.856637", "1", "0.01712", "0.99968"),
             (1024, 906, "0.853554", "0.912379", "0.00785", "0.99339")]
    risk, power = 0, 1
    for n, k, null, alt, high, low in tests:
        size = upper(n, k, F(null)+costs)
        good = upper(n, k, F(alt)-costs)
        assert size < F(high) and good > F(low)
        risk += size
        power -= 1-good
        print(f"Prospective {k}/{n}: size bound {float(size):.9f}, power bound {float(good):.9f}")
    assert risk < F("0.025") and power > F("0.993")
    print(f"Combined risk bound {float(risk):.9f}, power bound {float(power):.9f}")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O to enable assertions.")
    diversions()
    posterior_geometry()
    records()
    four_levels()
    trials()
