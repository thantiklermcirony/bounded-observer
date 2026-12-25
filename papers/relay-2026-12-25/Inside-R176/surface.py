"""Finite checks for Surface.md. Run with Python 3.10+ and no dependencies."""
from fractions import Fraction as F
from itertools import combinations, product
from math import gcd

axes = range(3)
unit = tuple(tuple(int(i == j) for j in axes) for i in axes)
slots = tuple((i, j) for i in axes for j in axes if i <= j)


def mat(f):
    return tuple(tuple(f(i, j) for j in axes) for i in axes)


I = unit
O = mat(lambda i, j: 0)
basis = tuple(mat(lambda a, b: int((a, b) in ((i, j), (j, i))))
              for i, j in slots)


def check(condition):
    if not condition:
        raise AssertionError("exact identity failed")


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def cross(x, y):
    return tuple(x[i-2]*y[i-1] - x[i-1]*y[i-2] for i in axes)


def mv(x, n):
    return tuple(dot(row, n) for row in x)


def flat(x):
    return tuple(x[i][j] for i, j in slots)


def add(*terms):
    return mat(lambda i, j: sum(a[i][j] for a in terms))


def mul(c, x):
    return mat(lambda i, j: c * x[i][j])


def sym(x, y):
    """Twice the symmetric product."""
    return mat(lambda i, j: x[i]*y[j] + y[i]*x[j])


def tr(x):
    return sum(x[i][i] for i in axes)


def pair(x, y):
    return sum(dot(a, b) for a, b in zip(x, y))


def co(x, y):
    a, b = tr(x), tr(y)
    p = a*b - pair(x, y)
    return mat(lambda i, j: F(dot(x[i], y[j]) + dot(y[i], x[j])
                                - a*y[i][j] - b*x[i][j] + p*I[i][j], 2))


def L(x):
    return add(mul(tr(x), I), mul(-2, x))


def Q(x):
    return pair(x, x) - F(tr(x)**2, 2)


def rank(rows):
    pivots = {}
    for row in rows:
        v = {i: F(x) for i, x in enumerate(row) if x}
        while v:
            i = min(v)
            scale = v[i]
            if i not in pivots:
                pivots[i] = {k: x/scale for k, x in v.items()}
                break
            for k, x in pivots[i].items():
                z = v.get(k, 0) - scale*x
                if z:
                    v[k] = z
                elif k in v:
                    del v[k]
    return len(pivots)


def tensor(x, y):
    return tuple(a*b for a in x for b in y)


def directions():
    for n in product(range(-2, 3), repeat=3):
        if gcd(*n) == 1 and next(x for x in n if x) > 0:
            yield n


def algebra():
    for x in basis:
        check(co(I, L(x)) == x)
        for y in basis:
            check(co(x, y) == co(y, x))
            for z in basis:
                check(pair(co(x, y), z) == pair(y, co(x, z)))
    # Principal part of the metric variation paired with a multiplier D.
    for n in directions():
        for h in basis:
            hn = mv(h, n)
            ric = mul(F(1, 2), add(sym(hn, n), mul(-dot(n, n), h),
                                      mul(F(-tr(h), 2), sym(n, n))))
            Y = add(ric, mul(F(-tr(ric), 2), I))
            check(mv(Y, n) == (0, 0, 0))
            for d in basis:
                check(pair(d, Y) == dot(n, mv(co(d, h), n)))
    ranks = []
    for diagonal in [(1, 0, 0), (1, -2, 0), (1, -2, 4)]:
        z = mat(lambda i, j: diagonal[i]*I[i][j])
        ranks.append(rank(flat(co(z, h)) for h in basis))
    check(ranks == [3, 4, 6])
    # Endomorphisms T with co(Tx,y) = co(Ty,x) for all x,y.
    rows = []
    for i, j in combinations(range(6), 2):
        for r, s in slots:
            rows.append([int(k == i)*co(b, basis[j])[r][s]
                         - int(k == j)*co(b, basis[i])[r][s]
                         for k in range(6) for b in basis])
    check(rank(rows) == 35)
    print("Cofactor, trace pairing and metric symbol passed on basis pairs.")
    print("Sample cofactor ranks", ranks, "| commuting-map dimension", 36-rank(rows))


