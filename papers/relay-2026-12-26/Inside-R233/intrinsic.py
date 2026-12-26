"""R233. Exact finite checks accompanying the continuous argument in Intrinsic.md."""
from fractions import Fraction as Q
from itertools import combinations, combinations_with_replacement as cwr, product
from math import comb


def rref(matrix):
    a = [list(map(Q, row)) for row in matrix]
    m, n = len(a), len(a[0])
    r = 0
    for j in range(n):
        if r == m:
            break
        k = next((k for k in range(r, m) if a[k][j]), None)
        if k is None:
            continue
        a[r], a[k] = a[k], a[r]
        d = a[r][j]
        a[r] = [x/d for x in a[r]]
        for k in range(m):
            if k != r and a[k][j]:
                d = a[k][j]
                a[k] = [u - d*v for u, v in zip(a[k], a[r])]
        r += 1
    return a, r


def rank(matrix):
    return rref(matrix)[1]


def inverse(matrix):
    n = len(matrix)
    eye = [[int(i == j) for j in range(n)] for i in range(n)]
    rows, r = rref([matrix[i]+eye[i] for i in range(n)])
    assert r == n and [row[:n] for row in rows] == eye
    return [row[n:] for row in rows]


def mv(matrix, v):
    return [sum(x*y for x, y in zip(row, v)) for row in matrix]


axes = range(3)
pairs = list(cwr(axes, 2))
triples = list(cwr(axes, 3))
faces = [(1, 2), (2, 0), (0, 1)]


def pair(i, j):
    return tuple(sorted((i, j)))


def delta(i, j):
    return int(i == j)


def curvature(D):
    # Twice the linearized tangential curvature at fixed metric and connection.
    def d(i, j, k, l):
        return D.get((pair(i, j), pair(k, l)), 0)
    def R(i, j, k, l):
        return d(i, l, j, k)+d(j, k, i, l)-d(i, k, j, l)-d(j, l, i, k)
    return [R(*faces[i], *faces[j]) for i, j in pairs]


def geometry():
    # Cubic changes of spatial coordinates at identity, with lower jets fixed.
    h_slots = list(product(pairs, repeat=2))
    gauge = []
    for r, triple in product(axes, triples):
        def c(i, j, k, l):
            return delta(i, r)*delta(tuple(sorted((j, k, l))), triple)
        D = {(p, q): c(*p, *q)+c(*reversed(p), *q) for p, q in h_slots}
        assert curvature(D) == [0]*6
        gauge.append([D[key] for key in h_slots])
    ranks = rank(gauge), rank([curvature({s: 1}) for s in h_slots])
    assert ranks == (30, 6) and sum(ranks) == len(h_slots)
    print("Spatial metric second derivatives: gauge rank, curvature rank =", *ranks)
    mixed = []
    jets = []
    for ab, k in product(pairs, axes):
        # Codazzi, B_{i,(jl)} = D_j K_il - D_l K_ij.
        def DK(i, l, j):
            return delta(ab, pair(i, l))*delta(k, j)
        B = [[DK(i, l, j)-DK(i, j, l) for j, l in faces] for i in axes]
        assert sum(B[i][i] for i in axes) == 0
        mixed.append(sum(B, []))
        jets.append([-2*B[2][1], B[1][1]-B[2][2], 2*B[1][2]])
    assert rank(mixed) == 8 and rank(jets) == 3
    print("Codazzi rank, transverse boost rank =", rank(mixed), rank(jets))


def cross(u, v):
    return tuple(u[i]*v[j]-u[j]*v[i] for i, j in faces)


def square(u):
    return [u[i]*u[j] for i, j in pairs]


def hessian():
    generators = [tuple(delta(i, j) for j in axes) for i in axes]
    generators += [tuple(a+b for a, b in zip(u, v))
                   for u, v in combinations(generators, 2)]
    assert rank([square(u) for u in generators]) == 6
    normals = set()
    for u, v in combinations(generators, 2):
        n = cross(u, v)
        if next(z for z in n if z) < 0:
            n = tuple(-x for x in n)
        normals.add(n)
    # Reconstruct all Hessian tests using the transverse pairs of each normal.
    def in_plane(n):
        return [square(u) for u in generators if not sum(x*y for x, y in zip(n, u))]
    def test(a, b):
        return [a[i]*b[j]+(i != j)*a[j]*b[i] for i, j in cwr(range(6), 2)]
    tests = [test(a, b) for n in normals for a, b in cwr(in_plane(n), 2)]
    assert rank(tests) == 21
    print("Transverse plane normals =", sorted(normals))
    print("Symmetric Hessian constraints: rank", rank(tests), "of", comb(7, 2))


def gas():
    # Positive geodesic streams. The velocities need only be timelike locally.
    V = [(0, 0, 0)]
    V += [tuple(s*Q(delta(j, i), 4) for i in axes)
          for j in axes for s in (1, -1)]
    V += [tuple(Q(delta(j, i)+delta(k, i), 4) for i in axes)
          for j, k in combinations(axes, 2)]
    assert all(sum(x*x for x in v) < 1 for v in V)
    M = list(map(list, zip(*([1]+list(v)+square(v) for v in V))))
    inv = inverse(M)
    base = [1, 1, 3, 1, 3, 1, 3, 1, 1, 1]
    T = mv(M, base)
    assert T[:4] == [16, 0, 0, 0]
    margin = min(base)
    for j in range(4, 10):
        for sign in (-1, 1):
            diff = [Q(sign*delta(i, j), 64) for i in range(10)]
            d = [a+b for a, b in zip(base, mv(inv, diff))]
            margin = min(margin, min(d))
            assert mv(M, d) == [a+b for a, b in zip(T, diff)]
    assert margin > 0
    print("Stream moment rank =", rank(M), "initial energy =", T[0])
    print("12 pressure swaps at fixed flux, minimum stream weight =", margin)
    for sdot in (0, Q(1, 6)):
        energy = 3 + 3*sdot
        weights = [energy*w/16 for w in base]
        assert mv(M, weights)[:4] == [energy, 0, 0, 0]
        print("Quadratic control, h=I, K=h, s=1, sdot =", sdot, "energy =", energy)


if __name__ == "__main__":
    geometry()
    hessian()
    gas()
