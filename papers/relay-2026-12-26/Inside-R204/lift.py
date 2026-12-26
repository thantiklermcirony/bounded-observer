"""R204. Exact rational matrix examples. No claim that any physical net supplies them."""

from fractions import Fraction as F
from itertools import combinations, combinations_with_replacement

I = range(4)


def matrix(fn):
    return tuple(tuple(F(fn(i, j)) for j in I) for i in I)


def mul(a, b):
    return matrix(lambda i, j: sum(a[i][k] * b[k][j] for k in I))


def transpose(a):
    return matrix(lambda i, j: a[j][i])


def flat(a):
    return tuple(x for row in a for x in row)


def difference(a, b):
    return matrix(lambda i, j: a[i][j] - b[i][j])


def comm(a, b):
    return difference(mul(a, b), mul(b, a))


def reduce_rows(rows):
    table = [list(map(F, row)) for row in rows]
    pivots = []
    for j in range(len(table[0])):
        i = len(pivots)
        k = next((k for k in range(i, len(table)) if table[k][j]), None)
        if k is None:
            continue
        table[k], table[i] = table[i], table[k]
        p = table[i][j]
        table[i] = [x / p for x in table[i]]
        for k, row in enumerate(table):
            if k != i and row[j]:
                table[k] = [x - row[j] * y for x, y in zip(row, table[i])]
        pivots.append(j)
    return table, pivots


def rank(rows):
    return len(reduce_rows(rows)[1])


def inverse(a):
    rows, pivots = reduce_rows([list(r) + list(s) for r, s in zip(a, identity)])
    assert pivots == list(I)
    return matrix(lambda i, j: rows[i][4 + j])


def conjugate(g, a):
    return mul(mul(g, a), inverse(g))


identity = matrix(lambda i, j: i == j)
eta = matrix(lambda i, j: (1 if i == 0 else -1) * (i == j))
R = tuple(tuple(map(F, row)) for row in [
    [1, 0, 0, 0], [0, '3/5', '-4/5', 0],
    [0, '4/5', '3/5', 0], [0, 0, 0, 1]])
assert mul(transpose(R), mul(eta, R)) == eta
assert rank(difference(R, identity)) == 2
assert sum(R[i][i] for i in I) - 2 == F(6, 5)  # irrational fraction of a turn


def boost(a, b):
    u = [0, a, 0, b]
    assert a * a + b * b == 1
    c, s = F(5, 4), F(3, 4)

    def entry(i, j):
        if not i or not j:
            return c if i == j else s * u[i + j]
        return (i == j) + (c - 1) * u[i] * u[j]

    out = matrix(entry)
    assert mul(transpose(out), mul(eta, out)) == eta
    return out


def lie_basis(rotation, second):
    x = difference(rotation, inverse(rotation))
    seeds = [x, conjugate(second, x), conjugate(inverse(second), x)]
    basis = []
    echelon = {}

    def insert(a):
        row = list(flat(a))
        for j in sorted(echelon):
            if row[j]:
                row = [x - row[j] * y for x, y in zip(row, echelon[j])]
        k = next((j for j, x in enumerate(row) if x), None)
        if k is not None:
            echelon[k] = [x / row[k] for x in row]
            basis.append(a)

    for a in seeds:
        insert(a)
    # Iteration over the growing basis includes all later independent brackets.
    for a in basis:
        for g in seeds:
            insert(comm(a, g))
    assert rank(list(map(flat, basis))) == len(basis)
    return basis


def invariant_equations(r, b):
    equations = []
    for g in (r, b):
        cols = []
        for i, j in combinations_with_replacement(I, 2):
            q = matrix(lambda u, v: (u, v) in ((i, j), (j, i)))
            cols.append(flat(difference(mul(transpose(g), mul(q, g)), q)))
        equations.extend(zip(*cols))
    return equations


B = boost(F(3, 5), F(4, 5))
shear = matrix(lambda i, j: (i == j) + F(1, 1000) * ((i, j) == (0, 1)))
changed = mul(shear, B)
oblique = matrix(lambda i, j: (i == j) + (i + 1) * (j == i + 1))
for name, r, b, expected in [
    ('parallel', R, boost(0, 1), 1),
    ('transverse', R, boost(1, 0), 3),
    ('tilted', R, B, 6),
    ('oblique coordinates', conjugate(oblique, R), conjugate(oblique, B), 6),
    ('shear after tilt', R, changed, 15)
]:
    n = len(lie_basis(r, b))
    nullity = 10 - rank(invariant_equations(r, b))
    print(f'{name:20}  bracket rank {n:2}  invariant symmetric forms {nullity}')
    assert n == expected
    if n == 6:
        assert nullity == 1
    elif n > 6:
        assert nullity == 0

# Central cocycles for the real Lorentz Lie algebra in order J1,J2,J3,K1,K2,K3.
pairs = list(combinations(range(6), 2))


def bracket(i, j):
    a, b = i % 3, j % 3
    if a == b:
        return 0, 0
    sign = 1 if (b - a) % 3 == 1 else -1
    if i >= 3 and j >= 3:
        sign *= -1
    k = 3 - a - b + (3 if (i >= 3) != (j >= 3) else 0)
    return k, sign


def jacobi(i, j, k):
    row = [0] * len(pairs)
    for a, b, c in [(i, j, k), (j, k, i), (k, i, j)]:
        d, coeff = bracket(a, b)
        if d != c and coeff:
            row[pairs.index((min(d, c), max(d, c)))] += coeff if d < c else -coeff
    return row


D = [jacobi(*t) for t in combinations(range(6), 3)]
C = [[bracket(a, b)[1] * (bracket(a, b)[0] == i) for i in range(6)]
     for a, b in pairs]
assert all(sum(row[i] * C[i][j] for i in range(15)) == 0
           for row in D for j in range(6))
assert rank(D) == 9 and rank(C) == 6
print('Central cocycles: 15 coefficients, Jacobi rank 9, coboundary rank 6, H2 dimension 0.')
