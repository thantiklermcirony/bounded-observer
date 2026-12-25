"""R136. Exact rational checks of finite examples. No measured frequency data."""
from fractions import Fraction as F
from itertools import combinations, product
from math import log

if not __debug__:
    raise RuntimeError("Rerun without -O to enable checks")


def table(n, m, f):
    return [[F(f(i, j)) for j in range(m)] for i in range(n)]


def clean(q):
    return [[F(x) for x in row] for row in q]


def minor(q, i, k, j, l):
    return q[i][j]*q[k][l] - q[i][l]*q[k][j]


def det(q):
    return sum(q[0][j]*minor(q, 1, 2, (j+1) % 3, (j+2) % 3)
               for j in range(3))


def rectangles(q):
    return [(i, k, j, l) for i, k in combinations(range(len(q)), 2)
            for j, l in combinations(range(len(q[0])), 2)]


def loop(q, i=0, k=1, j=0, l=1):
    """H from Q = sqrt(U V), with crossed corner products upstairs."""
    return (q[k][j]*q[i][l]/(q[i][j]*q[k][l]))**2


def flat_test(q):
    """Exact criterion with positive rational Q. Directions are ordered."""
    n, m = len(q), len(q[0])
    assert n >= 2 and m >= 2 and all(len(row) == m for row in q)
    assert all(x > 0 for row in q for x in row)
    d = table(n, m, lambda i, j: 1-q[i][j]*q[0][0]/(q[i][0]*q[0][j]))
    if all(x == 0 for row in d for x in row):
        return "plane"
    if d[1][1] <= 0:
        return "excluded"
    a = [row[1] for row in d]
    b = [x/d[1][1] for x in d[1]]
    inc = lambda z: all(x < y for x, y in zip(z, z[1:]))
    if (inc(a) and inc(b) and
            d == table(n, m, lambda i, j: a[i]*b[j])):
        return "bent"
    return "excluded"


def dot(a, b):
    return -a[0]*b[1]-a[1]*b[0]+a[2]*b[2]+a[3]*b[3]


def mul(t, v):
    return tuple(t*x for x in v)


def add(a, b):
    return tuple(x+y for x, y in zip(a, b))


def flat_witness(a, b, r, s, bent):
    """Actual intersections, ray momenta, and unit future observers in flat 3+1."""
    h = int(bent)
    q = table(len(a), len(b), lambda i, j: r[i]*s[j]*(1-h*a[i]*b[j]))
    for i, x0 in enumerate(a):
        for j, y0 in enumerate(b):
            den = 1-h*x0*y0
            assert den > 0
            x, y = x0/den, y0/den
            p = (h*x0*x0, 1, h*x0, h*x0)
            t = (1, h*y0*y0, h*y0, h*y0)
            assert add((x0, 0, 0, 0), mul(y, p)) == add((0, y0, 0, 0), mul(x, t))
            k, l = mul(r[i]**2, p), mul(2*s[j]**2, t)
            assert dot(k, k) == dot(l, l) == 0
            assert -dot(k, l) == 2*q[i][j]**2
            boost = F(3+i+2*j, 2+2*i+j)
            u, v = boost*q[i][j], q[i][j]/boost
            w = mul(F(1, 2), add(mul(1/u, k), mul(1/v, l)))
            assert w[0]+w[1] > 0 and dot(w, w) == -1
            assert (-dot(k, w), -dot(l, w)) == (u, v)
            # Tilt out of the ray plane. Ignoring the measured crossing
            # angle would triple Q at this site.
            tilted = add(mul(3, w), (0, 0, 2, -2))
            assert dot(tilted, tilted) == -1
            ut, vt = -dot(k, tilted), -dot(l, tilted)
            assert (ut, vt) == (3*u, 3*v)
            cos_theta = dot(add(mul(1/ut, k), mul(-1, tilted)),
                            add(mul(1/vt, l), mul(-1, tilted)))
            assert cos_theta == F(7, 9)
            assert ut*vt*(1-cos_theta)/2 == q[i][j]**2
    return q


