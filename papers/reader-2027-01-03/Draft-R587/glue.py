"""R587. Exact integer Pauli moments and independent matrix checks. Python 3.11."""
from fractions import Fraction as F
from functools import reduce
from itertools import combinations, product
from math import factorial, prod

import numpy as np


def rotation(q):
    """SO(3) rotation of any nonzero real quaternion."""
    w, x, y, z = q
    W = np.array([[0, -z, y], [z, 0, -x], [-y, x, 0]])
    return np.eye(3) + 2 * (w * W + W @ W) / np.dot(q, q)


def terms(rotations):
    """Order of switches is L, R, 1, 2, 3. Unit couplings."""
    for j, matrix in enumerate(rotations, 2):
        for side, J in enumerate([matrix, np.eye(3)]):
            for a, b in product(range(3), repeat=2):
                if J[a, b] != 0:
                    word = [0] * 5
                    word[side], word[j] = a + 1, b + 1
                    yield tuple(word), J[a, b]


def step(H, operator):
    """Coefficients of -i[H,operator]. Integer Pauli labels I,X,Y,Z."""
    out = {}
    for P, h in H.items():
        for Q, c in operator.items():
            phase = sum(1 if (b-a) % 3 == 1 else -1
                        for a, b in zip(P, Q) if a and b and a != b) % 4
            if phase % 2:
                key = tuple(a ^ b for a, b in zip(P, Q))
                out[key] = out.get(key, 0) + (2-phase)*2*h*c
    return {k: v for k, v in out.items() if v}


