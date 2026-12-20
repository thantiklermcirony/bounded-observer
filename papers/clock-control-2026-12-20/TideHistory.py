"""Exact local checks for TideHistory.md. Python 3.9+, no dependencies.

Represent a real exponential mode by its derivative covector k (no factor
of i). Products add k. The integral of a product against a test variation
requires replacing the latter's derivatives by minus the sum, exactly the
adjoint integration by parts. Never impose a field equation on the test.
"""
from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement, product, permutations

D = range(4)
eta = (-1, 1, 1, 1)
pairs = list(combinations(D, 2))
components = list(combinations_with_replacement(D, 2))


def matrix(f):
    return [[f(i, j) for j in D] for i in D]


def unit(i, j):
    return matrix(lambda a, b: int((a, b) in ((i, j), (j, i))))


def metric(i, j):
    return eta[i] * (i == j)


def pair_matrix(C):
    # Rows and columns are sorted index pairs. Raise the final pair.
    return [[eta[c]*eta[d]*C(a, b, c, d) for c, d in pairs]
            for a, b in pairs]


def trace3(A, B, C):
    return sum(A[i][j]*B[j][k]*C[k][i] for i, j, k in product(range(6), repeat=3)
               if A[i][j] and B[j][k] and C[k][i])


def det(H):
    n = range(len(H))
    accum = 0
    for perm in permutations(n):
        term = (-1)**sum(perm[i] > perm[j] for i, j in combinations(n, 2))
        for i in n:
            term *= H[i][perm[i]]
        accum += term
    return accum


def curvature(k, h):
    # Covariant metric variation h and linearized tensors at flat metric.
    def R(a, b, c, d):
        return F(1, 2)*(k[c]*k[b]*h[a][d] + k[d]*k[a]*h[b][c]
                        - k[c]*k[a]*h[b][d] - k[d]*k[b]*h[a][c])

    return decompose(R)


def decompose(R):
    ric = matrix(lambda b, d: sum((eta[a]*R(a, b, a, d) for a in D), F(0)))
    scalar = sum(eta[a]*ric[a][a] for a in D)

    def C(a, b, c, d):
        return R(a, b, c, d) - (
            metric(a, c)*ric[b][d] - metric(a, d)*ric[b][c]
            - metric(b, c)*ric[a][d] + metric(b, d)*ric[a][c]
        )/2 + scalar*(metric(a, c)*metric(b, d)-metric(a, d)*metric(b, c))/6

    return ric, pair_matrix(C)


def operator(k):
    # The proposed K_ab on a scalar mode with derivative covector k.
    t, x, y, z = k
    assert not x and not y
    p = -4*(t*t-z*z)
    return [[8*z*z, 0, 0, 8*t*z], [0, p, 0, 0],
            [0, 0, p, 0], [8*t*z, 0, 0, 8*t*t]]


def scaled(c, h):
    return matrix(lambda a, b: c*h[a][b])


