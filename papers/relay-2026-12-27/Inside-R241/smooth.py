"""R241. Exact diagnostics of smooth continuation. Standard Python only."""
from fractions import Fraction as F
from itertools import product
from math import isqrt


def dot(a, b):
    return sum(x * y for x, y in zip(a, b, strict=True))


def lor(a, b):
    return 2 * a[0] * b[0] - dot(a, b)


def add(a, b, t=1):
    return tuple(x + t * y for x, y in zip(a, b, strict=True))


def scale(t, v):
    return tuple(t * x for x in v)


def outer(a, b):
    return tuple(x * y for x in a for y in b)


def det(A):
    return A[0] * A[3] - A[1] * A[2]


def inv(A):
    return scale(F(1) / det(A), (A[3], -A[1], -A[2], A[0]))


def bil(A, u, v):
    return dot(A, outer(u, v))


def rank(rows):
    basis = {}
    for row in rows:
        row = tuple(map(F, row))
        for i, base in basis.items():
            row = add(row, base, -row[i])
        if any(row):
            i = next(i for i, x in enumerate(row) if x)
            basis[i] = scale(F(1) / row[i], row)
    return len(basis)


def sqrt_exact(x):
    x = F(x)
    r = F(isqrt(x.numerator), isqrt(x.denominator))
    assert r * r == x
    return r


T = F(2)
I = tuple(tuple(F(i == j) for i in range(4)) for j in range(4))
A0 = (I[1], I[2], I[0], I[3])
e1, e2 = I[0][:2], I[1][:2]


def data(A):
    X, S = A[:2], A[2:]
    M = tuple(-lor(i, j) for i in X for j in X)
    C = tuple(lor(i, j) for i in S for j in S)
    J = tuple(lor(i, j) for i in X for j in S)
    y = T - C[0] - C[3]
    x = det(M)
    assert x > 0 and M[0] > 0 and y > 0 and rank(A) == 4
    return M, C, J, x, y


def contractions(A, k):
    assert not lor(k, k)
    return tuple(-lor(i, k) for i in A[:2]), tuple(lor(i, k) for i in A[2:])


def kernel(A, k, c):
    M, _, _, _, y = data(A)
    p, g = contractions(A, k)
    L = dot(g, c) / (dot(g, g) + y * bil(inv(M), p, p))
    return scale(L, p) + add(scale(L, g), c, -1)


def follow(A, k, r, t):
    return tuple(add(i, k, t * j) for i, j in zip(A, r, strict=True))


def null_form(A, k, r):
    M, _, _, x, y = data(A)
    p, g = contractions(A, k)
    u, v = r[:2], r[2:]
    H = inv(M)
    s = bil(H, p, u)
    w = dot(g, v)
    return sqrt_exact(T * x * y) * (
        bil(H, p, p) * bil(H, u, u) - s * s + (s + w / y) ** 2
    )


def check_step(A, k, c):
    M, C, J, x, y = data(A)
    p, g = contractions(A, k)
    r = kernel(A, k, c)
    assert null_form(A, k, r) == 0
    A1 = follow(A, k, r, 1)
    N, D, K, xx, yy = data(A1)
    assert K == add(J, outer(p, c))
    assert x * yy == y * xx
    assert kernel(A1, k, c) == r
    assert follow(A1, k, r, -1) == A
    assert sqrt_exact(T * x * y) * xx == sqrt_exact(T * xx * yy) * x
    # The inverse rod Hessian varies affinely over this straight fiber.
    def inverse_block(t):
        At = follow(A, k, r, t)
        a = null_form(At, k, I[0])
        d = null_form(At, k, I[1])
        b = (null_form(At, k, add(I[0], I[1])) - a - d) / 2
        return inv((a, b, b, d))
    assert add(inverse_block(0), inverse_block(1)) == scale(2, inverse_block(F(1, 2)))
    # Return the 10 independent entries of the Gram velocity.
    return A1, tuple(add(N, M, -1)[:2] + add(N, M, -1)[3:]
                     + add(D, C, -1)[:2] + add(D, C, -1)[3:] + add(K, J, -1))


