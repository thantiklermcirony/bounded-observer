"""R411. Numerical checks of Law.lean's order and the finite-order classification.

Python 3.11 and NumPy. Uses synthetic matrices. No repository imports or data.
"""
from functools import lru_cache
from itertools import permutations, product
from math import prod, sqrt

import numpy as np


def check(x, y):
    np.testing.assert_allclose(x, y, atol=3e-11, rtol=2e-11)


def adj(x):
    return x.conj().T


@lru_cache(None)
def cycles(s, t):
    """Cycles of t*s^(-1), each starting at its maximum and proceeding forward."""
    g = [0]*len(s)
    for u, a in enumerate(s):
        g[a] = t[u]
    available = set(s)
    answer = []
    while available:
        v = max(available)
        cycle = []
        while v in available:
            available.remove(v)
            cycle.append(v)
            v = g[v]
        answer.append(tuple(cycle))
    return tuple(answer)


def direct(rho, left, right):
    """Definition of side, with the argument reindexed by the first history."""
    s, a = left
    t, b = right
    inv = [0]*len(s)
    for i, j in enumerate(s):
        inv[j] = i
    result = 1.
    for loop in cycles(s, t):
        word = rho
        for j in loop:
            u = inv[j]
            word = word@(adj(a[u])@b[u])
        result *= np.trace(word)
    return result


def gram(rho, histories):
    return np.array([[direct(rho, x, y) for y in histories] for x in histories])


def algebra(blocks):
    """Matrix units in a complex eigenbasis, with distinct block labels."""
    U = np.zeros((sum(map(len, blocks)),)*2, complex)
    labels = []
    for j, weights in enumerate(blocks):
        n = len(weights)
        a = len(labels)
        labels.extend([j]*n)
        U[a:a+n, a:a+n] = np.exp(2j*np.pi*np.outer(np.arange(n), np.arange(n)+.2)/n)/sqrt(n)
    w = np.array([x for b in blocks for x in b], float)
    units = {(i, j): np.outer(U[:, i], U[:, j].conj())/sqrt(w[j])
             for i, j in product(range(len(w)), repeat=2) if labels[i] == labels[j]}
    return (U*w)@adj(U), w, units, labels


def two(blocks):
    rho, w, units, colors = algebra(blocks)
    basis = list(product(units, repeat=2))
    n = len(basis)
    histories = [(p, (units[a], units[b])) for p in [(0, 1), (1, 0)] for a, b in basis]
    K = gram(rho, histories)
    C = np.zeros((n, n))
    for pos, ((i, j), (l, q)) in enumerate(basis):
        if colors[i] == colors[l]:
            C[pos, basis.index(((i, q), (l, j)))] = 1/w[j]
    check(K, np.block([[np.eye(n), C], [C.T, np.eye(n)]]))
    assert np.max(abs(C-C.T)) > .01  # distinguishes the two orientations
    check(np.linalg.svd(C, compute_uv=False)[0], 1/min(w))
    check(np.linalg.eigvalsh(K)[0], 1-1/min(w))
    # Norm of the row for the swapped stay against the full identity sector.
    row = np.array([direct(rho, ((1, 0), (np.eye(len(w)),)*2), x) for x in histories[:n]])
    hs2 = sum(w[i]/w[j] for i, j in units)
    check(np.vdot(row, row), hs2)
    assert hs2 >= len(units)-1e-11
    if min(w) >= 1:
        assert hs2 <= np.sum(w)**2+1e-11
    print(f"Two slots, {len(blocks)} blocks, {2*n} histories. "
          f"Swap norm {1/min(w):.8f}, Gram minimum {1-1/min(w):.8f}.")


def singular():
    rho = np.diag([7., 0.])
    a = np.array([[0., 1.], [0., 0.]])
    h = [((0, 1), (a, adj(a))), ((1, 0), (np.eye(2),)*2)]
    check(gram(rho, h), [[0, 7], [7, 49]])
    assert np.linalg.det(gram(rho, h)) < 0
    print("A zero eigenvalue in an active block gave determinant -49.")


def parity(p):
    return (-1)**sum(a > b for i, a in enumerate(p) for b in p[i+1:])