def pair_check(p, q, plus, cross, direction):
    # Pulse 1 travels in +z. Pulse 2 travels in direction (+1 or -1).
    h = [[0]*4, [0, plus, cross, 0], [0, cross, -plus, 0], [0]*4]
    assert plus**2+cross**2 == 1
    k1, k2 = (p, 0, 0, -p), (q, 0, 0, -direction*q)
    k = tuple(a+b for a, b in zip(k1, k2))
    zero = matrix(lambda i, j: 0)
    r1, A = curvature(k1, h)
    r2, B = curvature(k2, h)
    assert r1 == r2 == zero
    K = zero if direction == 1 else scaled(p*p*q*q, operator(k))
    assert sum(eta[i]*K[i][i] for i in D) == 0
    assert all(sum(eta[i]*k[i]*K[i][j] for i in D) == 0 for j in D)

    for i, j in components:
        _, V = curvature(tuple(-a for a in k), unit(i, j))
        # Mixed third variation of 8 tr(C^3). Cyclicity leaves two orders.
        mixed = 24*(trace3(A, B, V)+trace3(B, A, V))
        # delta g^ij = -eta^ii eta^jj delta g_ij, count off-diagonal twice
        assert mixed == -(1+(i != j))*eta[i]*eta[j]*K[i][j]

    if direction == -1:
        dh = scaled(-p*q*F(1, 2), operator(k))
        assert curvature(k, dh)[0] == scaled(-1, K)
    return K


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    pols = [(1, 0), (0, 1), (F(3, 5), F(-4, 5))]
    rates = [(1, 1), (1, -1), (F(-2, 3), F(5, 7)), (3, 8)]
    checks = 0
    for (p, q), (a, b), d in product(rates, pols, (-1, 1)):
        pair_check(p, q, a, b, d)
        checks += 1
    print(f"{checks} mode pairs, {checks*10} metric variations, "
          f"{checks//2} induced Ricci tensors checked exactly")

    # sin u sin v = -sum_{p,q=+-1} p q exp(i(p u+q v))/4.
    # Homogeneous degree six in derivatives gives another factor i^6=-1.
    modes = {(p+q, q-p): scaled(F(p*q, 4), pair_check(p, q, 1, 0, -1))
             for p, q in product((-1, 1), repeat=2)}
    node = matrix(lambda i, j: sum(K[i][j] for K in modes.values()))
    harmonics = {k: -K[0][0] for k, K in modes.items() if K[0][0]}
    assert harmonics == {(0, 2): 8, (0, -2): 8}
    assert node == matrix(lambda i, j: (-16, -16, -16, 16)[i]*(i == j))
    print("sine node K_ab / omega^6 = diag(" +
          ", ".join(str(node[i][i]) for i in D) + ")")
    print("sine node R00 / (lambda epsilon^2 omega^6) at leading order =", -node[0][0])

    print("R00 sine overlap at leading order: 16 cos(2 omega z) in the same units")

    # Purely electric unit Schwarzschild tide, radial axis x.
    # C_0i0i = E_i and C_ijij = E_i + E_j for diagonal trace-free E.
    E = (0, -2, 1, 1)
    S = pair_matrix(lambda a, b, c, d: (E[a]+E[b])*((a, b) == (c, d)))
    assert 8*trace3(S, S, S) == 96
    print("Schwarzschild J / (M/r^3)^3 =", 8*trace3(S, S, S))
    # Fourth derivative principal part: only the two-derivative part of
    # each linearized C matters in the quadratic action for the variation.
    # Basis of spatial traceless accelerations (xx,yy,xy,xz,yz), then the trace.
    basis = [matrix(lambda a, b: int(a == b == i) - int(a == b == 3)) for i in (1, 2)]
    basis.extend([unit(1, 2), unit(1, 3), unit(2, 3)])
    basis.append(matrix(lambda a, b: int(a == b and a > 0)))
    vectors = [curvature((1, 0, 0, 0), Q)[1] for Q in basis]
    H = [[12*(trace3(S, V, W)+trace3(S, W, V)) for W in vectors] for V in vectors]
    assert H[-1] == [0]*6 and all(row[-1] == 0 for row in H)
    block = [row[:-1] for row in H[:-1]]
    assert block == [[3,-3,0,0,0], [-3,-6,0,0,0], [0,0,3,0,0],
                     [0,0,0,3,0], [0,0,0,0,-6]]
    assert det(block) == 1458
    print("electric tide: spatial acceleration quadratic form, trace null, "
          f"traceless block determinant {det(block)} at unit tide")

    # Four distinct curvature ratios suffice for a homogeneous cubic identity.
    for u, v in ((1, 0), (0, 1), (1, 1), (-3, 2)):
        def tensor(a, b, c, d):
            if (a//2 == b//2 == c//2 == d//2):
                return (u, v)[a//2]*(metric(a, c)*metric(b, d)-metric(a, d)*metric(b, c))
            return 0

        ric, T = decompose(tensor)
        assert ric == matrix(lambda i, j: (u, v)[i//2]*metric(i, j))
        assert 8*trace3(T, T, T) == F(4, 9)*(u+v)**3
    print("product of two constant-curvature surfaces: J = 4 (k1 + k2)^3 / 9")
