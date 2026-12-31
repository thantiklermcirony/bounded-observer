"""Exact Jordan generation from mixed states. Run with Python 3.9+.

Matrices are square tuples of rows of Gaussian integers (real, imaginary).
A seed M represents M / tr(M). Nonzero scalar factors do not affect real
Jordan spans, so the rank computation works directly with these numerators.
No identity matrix is adjoined. Squared distances use normalized states.
"""

from fractions import Fraction
from math import gcd


def diagonal(entries):
    return tuple(tuple((x if i == j else 0, 0) for j in range(len(entries)))
                 for i, x in enumerate(entries))


def seeds(m, twisted=True):
    """D and 4I + A. In dimension two keep the two edges in separate states."""
    D = diagonal(range(1, m + 1))
    B = [list(row) for row in diagonal([4] * m)]
    for j in range(m - 1):
        B[j][j + 1] = B[j + 1][j] = (1, 0)
    result = [D]
    if m == 2:
        result.append(tuple(map(tuple, B)))
        B = [list(row) for row in diagonal([4] * m)]
    B[-1][0] = (0, 1) if twisted else (1, 0)
    B[0][-1] = (0, -1) if twisted else (1, 0)
    return result + [tuple(map(tuple, B))]


def trace(X):
    return sum(row[i][0] for i, row in enumerate(X))


def dephase(X):
    return diagonal([row[i][0] for i, row in enumerate(X)])


def transpose(X):
    return tuple(zip(*X))


def distance2(X, Y):
    """Squared Hilbert-Schmidt distance between trace-normalized matrices."""
    a, b = trace(X), trace(Y)
    numerator = sum((b * x - a * y) ** 2
                    for u, v in zip(X, Y) for z, w in zip(u, v)
                    for x, y in zip(z, w))
    return Fraction(numerator, (a * b) ** 2)


def coordinates(X):
    """Real coordinates on Hermitian matrices. Check Hermiticity exactly."""
    row = []
    for i in range(len(X)):
        x, y = X[i][i]
        assert y == 0
        row.append(x)
        for j in range(i):
            x, y = X[i][j]
            assert X[j][i] == (x, -y)
            row.extend((x, y))
    return row


def check_seed(X):
    coordinates(X)
    # Strict diagonal dominance with positive diagonal implies positivity.
    for i, row in enumerate(X):
        assert row[i][0] > sum(abs(x) + abs(y) for j, (x, y) in enumerate(row)
                               if i != j)


def jordan(X, Y):
    """XY + YX for Hermitian X, Y, using YX = (XY)*."""
    rows = []
    columns = transpose(Y)
    for row in X:
        entries = []
        for col in columns:
            x = y = 0
            for (a, b), (c, d) in zip(row, col):
                x += a * c - b * d
                y += a * d + b * c
            entries.append((x, y))
        rows.append(entries)
    return tuple(tuple((x + rows[j][i][0], y - rows[j][i][1])
                       for j, (x, y) in enumerate(row))
                 for i, row in enumerate(rows))


def jordan_rank(states):
    """Fraction-free elimination on integer coordinates gives exact real rank."""
    basis = []
    pivots = {}

    def retain(X):
        row = coordinates(X)
        for j in range(len(row)):
            b = row[j]
            if not b:
                continue
            if j not in pivots:
                pivots[j] = row
                basis.append(X)  # actual iterated product, not the reduced row
                return
            pivot = pivots[j]
            a = pivot[j]
            row = [a * x - b * y for x, y in zip(row, pivot)]
            factor = gcd(*row)
            if not factor:
                return
            if factor > 1:
                row = [x // factor for x in row]

    for X in states:
        retain(X)
    # Every unordered pair, including each square, is tried when its later
    # member is processed. Exhaustion proves closure by bilinearity.
    i = 0
    while i < len(basis) and len(basis) < len(states[0]) ** 2:
        for j in range(i + 1):
            retain(jordan(basis[i], basis[j]))
        i += 1
    return len(basis)


def replay(m):
    states = seeds(m)
    real = seeds(m, twisted=False)
    classical = list(map(dephase, states))
    for X in states + real + classical:
        check_seed(X)
    assert trace(states[0]) == m * (m + 1) // 2
    assert all(trace(X) == 4 * m for X in states[1:])
    assert all(X == transpose(X) for X in real)
    assert all(X == dephase(X) for X in classical)
    assert states[0] == classical[0] == transpose(states[0])
    twist_gap = distance2(states[-1], transpose(states[-1]))
    dephase_gap = distance2(states[-1], classical[-1])
    assert twist_gap == Fraction(1, 2 * m * m)
    assert dephase_gap == (Fraction(1, 32) if m == 2 else Fraction(1, 8 * m))
    ranks = tuple(map(jordan_rank, (states, real, classical)))
    assert ranks == (m * m, m * (m + 1) // 2, m)
    return len(states), *ranks, twist_gap, dephase_gap


if __name__ == "__main__":
    print(" m  seeds  twisted  real  dephased  HS^2(transpose)  HS^2(dephase)")
    for m in range(2, 9):
        count, full, real, diag, t, p = replay(m)
        print(f"{m:2}  {count:5}  {full:7}  {real:4}  {diag:8}  {str(t):>15}  {str(p):>13}")
