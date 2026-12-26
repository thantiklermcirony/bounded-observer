"""R230. Algebra checks for the independent regularity route in Twist.md."""
from fractions import Fraction as F
from itertools import product, permutations, combinations_with_replacement
from math import prod
from random import Random


def rank(m):
    m = [list(map(F, row)) for row in m]
    n = 0
    for j in range(len(m[0])):
        i = next((i for i in range(n, len(m)) if m[i][j]), None)
        if i is None:
            continue
        m[n], m[i] = m[i], m[n]
        p = m[n][j]
        for i in range(n + 1, len(m)):
            a = m[i][j] / p
            m[i] = [x - a * y for x, y in zip(m[i], m[n])]
        n += 1
    return n


N = range(3)
I = range(4)
sig = (1, -1, -1, -1)
pairs = [(0, 1), (0, 2), (0, 3), (2, 3), (3, 1), (1, 2)]
space = list(combinations_with_replacement(N, 2))


def matrix(f):
    return [[f(i, j) for j in N] for i in N]


def sym(v):
    return matrix(lambda i, j: v[space.index(tuple(sorted((i, j))))])


def tr(a):
    return sum(a[i][i] for i in N)


def dot(a, b):
    return sum(a[i][j] * b[i][j] for i, j in product(N, repeat=2))


def blocks(a, b, c):
    r = {}
    for k, (i, j) in enumerate(pairs):
        for l, (p, q) in enumerate(pairs):
            m = ((a, b), (list(zip(*b)), c))[k // 3][l // 3]
            v = m[k % 3][l % 3]
            r[i, j, p, q] = r[j, i, q, p] = v
            r[j, i, p, q] = r[i, j, q, p] = -v

    def R(i, j, p, q):
        return r.get((i, j, p, q), 0)

    assert all(R(i, j, p, q) + R(i, p, q, j) + R(i, q, j, p) == 0
               for i, j, p, q in product(I, repeat=4))
    ric = [[sum(sig[k]*R(k, i, k, j) for k in I) for j in I] for i in I]
    scalar = sum(sig[k]*ric[k][k] for k in I)
    q = sum(sig[i]*sig[j]*ric[i][j]**2 for i, j in product(I, repeat=2))
    sq = sum(prod(sig[i] for i in t)*v**2 for t, v in r.items())
    pn = 0
    for t in permutations(I):
        sign = (-1)**sum(i > j for k, i in enumerate(t) for j in t[k+1:])
        i, j, p, s = t
        pn += sign*sum(sig[k]*sig[l]*R(i, j, k, l)*R(p, s, k, l) for k, l in pairs)
    return [scalar, pn, sq - 4*q + scalar**2, q]


def check(a, b, c):
    scalar, pn, euler, q = blocks(a, b, c)
    d = matrix(lambda i, j: c[i][j] - a[i][j])
    l = matrix(lambda i, j: c[i][j] + a[i][j])
    s = matrix(lambda i, j: F(b[i][j]+b[j][i], 2))
    w = matrix(lambda i, j: b[i][j] - s[i][j])
    assert tr(b) == 0 and scalar == 2*tr(d) and pn == 8*dot(d, s)
    assert q == dot(l, l)+tr(d)**2-4*dot(w, w)
    assert euler == -8*(dot(a, c)+dot(b, list(zip(*b))))
    assert euler == 2*dot(d, d)-8*dot(s, s)-2*q+2*tr(d)**2
    basis = [sym([int(i == j) for i in range(6)]) for j in range(6)]
    columns = []
    for h in basis:
        j = [-2*tr(h), -8*dot(s, h), -8*dot(c, h), 2*(dot(l, h)-tr(d)*tr(h))]
        m, p = [blocks(matrix(lambda u, v: a[u][v]+t*h[u][v]), b, c) for t in (-1, 1)]
        assert [F(y-x, 2) for x, y in zip(m, p)] == j
        assert m[3]+p[3]-2*q == 2*(dot(h, h)+tr(h)**2)
        columns.append(j)
    if rank(columns) == 4:
        rows = []
        for i, j in combinations_with_replacement(range(6), 2):
            u, v = columns[i], columns[j]
            h, k = basis[i], basis[j]
            row = [2*(dot(h, k)+tr(h)*tr(k))]
            row.extend(u[m]*v[n] + (m != n)*u[n]*v[m]
                       for m, n in combinations_with_replacement(I, 2))
            rows.append(row)
        assert len(rows) == 21 and rank(rows) == 11
        return True
    return False


def line(t):
    # g_00 = f(x), transverse distance x. Derivatives at zero,
    # given as factorial-normalized Taylor coefficients.
    eps = F(1, t*t)
    f = [F(1), F(0), F(0), F(0), F(t, 24)]
    fp = [(j+1)*f[j+1] for j in range(4)]
    fpp = [(j+1)*fp[j+1] for j in range(3)]
    def mul(x, y):
        return [sum(x[k]*y[i-k] for k in range(i+1)) for i in range(3)]
    inv = [1/f[0], -f[1]/f[0]**2, f[1]**2/f[0]**3-f[2]/f[0]**2]
    r = [x-y/2 for x, y in zip(mul(fpp, inv), mul(mul(fp, fp), mul(inv, inv)))]
    assert r[:2] == [0, 0] and r[2] == F(t, 2)
    extra = -4*r[2]
    assert extra == -2*t
    return eps, 1/F(t**3), extra


def smooth(width):
    # Exact first variation at f=1 of E_00 for the R^2 action.
    # k_00 = width^2 (x/width)^4 / 24 on the detector.
    def dx(poly):
        return [(j+1)*v for j, v in enumerate(poly[1:])]
    k = [0, 0, 0, 0, 1/(24*width**2)]
    delta_r = dx(dx(k))
    delta_e = [-2*v for v in dx(dx(delta_r))]
    assert delta_e == [-2/width**2]  # constant on the profile
    assert delta_r[-1]*width**2 == F(1, 2)
    return width, delta_e[0], delta_e[0]*width**2


if __name__ == '__main__':
    rng = Random(230)
    total = 0
    for _ in range(20):
        def rand():
            return rng.randrange(-4, 5)
        a = sym([rand() for i in space])
        b = matrix(lambda i, j: rand())
        b[2][2] -= tr(b)
        c = sym([rand() for i in space])
        total += check(a, b, c)
    assert total > 0
    print("20 algebraic curvature tests passed. RPGQ contractions, Bianchi, Jacobian, Q Hessian.")
    print(total, "jets with rank 4. Each gave rank 11 for 21 acceleration Hessian entries.")
    print("R^2 line example. width, curvature scale, extra E_00:")
    for t in (2, 4, 8, 16, 32):
        print(*line(t))
    print("R^2 smooth support. width, signed response, width^2 times response:")
    for t in (2, 4, 8, 16, 32):
        print(*smooth(F(1, t)))