# At alignment the full set of mixed Hessian entries must be tested,
# including the one missed by combinations of rank-one diagonals.
def symmetric_product(r, s):
    return tuple((r[i] * s[j] + r[j] * s[i]) / 2
                 for i in range(4) for j in range(i, 4))


directions = (e1, e2, (F(3, 5), F(4, 5)))
rows = [symmetric_product(outer(p, v), outer(p, v))
        for p, v in product(directions, repeat=2)]
assert rank(rows) == 9
hyperbola = ((F(1), F(0)), (F(5, 4), F(3, 4)), (F(5, 4), F(-3, 4)))
assert rank(tuple((u * u, 2 * u * v, v * v) for u, v in hyperbola)) == 3
for p, c, g in product(directions, directions, hyperbola):
    q = (-p[1], p[0])
    rows.append(symmetric_product(outer(p, c), outer(q, g)))
assert rank(rows) == 10
print("Alignment. Rank-one diagonals test 9 of 10 entries. Cross terms reach 10.")
print("Three hyperbola samples determine the three quadratic coefficients.")

A1, _ = check_step(A0, (1, 1, 0, 0), scale(F(1, 8), e1))
A2, _ = check_step(A1, (1, 0, 1, 0), scale(F(1, 8), e2))
assert [rank([data(A)[2][:2], data(A)[2][2:]]) for A in (A0, A1, A2)] == [0, 1, 2]
print("Two null steps. Mixed ranks 0, 1, 2. Final determinant", det(data(A2)[2]))

# At rank one, the two tangent directions have nonzero mixed determinant.
k = (5, 0, 4, 3)
p, g = contractions(A1, k)
Z = outer(p, e1)
W = outer(e1, g)
J = data(A1)[2]
assert det(J) == det(add(J, Z)) == det(add(J, W)) == 0
assert det(add(add(J, Z), W)) == -p[1] * g[1] != 0
assert det(add(J, outer(p, e2))) != 0
print("Rank-one crossing. Tangent mixed determinant", -p[1] * g[1])

# The state derivatives have dimension nine on each of three strata.
cases = 0
for A in (A0, A1, A2):
    rows = []
    for p, g, c in product(directions, hyperbola, (e1, e2)):
        k = (g[0], *p, -g[1])
        _, row = check_step(A, k, scale(F(1, 512), c))
        rows.append(row)
        cases += 1
    assert rank(rows) == 9
print("Tangent ranks 9, 9, 9. Exact fiber checks", cases)
print("All steps preserve y/x, reverse exactly and pass the inverse-block midpoint test.")

# In the invertible balanced-Hessian alternative, imposing rank two fixes
# kappa. The required value changes between two probes of the same state.
def alternative(gamma, kappa=None):
    B = y = T
    g2 = dot(gamma, gamma)
    u = scale(1 / g2, gamma)
    d = 1 / g2 + 1 / y
    required = -B * d * d / (1 - 1 / g2**2)
    if kappa is None:
        kappa = required
    u1, u2 = u
    matrix = (
        (B * (u1 * u1 - 1), B * u1 * u2, B * d * u1),
        (B * u1 * u2, B * (u2 * u2 + 1), B * d * u2),
        (B * d * u1, B * d * u2, B * d * d + kappa),
    )
    return required, rank(matrix)


k1, n1 = alternative(hyperbola[1])
g2 = (F(5, 3), F(4, 3))
k2, n2 = alternative(g2)
assert n1 == n2 == 2 and k1 != k2
assert alternative(g2, k1)[1] == 3
print("Balanced Hessian. Two probes would require unequal coefficients", k1, "and", k2)

# Reverse the second-signal tilt by varying the longitudinal null direction.
epsilon = F(1, 8)
c = scale(epsilon, e2)
k0 = (1, 1, 0, 0)
Astar, _ = check_step(A0, k0, c)
p, g = contractions(Astar, k0)
dp = tuple(-lor(r, I[3]) for r in Astar[:2])
dg = tuple(lor(r, I[3]) for r in Astar[2:])
assert p == e1 and g == e1 and dot(g, c) == 0 and not any(dp)
dlambda = dot(dg, c) / (dot(g, g) + T)
assert dlambda == -epsilon / (1 + T)
print("Balanced return. The starting trace has nonzero boost derivative", 2 * T * dlambda)