def derivatives():
    K = unit[2]
    high, proj = [], []
    cubic, projected, full = [], [], []
    zfirst, zsecond = [], []
    for n in directions():
        trans = [cross(n, e) for e in unit]
        ann = [dot(n, mv(x, n)) for x in basis]
        akn = [dot(K, mv(x, n)) for x in basis]
        for v in trans:
            if any(v):
                h = flat(sym(v, v))
                high.append(tensor(h, ann))
                proj.append(tensor(h, akn))
        cubic.append(tensor(n, ann))
        projected.append(tensor(n, akn))
        for e in unit:
            full.append(tensor(n, [dot(e, mv(x, n)) for x in basis]))
        for out, v in [(zfirst, n), (zsecond, K)]:
            for row in zip(*(flat(co(sym(v, n), x)) for x in basis)):
                out.append(tensor(n, row))
    nt = [36-rank(rows) for rows in (high, high+proj)]
    nd = [18-rank(rows) for rows in (cubic, cubic+projected, full)]
    nz = [18-rank(rows) for rows in (zfirst, zfirst+zsecond)]
    check(nt == [9, 1] and nd == [8, 3, 0] and nz == [3, 0])
    print("Directional tests", len(list(directions())), "| nullities for symmetric tensor maps", nt)
    print("Gradient tensor nullities", nd, "| curvature-offset derivative nullities", nz)

    # Equation (4) with K fixed. Then commute derivatives w.r.t. K itself.
    for n in directions():
        for w in unit:
            D = sym(w, cross(n, K))
            check(dot(n, mv(D, n)) == dot(K, mv(D, n)) == 0)
    def mixed(v):
        w = v[:3]
        dw = [v[i:i+3] for i in (3, 6, 9)]
        for i, j in combinations(axes, 2):
            a = sym(dw[i], cross(unit[j], K))
            b = sym(dw[j], cross(unit[i], K))
            d = sym(w, cross(unit[j], unit[i]))
            yield from flat(add(a, mul(-1, b), mul(2, d)))
        yield dot(K, w)
        for i in axes:
            yield dot(K, dw[i]) + w[i]
    rows = list(zip(*(mixed(tuple(int(i == j) for j in range(12))) for i in range(12))))
    # A single jet can retain one derivative component even with w=0.
    # The difference of ranks counts the independent conditions on w.
    r, r0 = rank(rows), rank([row[3:] for row in rows])
    check((r, r0) == (11, 8))
    print("Clock-gradient compatibility ranks", (r, r0), "| free components of w", 3-(r-r0))


def matrix(values):
    return add(*(mul(v, b) for v, b in zip(values, basis)))


