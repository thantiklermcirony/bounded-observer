"""Exact six-dimensional counterexample. Standard library only, no experiment data."""
from fractions import Fraction as Q
from math import sqrt


def mat(f):
    return tuple(tuple(f(i, j) for j in range(6)) for i in range(6))


def dot(a, b):
    return mat(lambda i, j: sum(a[i][k]*b[k][j] for k in range(6)))


def add(a, b):
    return mat(lambda i, j: a[i][j]+b[i][j])


def sub(a, b):
    return mat(lambda i, j: a[i][j]-b[i][j])


def comm(a, b):
    return sub(dot(a, b), dot(b, a))


def pair(a, b, state):
    # All test matrices are real. Checking all four matrix units tests their
    # complex span as well.
    ab = dot(tuple(zip(*a)), b)
    return sum(state[i][j]*ab[j][i] for i in range(6) for j in range(6))


def prefix(u, v):
    return mat(lambda i, j: int(i//3 == u and j//3 == v and i%3 == j%3))


def test(m, eps):
    assert m >= 3 and 0 < eps < 1
    # Basis order |00>, |01>, |02>, |10>, |11>, |12>.
    zero = mat(lambda i, j: 0)
    ket = (m, 0, 0, 0, 1, 0)
    pure = mat(lambda i, j: Q(ket[i]*ket[j], m*m+1))
    state = mat(lambda i, j: (1-eps)*pure[i][j]+eps*(i == j)/6)
    assert sum(state[i][i] for i in range(6)) == 1
    bond = mat(lambda i, j: -int({i, j} == {0, 5}))
    assert dot(bond, bond) == mat(lambda i, j: int(i == j and i in (0, 5)))
    onsite = mat(lambda i, j: m*int(i//3 == j//3 and {i%3, j%3} == {1, 2}))
    delta = mat(lambda i, j: int(i == j and i%3 == 2))
    h = add(onsite, bond)
    a = prefix(1, 1)
    norm2 = pair(a, a, state)
    assert norm2 == (1-eps)/(m*m+1)+eps/2
    for model in (h, add(h, delta)):
        assert dot(model, pure) == zero
        assert comm(model, state) == zero
        y = comm(model, a)
        assert y == mat(lambda i, j: int((i, j) == (5, 0))-int((i, j) == (0, 5)))
        for u in range(2):
            for v in range(2):
                assert pair(prefix(u, v), y, state) == 0
        y2 = pair(y, y, state)
        assert y2 == (1-eps)*m*m/(m*m+1)+eps/3
        assert y2 > 4*norm2
    return y2/norm2


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    print('  M    mixing          squared ratio        ratio')
    for m in (3, 10, 100, 1000):
        eps = Q(1, m**4)
        r2 = test(m, eps)
        print(f'{m:4d}    1/M^4    {float(r2):19.8f}    {sqrt(r2):10.6f}')
    r2 = test(10, Q(1, 100))
    print(f'M=10, mixing=1/100, squared ratio {r2}, ratio {sqrt(r2):.6f}')
    print('Five full-rank states, both Hamiltonians and all four prefix units checked exactly.')
