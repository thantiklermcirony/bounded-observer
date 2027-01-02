"""Exact finite certificate for ThirtyEight.md. Python 3.11, standard library."""
from itertools import combinations, combinations_with_replacement, product
from math import isqrt, prod

P = 1009
assert all(P % k for k in range(2, isqrt(P) + 1))

# Each triple p specifies the timelike covector (16, *p).
POINTS = (
    (-4, -6, 0), (-5, 7, 6), (7, 4, -2), (-5, 7, -8),
    (4, 5, -8), (6, 0, -1), (-5, 2, -8), (-8, -8, -8),
    (4, -2, 5), (-8, 8, -1), (6, 7, -1), (3, -1, -1),
    (6, 1, -8), (5, -5, -3), (1, -5, 2), (8, 5, 8),
    (-2, 1, 1), (7, 8, 4), (-7, 7, -1), (4, 5, -3),
    (3, 3, -6), (6, 8, -5), (-3, 8, 4), (3, 7, -8),
    (7, -7, 1), (4, -3, -3), (8, -1, -8), (-2, -1, 4),
    (8, 3, 3), (6, 0, -8), (4, 8, -4), (8, -2, 5),
    (-7, 7, 3), (-2, 8, 5), (7, 3, 5), (3, -8, 2),
    (6, -8, -1), (-3, -3, -6),
)
pairs = list(combinations_with_replacement(range(4), 2))
spatial = [(i, j) for i, j in pairs if i]
edges = list(combinations(range(4), 2))


def powers(degree):
    return [u for u in product(range(degree + 1), repeat=4) if sum(u) == degree]


def shifted(u, i, step=1):
    return u[:i] + (u[i] + step,) + u[i+1:]


quintics = powers(5)
column = {(a, u): k for k, (a, u) in enumerate(product(pairs, quintics))}
assert len(column) == 560


def constraints():
    # One row for the coefficient of xi**u in component i of M(xi) xi.
    for i, u in product(range(4), powers(6)):
        yield {column[tuple(sorted((i, j))), shifted(u, j, -1)]: 1
               for j in range(4) if u[j]}


def evaluate(x, pair):
    return {column[pair, u]: prod(t**k for t, k in zip(x, u)) for u in quintics}


def witnesses():
    # Integer columns xi**u [(A xi)(B xi)^T + (B xi)(A xi)^T].
    def skew(a):
        i, j = a
        return [(i, j, 1), (j, i, -1)]

    for a, b in combinations_with_replacement(edges, 2):
        for u in powers(3):
            w = {}
            for (i, r, s), (j, t, v) in product(skew(a), skew(b)):
                k = column[tuple(sorted((i, j))), shifted(shifted(u, r), t)]
                w[k] = w.get(k, 0) + (1 + int(i == j)) * s * v
            yield w


class Echelon:
    """Reduce incoming integer rows modulo P. Retain the first independent rows."""
    def __init__(self):
        self.basis = {}
        self.diagonal = 1

    def push(self, integer_row):
        row = {k: v % P for k, v in integer_row.items() if v % P}
        while row:
            i = min(row)
            a = row[i]
            if i not in self.basis:
                inv = pow(a, -1, P)
                self.basis[i] = {j: v*inv % P for j, v in row.items()}
                self.diagonal = self.diagonal*a % P
                return True
            for j, v in self.basis[i].items():
                value = (row.get(j, 0) - a*v) % P
                if value:
                    row[j] = value
                else:
                    row.pop(j, None)
        return False

    def determinant(self):
        # Sorting retained rows by leading column makes the matrix triangular.
        assert set(self.basis) == set(range(len(column)))
        sign = (-1)**sum(a > b for a, b in combinations(self.basis, 2))
        return sign*self.diagonal % P


def main():
    if not __debug__:
        raise RuntimeError('Run without -O so checks are active.')
    assert len(set(POINTS)) == len(POINTS) == 38
    margin = min(16**2 - sum(t*t for t in p) for p in POINTS)
    assert margin > 0
    print('Distinct future timelike covectors', len(POINTS), 'minimum squared norm', margin)
    rows = list(constraints())
    assert len(rows) == 336
    pivots = Echelon()
    for row in rows:
        if not pivots.push(row):
            raise AssertionError('dependent constraint')
    print('Constraint rank modulo', P, len(pivots.basis), 'of', len(column), 'columns')

    check = Echelon()
    count = 0
    for w in witnesses():
        count += 1
        # This entire matrix product is over Z, before modular reduction.
        assert all(sum(v*w.get(k, 0) for k, v in row.items()) == 0 for row in rows)
        check.push(w)
    assert count == 420 and len(check.basis) == 224
    print('Integer kernel columns', count, 'all products zero, rank modulo', P, len(check.basis))
    print('Orientations  Joint rank  Remaining dimension')
    selected = []
    for m, p in enumerate(POINTS, 1):
        for pair in spatial:
            if pivots.push(evaluate((16, *p), pair)):
                selected.append((m, pair))
        r = len(pivots.basis)
        assert r == min(336 + 6*m, 560)
        if m in (1, 10, 20, 30, 36, 37, 38):
            print(f'{m:12}  {r:10}  {560-r:19}')
    assert len(selected) == 224 and len(pivots.basis) == 560
    last = [pair for m, pair in selected if m == 38]
    determinant = pivots.determinant()
    print('Kept all rows through normal 37, then entries', last, 'of normal 38')
    print('560 by 560 minor determinant modulo', P, determinant)
    assert last == [(1, 1), (1, 2)] and determinant == 384
    print('All checks passed')


if __name__ == '__main__':
    main()

