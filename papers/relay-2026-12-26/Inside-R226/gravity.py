"""R226. Gravity.md, exact finite certificate plus synthetic diagnostics.
Python 3 standard library. Run with assertions enabled. No output files.
"""
from fractions import Fraction as Q
from itertools import combinations
from math import sqrt, sin, sinh, cos, exp, log

# n=(i,j,k)/r, r^2=i^2+j^2+k^2.
RAYS = [(2, 3, -6, 7), (3, -2, 6, 7), (0, -3, -4, 5),
        (-2, 1, -2, 3), (0, -3, 4, 5), (1, 2, 2, 3),
        (-1, 2, -2, 3), (2, 3, 6, 7), (-6, -2, 3, 7), (3, 0, -4, 5)]
PAIRS = [(0, 1), (0, 2), (1, 2)]


def dot(a, b):
    return sum(x*y for x, y in zip(a, b))


def xy(a, b):
    return [x*y for x in a for y in b]


def ray_forms(ray):
    # Integer numerators of the evaluation matrices. Denominator r^2.
    i, j, k, r = ray
    assert i*i+j*j+k*k == r*r and k != 0
    n = [r, i, j, k]
    rows = [xy(n, n)]
    for v in ([0, k, 0, -i], [0, 0, k, -j]):
        assert dot(v, n) == 0
        rows.append([x+y for x, y in zip(xy(n, v), xy(v, n))])
    for row in rows:
        assert -row[0]+row[5]+row[10]+row[15] == 0
    return rows


def positive_definite(matrix):
    # Symmetric elimination, exact rationals. Positive pivots iff positive definite.
    m = [[Q(x) for x in row] for row in matrix]
    assert all(m[i][j] == m[j][i] for i, j in combinations(range(len(m)), 2))
    for k, row in enumerate(m):
        if row[k] <= 0:
            return False
        for i in range(k+1, len(m)):
            c = m[i][k]/row[k]
            for j in range(k+1, len(m)):
                m[i][j] -= c*row[j]
    return True


def certificate():
    forms = [ray_forms(ray) for ray in RAYS]
    rows = [(u[a], u[b], ray[-1]**4)
            for u, ray in zip(forms, RAYS) for a, b in PAIRS]
    gram = [[Q(dot(a, c)*dot(b, d)-dot(a, d)*dot(b, c), den1*den2)
             for c, d, den2 in rows] for a, b, den1 in rows]
    def test_shift(s):
        return positive_definite([[x-s*s*(i == j) for j, x in enumerate(row)]
                                  for i, row in enumerate(gram)])
    assert test_shift(Q(1, 6))
    assert not test_shift(Q(17, 100))
    # Nine values suffice to reconstruct either sky via its quadratic form.
    sample = [u[0] for u in forms[:9]]
    assert positive_definite([[dot(a, b) for a in sample] for b in sample])
    sample = [[Q(x, ray[-1]**2) for x in u[0]]
              for i, (ray, u) in enumerate(zip(RAYS, forms)) if i != 2]
    assert positive_definite([[dot(a, b)-Q(i == j, 36) for j, b in enumerate(sample)]
                              for i, a in enumerate(sample)])
    print("Exact: 30 independent exterior rows, 1/6 < sigma_min <= 0.17.")
    print("Exact: nine values span the quotient. Omit row 3 for sigma_min > 1/6.")


def outer(u):
    return xy(u, u)


def plus(a, b, c=1):
    return [x+c*y for x, y in zip(a, b)]


def euclid(a):
    return sqrt(dot(a, a))