def integer_hamiltonian(rows, weights):
    """Each input has integer entries and squared norm 4."""
    def dot(u, v):
        return sum(i*j for i, j in zip(u, v))
    assert all(dot(q, q) == 4 for q in rows)
    columns = []
    for w, x, y, z in rows:
        S = ((w*w+x*x-y*y-z*z, 2*(x*y-w*z), 2*(x*z+w*y)),
             (2*(x*y+w*z), w*w-x*x+y*y-z*z, 2*(y*z-w*x)),
             (2*(x*z-w*y), 2*(y*z+w*x), w*w-x*x-y*y+z*z))
        assert all(c % 4 == 0 for line in S for c in line)
        columns.append(np.array(S, dtype=int)//4)
    H = {}
    for word, h in terms(columns):
        side, middle = [j for j, u in enumerate(word) if u]
        H[word] = int(h) * weights[3*side + middle - 2]
    return H


def integer_row(rows, weights=(1,)*6):
    H = integer_hamiltonian(rows, weights)
    sums = [0]*4
    for axis in (1, 2, 3):
        operator = {(axis, 0, 0, 0, 0): 1}
        for i in range(4):
            operator = step(H, operator)
            sums[i] += sum(c*c for c in operator.values())
    a, b, c = [F(sum(i*j for i, j in zip(u, v)), 4) for u, v in combinations(rows, 2)]
    x, y, z = a*a, b*b, c*c
    return [F(1), x+y+z, x*x+y*y+z*z, x*y+y*z+z*x, a*b*c] + [F(n, 3) for n in sums]


def solve(rows):
    """Exact elimination, one right-hand side for each moment."""
    A = [r.copy() for r in rows]
    det = F(1)
    for j in range(len(A)):
        i = next(i for i in range(j, len(A)) if A[i][j])
        if i != j:
            A[i], A[j] = A[j], A[i]
            det = -det
        p = A[j][j]
        det *= p
        A[j] = [v / p for v in A[j]]
        for i in range(len(A)):
            if i != j:
                A[i] = [a - A[i][j]*b for a, b in zip(A[i], A[j])]
    assert det
    return det, [r[len(A):] for r in A]


I, X, Y = (2, 0, 0, 0), (0, 2, 0, 0), (0, 0, 2, 0)
B, PLUS, MINUS = (1, 1, 1, 1), (1, 1, 1, -1), (1, -1, -1, -1)
triples = [(I, X, Y), (I, I, X), (I, I, I), (I, B, PLUS), (I, B, MINUS)]


def interpolation():
    rows = list(map(integer_row, triples))
    print('Exact Pauli checks: 1 s p r tau | m2 m4 m6 m8')
    for row in rows:
        print(*row[:5], '|', *row[5:])
    det, coeffs = solve(rows)
    print('determinant', det)
    assert det == F(-27, 64)
    for j, row in enumerate(zip(*coeffs), 1):
        print('m' + str(2*j), *row)
    assert coeffs[-1] == [0, 0, 0, -2048000]
    return np.array(coeffs, float)


def quad(a, b):
    both = sum(u*v for u, v in zip(a, b))
    return [sum(u*u for u in a), sum(v*v for v in b), both,
            sum(u*v for u, v in combinations(a, 2)),
            sum(u*v for u, v in combinations(b, 2)), sum(a)*sum(b)-both]


def weighted_interpolation():
    print('Unequal strengths: a b | minus 3 times signed coefficient / (16384 product)')
    equations = []
    for w in ['111111', '211111', '111211', '221111', '111221', '211211']:
        weights = list(map(int, w))
        left, right = [integer_row(T, weights) for T in triples[3:]]
        assert left[5:8] == right[5:8]
        c = (left[-1] - right[-1]) / (left[4] - right[4])
        y = -3*c/(16384*prod(weights))
        print(w[:3], w[3:], '|', y)
        equations.append(list(map(F, quad(weights[:3], weights[3:]))) + [y])
    det, coef = solve(equations)
    assert det == -18
    values = [v for v, in coef]
    assert values == [0, 0, 19, 80, 20, 3]
    print('determinant', det, 'coefficients', *values)


def exact_wait(T, t=2, order=90):
    """Rational Taylor sum with a rigorous bound. Cache Pauli transition columns."""
    H = integer_hamiltonian(T, [1]*6)
    cache = {}
    total = F(1)
    for axis in (1, 2, 3):
        vector = {(axis, 0, 0, 0, 0): 1}
        for j in range(1, order+1):
            out = {}
            for P, c in vector.items():
                if P not in cache:
                    cache[P] = step(H, {P: 1})
                for Q, u in cache[P].items():
                    out[Q] = out.get(Q, 0) + c*u
            vector = {Q: c for Q, c in out.items() if c}
            m = sum(c*c for c in vector.values())
            total += F((-t*t)**j*m, 3*factorial(2*j))
    k = 2*order+2
    return total, F((24*t)**k, factorial(k))


pauli = np.array([np.eye(2), [[0, 1], [1, 0]], [[0, -1j], [1j, 0]], np.diag([1, -1])])


def op(word):
    return reduce(np.kron, (pauli[j] for j in word))


def matrix_check(T, weights=(1,)*6):
    H = np.zeros((32, 32), complex)
    for P, h in terms(list(map(rotation, T))):
        side, middle = [j for j, u in enumerate(P) if u]
        H += weights[3*side + middle - 2]*h*op(P)
    e, U = np.linalg.eigh(H)
    p = sum(abs(U.conj().T @ op([j, 0, 0, 0, 0]) @ U)**2 for j in (1, 2, 3))/96
    gaps = np.subtract.outer(e, e)
    moments = [(p*gaps**k).sum() for k in (2, 4, 6, 8)]
    return np.array(moments), (p*np.cos(2*gaps)).sum()


def numeric_comparisons(coeffs):
    for T, tag in zip(triples[3:], ['positive', 'negative']):
        value, error = exact_wait(T)
        assert error < F(1, 10**20)
        scaled = int(round(value * 10**8))
        assert abs(value - F(scaled, 10**8)) + error < F(1, 2*10**8)
        moments, approx = matrix_check(T)
        assert abs(float(value) - approx) < 1e-12
        np.testing.assert_allclose(moments, np.array(integer_row(T)[5:], float), rtol=1e-12)
        R, S, V = list(map(rotation, T))
        assert all(abs(np.trace(A @ B.T)) < 1e-12 for A, B in combinations([R, S, V], 2))
        loop = np.trace(R @ S.T @ R @ V.T)/3
        assert abs(loop - (-1/3 if tag == 'positive' else 1)) < 1e-12
        print(f'{tag}: return at t=2 {scaled/10**8:.8f}, four-route return {loop:.8f}')
    rng = np.random.default_rng(587)
    for _ in range(32):
        T = rng.normal(size=(3, 4))
        T /= np.linalg.norm(T, axis=1, keepdims=True)
        a, b, c = [u@v for u, v in combinations(T, 2)]
        x, y, z = a*a, b*b, c*c
        predicted = np.array([1, x+y+z, x*x+y*y+z*z, x*y+y*z+z*x, a*b*c]) @ coeffs
        np.testing.assert_allclose(matrix_check(T)[0], predicted, rtol=1e-11)
    for t in [0.15, 0.27, 0.36, 0.44]:
        w = rng.uniform(.4, 2., size=6)
        results = []
        a, b, c = t, 0.67*t, 1.05*t
        for sign in [1, -1]:
            G = np.array([[1, a, b], [a, 1, sign*c], [b, sign*c, 1]])
            T = np.column_stack((np.linalg.cholesky(G), np.zeros(3)))
            results.append(matrix_check(T, w)[0])
        Q = np.dot(quad(w[:3], w[3:]), [0, 0, 19, 80, 20, 3])
        diff = -16384/3 * Q * prod(w) * 2*a*b*c
        np.testing.assert_allclose(results[0]-results[1], [0, 0, 0, diff], rtol=1e-9, atol=2e-8)
    print('Full-matrix checks: 32 triples and 4 weighted pairs passed')


def compatibility():
    for abc, ranks in [([1, 1, 0], []), ([.5]*3, [2, 3]), ([.7]*3, [3])]:
        a, b, c = abc
        out = []
        for s in (-1, 1):
            eig = np.linalg.eigvalsh([[1, a, b], [a, 1, s*c], [b, s*c, 1]])
            if eig.min() >= -1e-12:
                out.append(int((eig > 1e-12).sum()))
        assert out == ranks
        print('absolute overlaps', *abc, 'possible ranks', out)
    assert np.linalg.matrix_rank(np.eye(5)) > 4
    print('Five mutually orthogonal routes fail rank four')
    rng = np.random.default_rng(587)
    # Each two-route observer has a different frame at every switch.
    for T in triples[3:]:
        routes = list(map(rotation, T))
        frames = [list(map(rotation, rng.normal(size=(5, 4)))) for _ in range(3)]
        for (i, j), (left, right, *middle) in zip(combinations(range(3), 2), frames):
            paths = []
            for k in (i, j):
                A = left @ routes[k] @ middle[k].T
                B = middle[k] @ right.T
                paths.append(A @ B)
            assert abs(np.trace(paths[0] @ paths[1].T)) < 1e-12
        for i in (0, 1):
            U, V, W = [f[i] for f in frames]
            loop = (U @ W.T) @ (W @ V.T) @ (V @ U.T)
            np.testing.assert_allclose(loop, np.eye(3), atol=1e-12)
    print('Independent patch frames: six two-route traces and four overlap loops passed')


def curvature():
    # Patches 01,12. Alternative realizations with the same residual vector.
    # Switch 3 is hidden, initialized tracially.
    for terms4 in [{'XIXI': 1, 'IIXZ': np.sqrt(3)},
                   {'XIIZ': 1, 'IIXZ': 2},
                   {'XIXI': 1}]:
        H = sum(v*op(['IXYZ'.index(i) for i in word]) for word, v in terms4.items())
        residual = []
        for site in range(3):
            values = []
            for a in range(1, 4):
                A = op([a if j == site else 0 for j in range(4)])
                values.append(np.linalg.norm(H@A-A@H)**2/16)
            residual.append(sum(values)/8)
        expected = [1, 0, 1 if len(terms4) == 1 else 4]
        np.testing.assert_allclose(residual, expected, atol=1e-12)
        amount = sum(v*v for word, v in terms4.items() if word[-1] != 'I')
        print('patch residual', *expected, 'hidden mass', round(amount))


if __name__ == '__main__':
    if not __debug__:
        raise RuntimeError('Enable assertions')
    curvature()
    compatibility()
    coefficients = interpolation()
    weighted_interpolation()
    numeric_comparisons(coefficients)