def sector(blocks, rows, cols):
    """Compare the cycle weights to the direct matrix definition on a sector."""
    rho, w, units, colors = algebra(blocks)
    k = len(rows)
    history = [(s, tuple(units[i, cols[t]] for i, t in zip(rows, s)))
               for s in permutations(range(k))
               if all(colors[i] == colors[cols[t]] for i, t in zip(rows, s))]
    assert history
    K = gram(rho, history)
    signs = np.array([parity(s) for s, _ in history])
    pred = np.array([[prod(1/w[cols[i]] for C in cycles(s, t) for i in C[1:])
                      for t, _ in history] for s, _ in history])
    check(K, pred)
    check(gram(-rho, history), (-1)**k*signs[:, None]*K*signs)
    return K


def reltable(k):
    """Regular action by transpositions of the output positions."""
    ps = list(permutations(range(k)))
    index = {g: i for i, g in enumerate(ps)}
    actions = []
    for i in range(k-1):
        block = []
        for j in range(i+1, k):
            block.append(np.array([index[tuple(j if a == i else i if a == j else a for a in s)]
                                   for s in ps]))
        actions.append(block)
    # Table[g,s] gives the column of row s with relative permutation g.
    table = np.array([[index[tuple(g[t] for t in s)] for s in ps] for g in ps])
    return ps, table, actions


def factor_test(data, weights):
    ps, table, actions = data
    n, k = len(ps), len(weights)
    unit = ps[0]
    f = np.array([prod(1/weights[i] for C in cycles(unit, g) for i in C[1:]) for g in ps])
    K = np.empty((n, n))
    K[np.arange(n)[None, :], table] = f[:, None]
    check(K, K.T)
    # Multiply by I + J_i/lambda_i, via sparse column permutations.
    for order in [range(k-1), reversed(range(k-1))]:
        A = np.eye(n)
        for i in order:
            A = A+sum(A[:, action] for action in actions[i])/weights[i]
        check(A, K)
    signs = np.array([parity(s) for s in ps])
    sign_eigen = prod(1-(k-1-i)/x for i, x in enumerate(weights))
    check(K@signs, sign_eigen*signs)
    spectrum = np.linalg.eigvalsh(K)
    return sign_eigen, spectrum[0]


def higher():
    # Different row sectors or different reordered column sectors never couple.
    rho, _, units, _ = algebra([[2., 3.], [4.]])
    a, b, c = units[0, 0], units[1, 0], units[2, 2]
    H = [((0, 1, 2), (a, b, c)), ((1, 0, 2), (b, a, c)), ((2, 1, 0), (a, b, c))]
    check(gram(rho, H), np.eye(3))
    K = sector([[1., 1.], [3.2, 4.]], [2, 1, 3, 0], [1, 3, 0, 2])
    assert np.linalg.eigvalsh(K)[0] > -1e-11
    K = sector([[1., 2.]], [0, 0, 0], [0, 1, 1])
    check(np.linalg.eigvalsh(K)[0], -.5)
    K = sector([[2., 2.5]], [0, 1, 0], [0, 1, 0])
    assert np.linalg.eigvalsh(K)[0] > -1e-11
    K = sector([[2., 2.5]], [0, 1, 0, 1], [0, 1, 1, 1])
    assert np.linalg.eigvalsh(K)[0] < -.01
    K = sector([[4., 5.]], [0, 1, 0, 1, 0], [0, 1, 0, 1, 0])
    assert np.linalg.eigvalsh(K)[0] > -1e-11
    print("Direct highest-first cycles, mixed colors, orders 3 to 5 and parity passed.")
    for k in range(2, 7):
        data = reltable(k)
        above = [k-1+.25*i for i in range(k)]
        sign, least = factor_test(data, above)
        assert least >= -1e-10
        check(sign, 0.)
        for j in range(1, k-1):
            _, least = factor_test(data, [float(j)]*k)
            assert least >= -1e-10
        # A first failing order, with an integer total on a two-level block.
        low, high = k-2+.25, k-1-.25
        sign, least = factor_test(data, [low]+[high]*(k-1))
        assert least <= sign+1e-10 and sign < 0
        if k > 2:
            # An integral minimum alone is insufficient.
            s, _ = factor_test(data, [k-2]+[k-1]*(k-1))
            assert s < 0
        print(f"k={k}, {len(data[0])} permutations, factorization passed. "
              f"Sign witness for ({low}, {high}) = {sign:.9f}.")


if __name__ == "__main__":
    two([[1., 3.25], [2.5], [1.125, 1.75]])
    two([[2.1, 3.25], [2.5]])
    two([[.8, 3.25], [2.5]])
    singular()
    higher()
    print("Synthetic matrix checks only.")
