"""Rank note. Exact constraints bounds and coordinate Ricci checks (Python 3)."""
from fractions import Fraction as Q
from itertools import product

if not __debug__:
    raise RuntimeError("Assertions are required")

# Hyperbolic metric in (C,K) and fibre radius <= 9/8 in the chosen chart.
cosh = 1 / (1-Q(1, 8)**2)
sinh = cosh / 8
assert cosh < Q(102, 100) and sinh*Q(9, 8) < Q(15, 100)
assert (1-Q(15, 100))**2 > Q(1, 2)
assert (Q(102, 100)+Q(15, 100))**2 < 2
op = Q(73, 16**2) * Q(4, 16)
assert op == Q(73, 1024)
psi = 1 / (1-op)
assert psi == Q(1024, 951)
assert 1/(2*psi**4) > Q(37, 100)
print("Rational checks of the launch and intrinsic geometry.")
print("Newton norm bound:", op, "Conformal factor upper bound:", psi)
print("Core lower eigenvalue of Ric(g) in tetrad / epsilon^2 > 37/100")

# Evaluate Ric(h) from the coordinate metric and two derivatives at x=y=0.
# Coordinates x,y,phi,r. Use g_B=(1-K*(x*x+y*y)/2)I, curvature K at zero,
# A=(f*x+p*x*x/2+q*x*y)dy. Then f and gradient (p,q) are arbitrary at zero.
ix = range(4)


def ricci(K, f, p, q, r):
    # Inverse metric is diagonal at the evaluation point.
    inv = [1, 1, 1/r**2, 1]
    dg = dict()  # derivative index, two metric indices
    ddg = dict()

    def put(i, j, a, b, value):
        for l, m in ((i, j), (j, i)):
            for c, d in ((a, b), (b, a)):
                ddg[l, m, c, d] = value

    dg[3, 2, 2] = 2*r
    dg[0, 1, 2] = dg[0, 2, 1] = -r**2*f
    for i, a in product(range(2), repeat=2):
        put(i, i, a, a, -K)
    put(0, 0, 1, 1, -K+2*r**2*f**2)
    put(0, 0, 1, 2, -r**2*p)
    put(0, 1, 1, 2, -r**2*q)
    put(0, 3, 1, 2, -2*r*f)
    put(3, 3, 2, 2, 2)

    def lower(a, b, c, *der):
        table = ddg if der else dg
        return Q(1, 2)*(table.get(der+(b, a, c), 0) + table.get(der+(c, a, b), 0)
                        - table.get(der+(a, b, c), 0))

    G = {(a,b,c): inv[a]*lower(a,b,c) for a,b,c in product(ix, repeat=3)}

    def dG(i, a, b, c):
        return inv[a]*(lower(a, b, c, i) -
                       sum(dg.get((i, a, u), 0)*G[u, b, c] for u in ix))

    frame = [1, 1, 1/r, 1]
    result = {}
    for j, k in product(ix, repeat=2):
        value = sum(dG(i, i, j, k)-dG(k, i, j, i) for i in ix)
        value += sum(G[i,i,u]*G[u,j,k]-G[i,k,u]*G[u,j,i]
                     for i,u in product(ix, repeat=2))
        result[j,k] = frame[j]*frame[k]*value
        assert isinstance(result[j,k], Q)
        # Frame image of nabla of the radial unit field.
        assert G[j,k,3] == (1/r if j == k == 2 else 0)
    return result


def case(K, f, p, q, r):
    M = ricci(K, f, p, q, r)
    t = r**2*f**2/2
    expected = [[K-t, 0, -r*q/2, 0], [0, K-t, r*p/2, 0],
                [-r*q/2, r*p/2, t, 0], [0, 0, 0, 0]]
    assert all(M[i,j] == expected[i][j] for i,j in product(ix, repeat=2))
    det = sum(M[0,i]*(M[1,(i+1)%3]*M[2,(i+2)%3] -
                      M[1,(i+2)%3]*M[2,(i+1)%3]) for i in range(3))
    assert det == (K-t)*((K-t)*t-r**2*(p*p+q*q)/4)
    return det


total = 0
for vals in product((-1, 0, 2), (-1, 0, 2), (0, 1), (0, -2)):
    K, f, p, q = map(Q, vals)
    radii = [Q(1, 2), Q(1), Q(2)]
    minors = [case(K, f, p, q, r) for r in radii]
    if f:
        assert any(minors)
    total += len(minors)
print("Coordinate Ricci, radial shape and minor checks:", total)
det = case(*map(Q, [-1, -1, 0, 0, 1]))
assert det == Q(9, 8)
print("Hyperbolic example at r=1, nonradial Ric(h) minor:", det)
# The two exceptional radii both occur at K=9/2, f=1, df=(2,2).
dets = [case(Q(9,2), Q(1), Q(2), Q(2), Q(r)) for r in (1,2,3)]
assert dets[0] == dets[2] == 0 and dets[1] != 0
print("Two exceptional radii, minors for r=1,2,3:", *dets)
print("These checks do not evolve spacetime.")
