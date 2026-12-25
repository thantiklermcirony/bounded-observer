"""Exact arithmetic checks for Precision.md. Run with ordinary Python 3."""
from fractions import Fraction as Q
from itertools import product
from math import prod

K = Q(1, 4)
ROOTS = [Q(i, 100000) for i in (-23097, -9567, 9567, 23097)]
R = Q(8, 17)


def a(s):
    return (7+2*s)/(1-s)


def b(t):
    return (2+7*t)/(1-t)


def d(x):
    return 1-x*x/200


def target(t, s):
    return d(a(s))*d(b(t))/(a(s)+b(t))


def cheb_bounds(m):
    lower = 4*(K/2)**(2*m)
    upper = lower/(1-K**4)**(2*(m//2))
    return lower, upper


def rel(factor):
    return (factor**2-1)/(factor**2+1)


def min_rank_bounds(tol):
    m = 1
    while cheb_bounds(m)[1] > tol:
        m += 1
    assert m == 1 or cheb_bounds(m-1)[0] > tol
    return m


def invert(m):
    n = len(m)
    z = [row + [Q(i == j) for i in range(n)] for j, row in enumerate(m)]
    for i in range(n):
        h = next(j for j in range(i, n) if z[j][i])
        z[h], z[i] = z[i], z[h]
        z[i] = [x/z[i][i] for x in z[i]]
        for j in range(n):
            if j != i:
                z[j] = [x-z[j][i]*y for x, y in zip(z[j], z[i])]
    inv = [row[n:] for row in z]
    for i, j in product(range(n), repeat=2):
        assert sum(inv[i][p]*m[p][j] for p in range(n)) == (i == j)
    return inv


def witness():
    rows = [-K, -Q(1, 6), Q(0), Q(1, 6), K]
    cols = [-K, -K/2, K/2, K]
    m = [[target(t, s) for s in cols]+[Q(1)] for t in rows]
    inv = invert(m)
    # Exact last column cannot be perturbed. Only four unknown coefficients
    # enter the error product |inv| [M[:,:4],0].
    bound = max(sum(abs(row[j])*sum(m[j][:-1]) for j in range(5)) for row in inv[:4])
    assert 1/bound > Q(177, 10**8)
    print("Five reverse starts b:", ", ".join(str(b(t)) for t in rows))
    print("Four reverse finishes a:", ", ".join(str(a(s)) for s in cols))
    print("Augmented inverse threshold 1/L =", 1/bound)
    print("Relative error needed to lose rank 5 >= %.9f ppm" % float(10**6/bound))


def check_checkerboard(sites, roots):
    n = len(sites)
    m = [[1/(1-s*t) for t in sites] for s in sites]
    inv = invert(m)
    den = [prod(1-z*s for z in sites) for s in sites]
    diff = [prod(s-z for z in sites if z != s) for s in sites]
    vec = [prod(1-z*s for z in roots)/abs(g) for s, g in zip(sites, diff)]
    err = [abs(prod((s-z)/(1-z*s) for z in roots)) for s in sites]
    for i, j in product(range(n), repeat=2):
        assert inv[i][j] == den[i]*den[j]*m[i][j]/(diff[i]*diff[j])
        assert (-1)**(i+j)*inv[i][j] > 0
    for i in range(n):
        assert vec[i] == sum(abs(inv[i][j])*err[j]*m[j][l]*err[l]*vec[l]
                             for j, l in product(range(n), repeat=2))


def rational_upper():
    p, q = ROOTS[-1], ROOTS[-2]
    maximum = max(p*p*q*q, (K*K-p*p)*(K*K-q*q), (p*p-q*q)**2/4)
    error = (maximum/((1-p*p*K*K)*(1-q*q*K*K)))**2
    assert error < Q(241, 10**9)
    print("Rational four-root construction <= %.9f ppm" % float(10**6*error))
    return error


def basis(u):
    z = Q(1)
    values = []
    for root in ROOTS:
        values.append(z/(1-root*u))
        z *= (u-root)/(1-root*u)
    return values, z


def dot(x, y):
    return sum(i*j for i, j in zip(x, y))


def instrument(error):
    c = [(1+K*K)/(1-K*K)*R**i for i in range(1, 4)]
    h = sum(c)
    vertices = [[-z for z in c]] + [[(2*h if i == j else 0)-z for i, z in enumerate(c)]
                                    for j in range(3)]
    uniform = (1+K*K)**2/(1-K*K)**3*(R**2/(1-R**2)+(R/(1-R))**2/2)
    assert uniform < 1
    assert dot(c, c)/(1-K*K)**2 < 1
    assert max(sum(abs(p)*q for p, q in zip(v, c))/(1-K*K) for v in vertices) <= uniform
    print("All-degree simplex absolute dot product bound <= %.9f" % float(uniform))
    grid = [Q(i, 32) for i in range(-8, 9)]
    for t, s in product(grid, repeat=2):
        aa, bb = a(s), b(t)
        g = target(t, s)
        assert aa > bb > 0 and d(aa) >= Q(1, 2) and d(bb) >= Q(1, 2)
        assert 1/g == (aa**2/d(aa)-bb**2/d(bb))/(aa-bb)
        assert 1-s*t == 9*(aa+bb)/((aa+2)*(bb+7))
        assert (aa+1)/(22*d(aa)) <= 1
        assert aa/(22*d(aa))*22/d(bb) + 1/(22*d(aa))*22*bb/d(bb) == 1/g
        qt, rt = basis(t)
        qs, rs = basis(s)
        wt = [1-z*z for z in ROOTS]
        u = d(bb)*qt[0]/(bb+7)
        v = 9*d(aa)*wt[0]*qs[0]/(aa+2)
        x = [z/qt[0] for z in qt[1:]]
        y = [z*w/(qs[0]*wt[0]) for z, w in zip(qs[1:], wt[1:])]
        assert 0 < u <= 1 and 0 < v <= Q(4, 3)
        assert all(abs(z) <= bound for z, bound in zip(x, c))
        assert all(abs(z) <= bound/(1-K*K) for z, bound in zip(y, c))
        assert dot(x, x) <= 1 and dot(y, y) <= 1
        weights = [(z+w)/(2*h) for z, w in zip(x, c)]
        probs = [1-u, u*(1-sum(weights))]+[u*w for w in weights]
        scores = [Q(0)]+[v*(1+dot(vertex, y)) for vertex in vertices]
        assert len(probs) == 5 and sum(probs) == 1 and min(probs) >= 0
        assert min(scores) >= 0 and max(scores) <= Q(8, 3)
        assert dot(probs, scores) == u*v*(1+dot(x, y)) == g*(1-rt*rs)
        assert abs(rt*rs) <= error
    print("Classical probabilities and scores, quantum Bloch bounds and means:", len(grid)**2, "pairs")


def main():
    if not __debug__:
        raise RuntimeError("Assertions required")
    print("m     Chebyshev relative error lower and upper")
    for m in range(1, 10):
        lower, upper = cheb_bounds(m)
        print("%d     %.10g   %.10g" % (m, float(lower), float(upper)))
    for n in (3, 6, 9, 12, 15):
        print("Tolerance 1e-%d needs rank %d" % (n, min_rank_bounds(Q(1, 10**n))))
    w = 1+Q(1, 10**6)
    assert min_rank_bounds(rel(w)) == 4
    assert rel(w**8) < cheb_bounds(3)[0]
    print("Raw 1 ppm per reading and per fit, both normalized: %.9f ppm allowance" %
          float(10**6*rel(w**8)))
    witness()
    for m in range(1, 11):
        sites = [K*(2*i-m)/m for i in range(m+1)]
        roots = [(s+t)/2 for s, t in zip(sites, sites[1:])]
        check_checkerboard(sites, roots)
    print("Alternating inverse and interpolation identity: 10 rational tests")
    instrument(rational_upper())
    print("PASS. All tests use exact rational arithmetic before display.")


if __name__ == "__main__":
    main()
