"""R170. Exact active Hessians from energy differences, standard library only."""
from fractions import Fraction as Q
from itertools import combinations


def basis(n):
    return [tuple(int(i == j) for i in range(n)) for j in range(n)]


def plus(u, v):
    return tuple(a + b for a, b in zip(u, v))


def scale(c, u):
    return tuple(c * a for a in u)


def dot(u, v):
    return sum(a * b for a, b in zip(u, v))


def mv(M, v):
    return tuple(dot(row, v) for row in M)


def cross(u, v):
    return tuple(u[i-2]*v[i-1] - u[i-1]*v[i-2] for i in range(3))


def mixed(x, w):
    q, p, a, b, d2, d3, b2, b3 = x
    u2, u3, v2, v3, d1, b1 = w
    u, v, D, B = (a, u2, u3), (b, v2, v3), (d1, d2, d3), (b1, b2, b3)
    r, s = q + dot(v, B), p - dot(u, B)
    W = plus(D, cross(u, v))
    def current(q, p, D):
        return plus(plus(scale(q, u), scale(p, v)), cross(D, B))
    assert current(q, p, D) == current(r, s, W)
    return Q(r*r + s*s + sum(dot(z, z) for z in (u, v, W, B)), 2)


def four(x, w):
    q, k, u, v = x[:4], x[4:], w[:4], w[4:]
    def minor(i):
        a, b, c = [j for j in range(4) if j != i]
        return (-1)**i * dot((k[a], k[b], k[c]),
                             cross((u[a], u[b], u[c]), (v[a], v[b], v[c])))
    r = plus(q, tuple(minor(i) for i in range(4)))
    return Q(sum(dot(z, z) for z in (r, k, u, v)), 2)


def K(x):
    q, p, a, b, d2, d3, b2, b3 = x
    return a, b, q, p, b3, -b2, -d3, d2


unit = basis(8)
zero = (0,)*8


def test(H, w, swap):
    # Second difference is the mixed derivative for the active quadratic.
    def F(x):
        return H(x, w) - H(zero, w)
    values = [F(u) for u in unit]
    P = [tuple(F(plus(u,v)) - a - b for v, b in zip(unit, values))
         for u, a in zip(unit, values)]
    def A(x):
        return swap(mv(P, x))
    assert all(A(A(u)) == u for u in unit)
    x = (2, -1, 3, 0, -4, 1, 1, 2)
    g = mv(P, x)
    assert 2*F(x) == dot(x, g)
    assert dot(g, swap(g)) == dot(x, swap(x))
    return P


def pooled(H, m, swap):
    U = basis(m)
    assert test(H, (0,)*m, swap) == unit
    def gap(directions):
        total = 0
        for d in directions:
            for s in (-1,1):
                P = test(H, scale(s,d), swap)
                tr = sum(P[i][i] for i in range(8))
                assert tr >= 8
                total += tr - 8
        return total
    return gap(U), gap([plus(u,v) for u,v in combinations(U, 2)])


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    r = Q(3,2)
    def w(t):
        return r+t, 0, 0, r-t, 0, 0
    P = test(mixed, w(0), K)
    I = (0,0,1,0,2,0,0,0)
    J = (0,0,2,0,-1,0,0,0)
    assert mv(P,I) == scale(Q(1,4),I) and mv(P,J) == scale(4,J)
    assert all(plus(mv(P,mv(P,u)),u) == scale(Q(17,4),mv(P,u)) for u in unit)
    assert mixed(zero,w(1)) - mixed(zero,w(0)) == Q(-3,4)
    print("Mixed example. Stiffness 1/4 and 4. Wave square I. Joint energy change -3/4.")
    assert pooled(mixed, 6, K) == (20,100)
    assert pooled(four, 8, lambda x: x[4:] + x[:4]) == (0,48)
    print("One axis. Mixed shear. 42 backgrounds. Single and paired trace gaps 20, 100.")
    print("One axis. Four-form. 72 backgrounds. Single and paired trace gaps 0, 48.")
    print("PASS")