def branches():
    u = matrix((2, -3, 1, -1, 2, 1))
    Y = matrix((-1, 2, 4, 3, -2, 6))
    check(dot(u[0], Y[1]) != dot(Y[0], u[1]))
    k = (1, 3, -2)
    samples = 0
    for eps, c, sigma, d in product((-1, 1), (F(3, 2), -2), (0, F(-1, 3)), (0, F(2, 3))):
        c = F(c)
        X = add(u, mul(sigma, Y))
        P = add(mul(eps/c, L(X)), mul(d, I))
        B = add(mul(sigma, P), mul(c, I))
        # Completely mixed, running representative. Test the one-form on
        # a basis of u,Y increments, plus varying c,d,sigma,lambda.
        lam = F(3, 5)
        dl = F(-2, 7)
        f = flat(mul(lam, P)) + flat(mul(lam, B))
        derivs = []
        for du, dY, dc, dd, ds in ([(v, O, 0, 0, 0) for v in basis]
                                   + [(O, v, 0, 0, 0) for v in basis]
                                   + [(O, O, i, j, l) for i, j, l in unit]):
            dx = add(du, mul(sigma, dY), mul(ds, Y))
            dP = add(mul(eps/c, L(dx)), mul(-eps*dc/c**2, L(X)), mul(dd, I))
            dB = add(mul(sigma, dP), mul(ds, P), mul(dc, I))
            dA = add(mul(dl, P), mul(lam, dP))
            dD = add(mul(dl, B), mul(lam, dB))
            omega = add(co(mul(lam, B), dA), mul(-1, co(mul(lam, P), dD)))
            expected = add(mul(eps, dx), mul(-2*eps*dc/c, X),
                           mul(c*dd-d*dc, I), mul(-ds, co(P, P)))
            check(omega == mul(lam**2, expected))
            derivs.append(flat(dA) + flat(dD))
            samples += 1
        check(rank([f]+derivs[:6]) == 7)
        check(rank([f]+derivs[6:12]) == (7 if sigma else 1))
        check(rank([f]+derivs[:12]) == 7)
        # A nontrivial shift by a(phi), with q' and spatial transport.
        q, dd = 3, F(1, 7)
        a, da = c*d/eps, c*dd/eps
        qp = q+2*da
        check(qp != 0)
        up = add(X, mul(a, I))
        mtilde = F(qp**2, 2) - F(eps*dot(k, k), 4)
        m = mtilde+3*eps*a*a/(2*c)
        raw = -eps/c*Q(X) + d*tr(X) + c*tr(Y) + m
        shifted = -eps/c*Q(up) + c*tr(Y) + mtilde
        check(raw == shifted)
        for ki in k:
            check((c*dd+F(eps*q, 2))*ki + qp*F(-eps*ki, 2) == 0)

    # Curvature-only response from F=q0+c tr u + alpha Q(Y).
    for c, alpha in product((2, -3), (F(-4, 5), 1)):
        f = flat(mul(c, I)) + flat(mul(-alpha, L(Y)))
        check(rank([f] + [flat(O)+flat(mul(-alpha, L(v))) for v in basis]) == 7)
        for dy in basis:
            check(mul(-1, co(mul(c, I), mul(-alpha, L(dy)))) == mul(c*alpha, dy))
    # Doubly zero example, f proportional across its two factors.
    pairs = [flat(L(v))+flat(mul(3, L(v))) for v in (X, *basis)]
    check(rank(pairs) == 6)
    print("Rescaled cofactor differential checks", samples,
          "| both signs, shifts, material flux and curvature-only branch passed.")
    print("Projective span ranks passed for transport, curvature and doubly zero samples.")


def circulation():
    # Theta has indices 0,1. The test C = K cross L yields X_d U =
    # gamma C cross d when d is transverse to C.
    count = 0
    for K in [(1, 0, 0), (1, 2, 3)]:
        for other in [(2, 1, -1), (0, 1, 2)]:
            C = cross(K, other)
            d = cross(K, C)
            check(any(d) and dot(d, C) == dot(d, K) == 0)
            for gamma in (F(-1, 2), F(1, 2)):
                du = tuple(gamma*(dot(d, K)*y - dot(d, other)*x)
                           for x, y in zip(K, other))
                check(du == tuple(gamma*x for x in cross(C, d)))
                check(any(du) and du == tuple(-gamma*x for x in cross(d, C)))
                count += 1
    print("Opposite circulation derivatives", count, "nonzero comparisons.")


def boundary():
    # Section 10. Use g=H^2 to avoid square roots. For H derivatives
    # multiply by sqrt(1 + 2 w z^2), which is strictly positive.
    count = 0
    for z, w in product((F(-3, 2), -1, 0, F(1, 3), 2), (0, F(3, 4), 4)):
        D2 = 1+2*w*z*z
        Bz = 1+3*w*z*z
        Bw = z**3
        check(Bz > 0 and D2 > 0)
        hz_scaled = 2*z*D2 + 2*w*z**3
        hb_scaled = F(hz_scaled, Bz)
        hw_scaled = z**4 - hb_scaled*Bw
        check(hb_scaled == 2*z and hw_scaled == -z**4)
        check(hb_scaled**2*z*z + 4*hw_scaled == 0)
        check((F(-hb_scaled**2, D2) == 0) == (z == 0))
        count += 1
    print("Boundary current and coefficient checks", count, "including the zero locus.")


if __name__ == "__main__":
    algebra()
    derivatives()
    branches()
    circulation()
    boundary()
    print("PASS: finite identities and samples only. See Surface.md for the proof and hypotheses.")