a = [F(0), F(1, 3), F(1, 2)]
b = [F(0), F(1, 3), F(2, 3)]
ones = [F(1)]*3
plane = flat_witness(a, b, [F(2), F(7), F(3)], [F(3), F(5), F(11)], False)
bent = flat_witness(a, b, ones, ones, True)
assert flat_test(plane) == "plane" and flat_test(bent) == "bent"
assert all(loop(plane, *ix) == 1 for ix in rectangles(plane))
assert all(loop(bent, *ix) > 1 for ix in rectangles(bent))
assert det(bent) == 0 and loop(bent) == F(81, 64)
print("Flat ambient witnesses, 9 intersections each, arbitrary local boosts")
print("Transverse observer check: cos(theta) = 7/9, corrected Q unchanged")
print("Plane: H = 1 on all 9 rectangles")
print("Bent: H > 1 on all 9 rectangles, first H =", loop(bent), "det Q =", det(bent))

# Sharp single-rectangle drift threshold. At the four corners the needed
# relative scale has log magnitude |log H|/8, twice with each sign.
q2 = clean([[1, 1], [1, F(8, 9)]])
assert loop(q2) == F(81, 64)
print("First rectangle |log H|/8 = %.10f (log clock units)" % (log(loop(q2))/8))
drift = clean([[F(4, 5), F(5, 4)], [F(5, 4), F(4, 5)]])
assert loop(drift) == F(5, 4)**8
print("Drift saturation verified exactly at c = 5/4 or 4/5")

# A strictly positive smooth extension Q on [0,2]^2.
def curved(u, v):
    return 10-u*v-F(1, 4)*u*(u-1)*v*(v-1)


def curvature(u, v):
    du = -v-F(1, 4)*(2*u-1)*v*(v-1)
    dv = -u-F(1, 4)*(2*v-1)*u*(u-1)
    duv = -1-F(1, 4)*(2*u-1)*(2*v-1)
    return 8*(du*dv-curved(u, v)*duv)


assert (curvature(0, 0), curvature(1, 1)) == (100, 98)
q = table(3, 3, curved)
assert q == [[10, 10, 10], [10, 9, 8], [10, 8, 5]]
assert det(q) == 10 and flat_test(q) == "excluded"
assert all(loop(q, *ix) > 1 for ix in rectangles(q))
assert all(flat_test([[q[i][j], q[i][l]], [q[k][j], q[k][l]]]) == "bent"
           for i, k, j, l in rectangles(q))
assert flat_test(clean([[1, 1], [1, 2]])) == "excluded"
assert flat_test(clean([[1, 1], [1, 1], [1, F(1, 2)]])) == "excluded"
print("Curved example: all 9 rectangles individually admit flat witnesses")
print("Jointly:", flat_test(q), "det Q =", det(q))

# Determinant is affine in each entry separately. Its minimum on the
# independent uncertainty box occurs at a corner.
def worst(w):
    return min(det(table(3, 3, lambda i, j: q[i][j]+w*bits[3*i+j]))
               for bits in product((-1, 1), repeat=9))


w = F(1, 20)
assert worst(w) == F(1, 20)
assert worst(F(10, 199)) == 0
edge = table(3, 3, lambda i, j: q[i][j]+(-1)**(i+j)*F(10, 199))
assert det(edge) == 0 and flat_test(edge) == "bent"
print("512 corners at absolute Q error 1/20: minimum determinant =", worst(w))
print("Sharp uniform Q error allowing flat witness: 10/199 (checkerboard signs)")

# Any positive table can be imitated by unconstrained common clock drift.
for i, j in product(range(3), repeat=2):
    c = q[i][j]/plane[i][j]
    boost = F(i+2, j+3)
    assert (c*plane[i][j]*boost, c*plane[i][j]/boost) == (q[i][j]*boost, q[i][j]/boost)
print("Unrestricted common clock error reproduces both directional readings")
print("All exact assertions passed. Only the displayed logarithm is rounded.")
