"""Exact examples of full copy mixing. Python standard library."""
from fractions import Fraction as Q
from itertools import product

M = tuple(tuple(Q(2, 3) - int(i == j) for j in range(3)) for i in range(3))


def dot(x, y):
    return sum(a*b for a, b in zip(x, y))


def mix(z):
    return tuple(dot(row, z) for row in M)


def coefficient(*indices):
    total = 0
    for a in range(3):
        term = 1
        for i in indices:
            term *= M[a][i]
        total += term
    return total


def h(x):
    return x / (1-x)


def inverse_h(z):
    return z / (1+z)


def frame(x):
    return 1 / (1-x)**2


def nonlinear(x, p, k):
    # New physical field and its cotangent lift in a nonlinear chart.
    y = tuple(map(inverse_h, mix(tuple(map(h, x)))))
    P = mix(tuple(b / frame(a) for a, b in zip(x, p)))
    K = mix(tuple(b * frame(a) for a, b in zip(x, k)))
    return y, tuple(b * frame(a) for a, b in zip(y, P)), tuple(
        b / frame(a) for a, b in zip(y, K))


def energy(x, p, k):
    return sum((h(a)**2+(b/frame(a))**2+(c*frame(a))**2)/2
               for a, b, c in zip(x, p, k))


def checks():
    for i, j in product(range(3), repeat=2):
        assert M[i][j] == M[j][i] != 0 and sum(M[i]) == 1
        assert dot(M[i], M[j]) == int(i == j)
    assert [9 * M[i][0] * M[i][1] for i in range(3)] == [-2, -2, 4]
    # Test a mixed curvature slot for a unit positively curved target.
    # R(e1,e2)e2=e1. Read the output in factor zero.
    r = M[0][0]*M[0][1]*M[0][1]
    assert r == -Q(4, 27)
    print("Mixed curvature, required 0, unit curvature gives", r)
    k = coefficient(0, 0, 0, 0)
    assert k == Q(11, 27)
    for a in (Q(1, 8), Q(-1, 3), Q(1)):
        y = mix((a, 0, 0))
        assert sum(t**4 for t in y)-a**4 == -Q(16, 27)*a**4
    print("Quartic change divided by coupling and amplitude^4", k-1)
    fifth = coefficient(0, 0, 0, 0, 1)
    assert fifth == Q(2, 27)
    print("Mixed exterior derivative, required 0, example gives", fifth)
    # Five scalar labels, three copies. Spatial rows in copy 0 along
    # e2,e3,e4, so the four-form shift is along e1 alone.
    coeff = (Q(1), Q(1), Q(1))
    b0 = (coeff[0], 0, 0)
    mb0 = mix(b0)
    b1 = tuple(c * row[0]**3 for c, row in zip(coeff, M))
    translation = tuple(a-b for a, b in zip(b1, mb0))
    assert any(translation)
    assert all(a+c == b for a, b, c in zip(mb0, b1, translation))
    # This is a pointwise shift check, not a test of symplecticity.
    n = 0
    p = (Q(3, 2), Q(1, 3), Q(-1))
    k = (Q(1, 4), Q(-1, 2), Q(2))
    for x in product((Q(-1, 8), Q(0), Q(1, 10)), repeat=3):
        y, P, K = nonlinear(x, p, k)
        assert nonlinear(y, P, K) == (x, p, k)
        assert energy(x, p, k) == energy(y, P, K)
        assert dot(p, k) == dot(P, K)
        n += 1
    print(n, "nonlinear-chart comparisons. Energy, momentum, involution matched.")
    print("PASS")


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    checks()