def exposure():
    # Check expansion (2) and inversion of all three determinants by fractions.
    u, v = [1, 0, 0, 0], [Q(5, 4), Q(-3, 4), 0, 0]
    g = [-1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1, 0, 0, 0, 0, 1]
    raw_s = plus(outer(u), outer(v), Q(3, 7))
    false_f = plus(outer(u), outer(v), Q(5, 3))
    true_f = plus([Q(7, 5)*a for a in raw_s], g, Q(13, 8))
    def minors(x, y):
        return [x[a]*y[b]-x[b]*y[a] for a, b in PAIRS]
    def rm_trace(x):
        return plus(x, g, -Q(dot(x, g), 4))
    s = rm_trace(raw_s)
    for f0 in (true_f, false_f):
        f = rm_trace(f0)
        dets = [[], [], []]
        records = []
        for ray in RAYS:
            i, j, k, r = ray
            forms = ray_forms(ray)
            x = [Q(dot(s, a), r*r) for a in forms]
            y = [Q(dot(f, a), r*r) for a in forms]
            m = minors(x, y)
            z = Q(k, r)
            boosted = [(Q(1), 0, 0),
                       (Q(5*r-3*i, 4*r), -3*z/4, 0),
                       (Q(5*r-3*j, 4*r), 0, -3*z/4)]
            for ix, (w, wa, wb) in enumerate(boosted):
                def deriv(t):
                    return [(w*t[k]-2*dw*t[0])/w**3
                            for k, dw in [(1, wa), (2, wb)]]
                xa, xb = deriv(x)
                ya, yb = deriv(y)
                value = xa*yb-ya*xb
                assert w**5*value == w*m[2]+2*wb*m[0]-2*wa*m[1]
                dets[ix].append(value)
            records.extend(m)
        fit = dot(s, f)/dot(s, s)
        dist = euclid(plus(f, s, -fit))
        bound = 6*sqrt(3)*euclid(records)/euclid(s)
        assert dist <= bound+1.e-14
        assert not any(dets[0]) and not any(dets[1])
        if f0 == true_f:
            assert not any(dets[2]) and fit == Q(7, 5) and dist == 0
        else:
            assert any(dets[2]) and dist > 0.1
            print(f"Two-reader impostor: determinant maxima 0, 0,"
                  f" {float(max(map(abs, dets[2]))):.7f}"
                  f"  distance={dist:.7f}, bound={bound:.7f}")


def finite_beam():
    # Zero Ricci trace, nonzero trace-free tide.
    tide = 1.3
    for length in (0.8, 0.4, 0.2, 0.1):
        w = sqrt(tide)*length
        delta = w*w/6
        area = sin(w)*sinh(w)/(w*w)
        estimate = 6*(1-area)/length**2
        bound = tide**2*length**2/(10*(1-delta)) + (
            6*delta**2/(length**2*(1-delta)**2))
        assert 0 < estimate <= bound
        asymptotic = tide**2*length**2/15
        assert abs(estimate/asymptotic-1) < 0.01
        print(f"Trace-free tide: range {length:.1f}, apparent trace"
              f" {estimate:.8f}, upper bound {bound:.8f}")


def histories():
    c = 2.
    for t, x in [(0.7, 0.3), (1., 0.), (1.5, -0.1)]:
        kappa = 2*t*exp(-c*x)
        def slope(v):
            # d log kappa/dt along the specified physical velocity.
            return (1-c*v)/t
        assert slope(1/c) == 0 and slope(-0.25) != 0
        assert abs(kappa*exp(c*x)*t**(-3)-2*t**(-2)) < 1.e-12

    # Geodesic variant in Gravity.md. State is a, H, H-dot, x on the leaf.
    def evolution(y):
        a, h, dh, x = y
        speed = 1/(a*sqrt(a*a+2))
        return [a*h, dh, (speed-3*h)*dh, speed]
    y = [1., 1., -1., 0.]
    step = 0.001
    for _ in range(200):
        k = evolution(y)
        m = evolution(plus(y, k, step/2))
        n = evolution(plus(y, m, step/2))
        p = evolution(plus(y, n, step))
        y = plus(y, plus(plus(k, p), plus(m, n), 2), step/6)
        a, h, dh, x = y
        assert h > 0 and dh < 0 and evolution(y)[2] > 0
        moving = -2*dh*a**3*exp(-x)
        assert abs(moving-2) < 1.e-10
    comoving = -2*dh*a**3
    assert comoving > 2.1
    print(f"Geodesic case at t=0.2: moving kappa={moving:.7f},"
          f" comoving kappa={comoving:.7f}")
    momenta = [[1, 1, 0], [1, -1, 0], [1, 0, 1]]
    assert all(dot(v, v)==2 for v in momenta)
    assert positive_definite([[dot(v, w) for v in momenta] for w in momenta])


if __name__ == "__main__":
    certificate()
    exposure()
    finite_beam()
    histories()
    print("All gravity checks passed.")
