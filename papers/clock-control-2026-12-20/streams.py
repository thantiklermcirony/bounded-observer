"""Finite positive streams for a prescribed balanced first difference.

Run with standard Python 3.10+ and assertions enabled. No external data.
Coordinates of the four tables use lower indices, with time row first.
"""
from fractions import Fraction as Q
from itertools import combinations_with_replacement as pairs, product
from math import prod


D = range(3)
V = [(0, 0, 0)]
V += [tuple(s * (i == d) for i in D) for s in (2, 4) for d in D]
V += [tuple(2 * (i != d) for i in D) for d in D]
V += [(2, 2, 2), (1, 1, 1)]  # c = v/8, physical streaming velocity -c
IJ = list(pairs(range(4), 2))
K = list(product(range(1, 4), IJ)) + [(0, ij) for ij in IJ if ij[0] > 0]
J = list(product(range(len(V)), D))


def entry(k, col):
    """512 times the k-th moment produced by the indicated unit slope."""
    t, (i, j) = k
    a, d = col
    q = (8, *V[a])
    return q[i] * q[j] * (V[a][d] if t == 0 else 8 * (t == d + 1))


def inverse(rows):
    """Gauss-Jordan elimination over the rationals, also recording det."""
    n = len(rows)
    I = [[Q(i == j) for i in range(n)] for j in range(n)]
    m = [[Q(a) for a in row] + I[i] for i, row in enumerate(rows)]
    det = Q(1)
    for i in range(n):
        k = next(k for k in range(i, n) if m[k][i])
        m[i], m[k] = m[k], m[i]
        det *= (-1 if k != i else 1) * m[i][i]
        m[i] = [z / m[i][i] for z in m[i]]
        for k in range(n):
            if k != i and m[k][i]:
                m[k] = [a - m[k][i] * b for a, b in zip(m[k], m[i])]
    assert [row[:n] for row in m] == I
    return det, [row[n:] for row in m]


def dot(u, v):
    return sum(a * b for a, b in zip(u, v, strict=True))


def certificate():
    assert len(V) == 12 and len(J) == len(K) == 36
    assert all(min(v) >= 0 and sum(v) <= 6 and dot(v, v) <= 16 for v in V)
    rows = [[entry(k, j) for j in J] for k in K]
    det, inverse_rows = inverse(rows)
    B = [[a * 512 for a in row] for row in inverse_rows]
    # Check every one of the 40 coordinates on all 36 basis inputs.
    for h, (t, ij) in enumerate(K):
        g = [row[h] for row in B]
        for k in K:
            assert sum(entry(k, j) * x for j, x in zip(J, g)) == 512 * (k == (t, ij))
        for i in range(4):
            target = int(t > 0 and ij == tuple(sorted((t, i))))
            assert sum(entry((0, (0, i)), j) * x for j, x in zip(J, g)) == 512 * target
    # Largest stream slope 1-norm when the 36 independent entries lie in [-1,1].
    bound = max(sum(abs(sum(s[d]*B[3*a+d][k] for d in D)) for k in range(36))
                for a in range(12) for s in product((-1, 1), repeat=3))
    print('12 velocities, 36 controls, 40 table entries, 4 conservation equations')
    print('projected determinant', det / 512**36)
    print('all 1440 basis coordinates agree, maximum stream slope bound', bound)
    return B, bound


def finite_box(B, bound, R=1, H=2):
    # Mixed first differences rather than a single basis input.
    raw = [Q((11*i) % 19 - 9, 9) for i in range(36)]
    target = dict(zip(K, raw))
    for j in range(4):
        target[0, (0, j)] = sum(target[i, tuple(sorted((i, j)))] for i in range(1, 4))
    g = [tuple(dot(B[3*a+d], raw) for d in D) for a in range(12)]
    assert max(sum(map(abs, row)) for row in g) <= bound
    eps = Q(1, 2 * (R + 2*H) * bound)
    L = 2*R + 2*H + 1
    periods = (2*L, L, L)
    sites = list(product(*(range(n) for n in periods)))
    near = {p: [tuple((x + (d == i)) % n for i, (x,n) in enumerate(zip(p,periods)))
                for d in D] for p in sites}
    # Two equal halves of a spatial torus carry opposite perturbations.
    def initial(a, p):
        x = tuple(i % L - R for i in p)
        return 1 + (1 if p[0] < L else -1) * eps * (
            dot(g[a], x) - Q(H,8) * dot(g[a], V[a]))
    w = [{p: initial(a, p) for p in sites} for a in range(12)]
    for t in range(-H, H+1):
        assert all(min(f.values()) >= Q(1,2) and sum(f.values()) == len(sites) for f in w)
        for x in product(range(-R,R+1), repeat=3):
            p = tuple(i + R for i in x)
            for i,j in IJ:
                actual = sum((f[p]-1) * (8,*v)[i] * (8,*v)[j] for f,v in zip(w,V)) / 64
                assert actual == eps * sum(y*target[k,(i,j)] for k,y in enumerate((t,*x)))
        if t < H:
            w = [{p: ((8-sum(v))*f[p]+dot(v,[f[z] for z in near[p]]))/8
                  for p in sites} for f,v in zip(w,V)]
    print('periods', periods, 'ticks', 2*H, 'epsilon', eps)
    print('positive weights, constant stream totals, all box stresses verified')


if __name__ == '__main__':
    if not __debug__:
        raise SystemExit('Enable assertions.')
    finite_box(*certificate())
