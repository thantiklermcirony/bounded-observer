"""Charge.md. Exact finite checks of the two-size test and gauge identities."""
from fractions import Fraction as Q
from itertools import product
from math import comb


def derivative(p):
    return [i*x for i, x in enumerate(p) if i]


def inner(p, q):
    """Integral on [-1,1] of a product of two polynomials, ascending powers."""
    return sum(Q(2*a*b, i+j+1) for i, a in enumerate(p) for j, b in enumerate(q)
               if (i+j) % 2 == 0)


def integral(a, b):
    """Product bump inner product in three dimensions."""
    return inner(a[0], b[0])*inner(a[1], b[1])*inner(a[2], b[2])


def part(a, i):
    return [derivative(p) if j == i else p for j, p in enumerate(a)]


def test_twist():
    # Polynomial C^4 cutoff used only for these finite integrations.
    # p=product_i (1-y_i^2)^5 on the unit cube, zero outside.
    f = [0 if i % 2 else (-1)**(i//2)*comb(5, i//2) for i in range(11)]
    p = [f, f, f]
    norm = integral(p, p)
    ratios = [integral(part(p, i), part(p, i))/norm for i in range(3)]
    assert ratios == [Q(35, 6)]*3
    n = 0
    for gamma, axis, m2, s in product([(1, 1, 1), (2, 3, 7)], range(3),
                                       [0, 4], [Q(1, 3), Q(1), Q(2)]):
        t = p.copy()
        t[axis] = [0]+f
        r = sum(x*y for x, y in zip(gamma, ratios))+2*gamma[axis]*ratios[axis]

        def pair(a, b):
            # Integrate (L_x a) (d_{x_j} b) dx / norm with x = s*y.
            return (sum(gamma[i]*integral(part(part(a, i), i), b)
                        for i in range(3))-m2*s*s*integral(a, b))/norm

        for j in range(3):
            dp, dt = part(p, j), part(t, j)
            delta = int(j == axis)
            # h_j^T T u for T v=w, T w=-v.
            source = s*s*(integral(dp, t)-integral(dt, p))/norm
            assert source == -delta*s*s
            # All symmetric Q contributions vanish, not just the trace.
            assert pair(p, dp) == pair(t, dt) == pair(p, dt)+pair(t, dp) == 0
            assert pair(p, dt)-pair(t, dp) == -delta*(r+m2*s*s)
            n += 1
    print(f"Compact polynomial twists: {n} axis, scale, mass and derivative checks.")

    r, m2, a = 5*ratios[0], 4, -1
    lam = -a/(r+m2)

    def residual(s):
        return -(s*s*a+lam*(r+m2*s*s))

    assert residual(1) == 0 and residual(2) == Q(525, 199)
    det = r+4*m2-4*(r+m2)
    assert det == -3*r
    print(f"Isotropic R = {r}. Two-size determinant = {det}.")
    print(f"False weight hidden by cubic coefficient {lam}: normalized rates "
          f"{residual(1)} and {residual(2)} at sizes 1 and 2.")


def dot(a, b):
    return sum(x*y for x, y in zip(a, b, strict=True))


def cross(a, b):
    return [a[i]*b[j]-a[j]*b[i] for i, j in [(1, 2), (2, 0), (0, 1)]]


def basis(n):
    return [[int(i == j) for i in range(n)] for j in range(n)]


def scale(s, a):
    return [s*x for x in a]


def matvec(m, v):
    return [dot(row, v) for row in m]


def inverse(m):
    n = len(m)
    rows = [list(map(Q, row+e)) for row, e in zip(m, basis(n))]
    for i in range(n):
        # Positive pivots certify the symmetric input by elimination.
        assert rows[i][i] > 0
        rows[i] = scale(1/rows[i][i], rows[i])
        for j in range(n):
            if j != i:
                rows[j] = [x-rows[j][i]*y for x, y in zip(rows[j], rows[i])]
    return [row[n:] for row in rows]


def tensor(m, a):
    return [[x*y for x in row for y in line] for row in m for line in a]


def flow(d, b):
    # Sum of crosses over the two colors.
    return [x+y for x, y in zip(cross(d[:3], b[:3]), cross(d[3:], b[3:]))]


def curl(nu, a):
    return cross(nu, a[:3])+cross(nu, a[3:])


def test_compact_curls(y):
    # Paired compact potentials. Use W=I as a deliberately nonzero Lambda Z-F
    # in (7) and a unit shift of Z for the flux difference.
    f = [0 if i % 2 else (-1)**(i//2)*comb(5, i//2) for i in range(11)]
    one = [f, derivative(f), derivative(derivative(f))]
    norms = [[inner(a, b) for b in one] for a in one]
    axes = basis(3)
    p, q = basis(6)[1:3]
    p[0] = q[0] = 1
    nu = axes[0]

    def overlap(s, left, right):
        value = s**(1-left.count(0)-right.count(0))
        for axis in range(3):
            value *= norms[left.count(axis)][right.count(axis)]
        return value

    def readings(s):
        conservation = Q(0)
        current = [Q(0)]*3
        for i, m in product(range(3), repeat=2):
            e = matvec(y, curl(axes[i], p))
            b = curl(axes[m], q)
            extra = scale(overlap(s, (i,), (m,)), flow(e, b))
            current = [x+v for x, v in zip(current, extra)]
            for j in range(3):
                conservation += (overlap(s, (m, 0), (j, i))
                                 * dot(b, curl(axes[j], e)))
        return conservation, current

    (a, x), (b, w) = readings(Q(1)), readings(Q(2))
    # a=c4+c2, b=c4/8+c2/2, x=c2'+c0', w=c2'/2+2c0'.
    c4 = Q(4, 3)*(a-2*b)
    c2 = scale(Q(2, 3), [2*i-j for i, j in zip(x, w)])
    dy, bb = matvec(y, curl(nu, p)), curl(nu, q)
    expected = dot(bb, curl(nu, dy))
    assert c4 == norms[2][2]*norms[0][0]**2*expected != 0
    assert c2 == scale(norms[1][1]*norms[0][0]**2, flow(dy, bb))
    assert any(c2) and a != c4 and x != c2
    print(f"Compact curls at widths 1 and 2 recover the symbol factor {expected} "
          "and all flux differences.")


def test_gauge():
    g = [[3, 1, 0], [1, 2, 1], [0, 1, 4]]
    ell = [[3, 1], [1, 2]]
    det = dot(g[0], cross(g[1], g[2]))
    assert det == 17
    y = inverse(tensor(ell, g))
    z = tensor(ell, [scale(det, row) for row in inverse(g)])
    test_compact_curls(y)
    pairs = list(product(basis(6), repeat=2))
    for d, b in pairs:
        assert flow(matvec(y, d), matvec(z, b)) == matvec(g, flow(d, b))
    n = 0
    for nu in basis(3)+[[2, -3, 5], [1, 1, 1]]:
        for potential in basis(6):
            b = curl(nu, potential)
            symbol = curl(nu, matvec(y, curl(nu, matvec(z, b))))
            assert symbol == scale(-dot(nu, matvec(g, nu)), b)
            n += int(any(b))
    print(f"Two mixed gauge fields: {len(pairs)} flux basis pairs and {n} "
          "nonzero transverse symbols agree.")
    # Two separate charges select different electric components. Symmetry
    # forbids assigning those rows different weights when Y connects them.
    assert y[0][3] == y[3][0] != 0
    unequal = [scale(1 if i < 3 else 2, row) for i, row in enumerate(y)]
    defect = unequal[0][3]-unequal[3][0]
    assert defect != 0
    print(f"Unequal electric weights: symmetry defect = {defect}.")
    altered = [row.copy() for row in z]
    altered[0][0] += Q(1, 8)
    failures = sum(flow(matvec(y, d), matvec(altered, b)) != matvec(g, flow(d, b))
                   for d, b in pairs)
    assert failures
    print(f"Perturbing one magnetic entry breaks {failures} flux basis pairs.")


def test_charge_span():
    # A three-generator example: the adjoint action on real triples.
    e = basis(3)
    spans = [[dot(w, cross(axis, v)) for axis in e]
             for v, w in [(e[1], e[2]), (e[2], e[0]), (e[0], e[1])]]
    assert spans == e
    print("Adjoint triple: three twists span all three charge directions.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Assertions must be enabled.")
    test_twist()
    test_gauge()
    test_charge_span()
