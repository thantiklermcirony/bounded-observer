"""Exact algebra for the two-flag model. Python 3.12, standard library only."""

from fractions import Fraction
from itertools import permutations


class P(dict):
    """Sparse polynomial in a,b,v,w,L,g. Each key is a sorted monomial string."""

    def __init__(self, value=0):
        if isinstance(value, int):
            value = {"": value}
        super().__init__((k, c) for k, c in value.items() if c)

    def __add__(self, other):
        result = dict(self)
        for k, c in P(other).items():
            result[k] = result.get(k, 0) + c
        return P(result)

    __radd__ = __add__

    def __mul__(self, other):
        result = {}
        for k, c in self.items():
            for h, d in P(other).items():
                z = "".join(sorted(k + h))
                result[z] = result.get(z, 0) + c * d
        return P(result)

    __rmul__ = __mul__

    def __neg__(self):
        return -1 * self

    def __sub__(self, other):
        return self + (-P(other))

    def __rsub__(self, other):
        return P(other) + (-self)

    def __pow__(self, n):
        result = P(1)
        for _ in range(n):
            result *= self
        return result

    def mixed(self):
        return P({key: c for key, c in self.items() if "a" in key and "b" in key})


def determinant(rows):
    n = len(rows)
    result = P()
    for perm in permutations(range(n)):
        term = P((-1) ** sum(perm[i] > perm[j] for j in range(n) for i in range(j)))
        for i, j in enumerate(perm):
            term *= rows[i][j]
        result += term
    return result


def matvec(matrix, vector):
    return [sum(c * t for c, t in zip(row, vector)) for row in matrix]


def polynomial_checks():
    a, b, v, w, energy, g = (P({s: 1}) for s in "abvwLg")
    zero = P()

    def square(a, b):
        return [
            [zero, v, w, zero],
            [v, -2 * a, zero, w],
            [w, zero, -2 * b, -v],
            [zero, w, -v, -2 * (a + b)],
        ]

    matrix = square(a, b)
    char = [
        [energy * (i == j) - element for j, element in enumerate(row)]
        for i, row in enumerate(matrix)
    ]
    a0 = a**2 + b**2 + v**2 + w**2
    c0 = a**2 * b**2 + a**2 * w**2 + b**2 * v**2
    assert determinant(char) == ((energy + a + b) ** 2 - a0) ** 2 - 4 * c0
    assert -determinant([row[:3] for row in char[1:]]) == -2 * (a - b) * v * w
    t = [w, zero, 3 * g, -v]
    residual = [z - 3 * g * y for z, y in zip(matvec(square(g, -g), t), t)]
    assert residual == [zero, zero, v**2 + w**2 - 3 * g**2, zero]
    change = [z - y for z, y in zip(matvec(matrix, t), matvec(square(g, -g), t))]
    corrected = [z + 2 * (b + g) * y for z, y in zip(change, t)]
    assert corrected == [2 * (b + g) * w, zero, zero, 2 * (a - g) * v]
    print("Characteristic polynomial, cofactor sign and corner eigenvector identities passed.")

    powers = [[P(1), zero, zero, zero]]
    for _ in range(5):
        powers.append(matvec(matrix, powers[-1]))
    assert determinant(powers[:4]) == -4 * v**2 * w**2 * (a - b) ** 2
    for vector in powers[:5]:
        assert all(not element.mixed() for element in vector)
    assert [p.mixed() for p in powers[5]] == [
        zero, zero, zero, -16 * a * b * (a - b) * v * w
    ]
    assert Fraction(16**2, 120**2 * 64) == Fraction(1, 3600)
    print("Cyclicity and first mixed amplitude at order 5 passed. Probability factor = 1/3600.")


def signed_moments():
    # Generic exact cosine nodes, independent of any floating-point sector spectrum.
    z = [Fraction(k, 9) for k in (-7, -4, -1, 0, 2, 8)]
    c = [Fraction(k, 31) for k in (2, -3, 5, 7, -11, 13)]
    n = len(z)
    polynomials = [[1], [0, 1]]
    for _ in range(2, 2 * n + 1):
        new = [0] + [2 * k for k in polynomials[-1]]
        for i, k in enumerate(polynomials[-2]):
            new[i] -= k
        polynomials.append(new)

    def evaluate(poly, x):
        return sum(k * x**i for i, k in enumerate(poly))

    samples = [
        Fraction(2, 5) + sum(k * evaluate(poly, x) for k, x in zip(c, z))
        for poly in polynomials
    ]
    moments = []
    for j in range(2 * n):
        # Polynomial division of (T_j - T_{j+1}) by (1-z).
        numerator = [a - b for a, b in zip(polynomials[j] + [0], polynomials[j + 1])]
        quotient = [sum(numerator[:i + 1]) for i in range(j + 1)]
        delta = samples[j] - samples[j + 1]
        moments.append((delta - sum(a*b for a, b in zip(quotient, moments))) / quotient[-1])
    expected = [sum(k * (1-x) * x**j for k, x in zip(c, z)) for j in range(2*n)]
    assert moments == expected
    # Recover the annihilating polynomial by exact Gaussian elimination.
    rows = [moments[i:i+n] + [-moments[i+n]] for i in range(n)]
    for j in range(n):
        i = next(i for i in range(j, n) if rows[i][j])
        rows[j], rows[i] = rows[i], rows[j]
        rows[j] = [v / rows[j][j] for v in rows[j]]
        for i in range(n):
            if i != j:
                rows[i] = [v - rows[i][j]*w for v, w in zip(rows[i], rows[j])]
    polynomial = [row[-1] for row in rows] + [1]
    assert all(evaluate(polynomial, x) == 0 for x in z)
    print("Signed Chebyshev differences and Hankel inversion passed for six rational nodes.")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run with assertions enabled.")
    polynomial_checks()
    signed_moments()
