"""Measured reversible walkers for Quantum.md. Python 3 and NumPy.

The unitary, instrument and thermal checks use floating point. All
directed hitting, tunnel and sign calculations use exact fractions.
"""
from fractions import Fraction as F
from itertools import product
from random import Random

import numpy as np

if not __debug__:
    raise RuntimeError("Enable assertions")

EXAMPLE = [[0, 1, 4, 0], [1, 2, 0, 0], [4, 0, 0, 4], [0, 0, 4, 0]]
SHORT = [[5, 1, 4], [1, 1, 0], [4, 0, 28]]


def close(x, y):
    np.testing.assert_allclose(x, y, atol=2.e-12, rtol=2.e-12)


def operator(c):
    """Pair reciprocal ports, then conjugate the swap by local Fourier gates."""
    n = list(map(sum, c))
    d = sum(n)
    V = np.zeros((d, d), complex)
    S = np.zeros_like(V)
    group = []
    ports = {}
    index = 0
    for i, row in enumerate(c):
        block = slice(index, index+n[i])
        group.append(block)
        a = np.arange(n[i])
        V[block, block] = np.exp(2j*np.pi*np.outer(a, a)/n[i])/np.sqrt(n[i])
        for j, count in enumerate(row):
            ports[i, j] = list(range(index, index+count))
            index += count
    for pair, targets in ports.items():
        S[targets, ports[pair[::-1]]] = 1
    U = V.conj().T @ S @ V
    close(U @ U, np.eye(d))
    close(U.conj().T, U)
    for i, j in product(range(len(c)), repeat=2):
        block = U[group[j], group[i]]
        close((abs(block)**2).sum(axis=0), c[i][j]/n[i])
    return U, group, S


def words(c, delta, length):
    """Direct density matrices versus the directed-edge recurrence."""
    U, group, S = operator(c)
    n = list(map(sum, c))
    table = {}
    # An independent reversible hidden Markov model on the channel labels.
    R = np.zeros_like(S.real)
    for i, block in enumerate(group):
        a = np.sqrt(1-float(delta[i]))
        R[block, block] = a*np.eye(n[i]) + (1-a)/n[i]
    classical = R @ S.real @ R
    close(classical, classical.T)
    close(classical.sum(axis=1), 1)
    assert classical.min() >= 0

    def advance(word, state, expected, law):
        i = word[-1]
        close(np.trace(state), float(expected))
        close(law.sum(), float(expected))
        table[word] = expected
        if len(word) == length:
            return
        for j, count in enumerate(c[i]):
            if count == 0:
                continue
            A = U[group[j], group[i]]
            next_state = A @ state @ A.conj().T
            d = float(delta[j])
            next_state = (1-d)*next_state + d*np.diag(np.diag(next_state))
            p = F(count, n[i])
            if len(word) > 1:
                p = (1-delta[i])*int(j == word[-2]) + delta[i]*p
            advance(word+(j,), next_state, expected*p, law @ classical[group[i], group[j]])

    for i, size in enumerate(n):
        advance((i,), np.eye(size)/sum(n), F(size, sum(n)), np.ones(size)/sum(n))
    assert all(table[path[::-1]] == p for path, p in table.items())
    print("Dimension", sum(n), "delta", ",".join(map(str, delta)),
          "quantum, hidden classical and reversal checks", len(table))
    return table


def controls():
    one, half = F(1), F(1, 2)
    for d in (one, half):
        w = words(EXAMPLE, [one, one, d, one], 6)
        px = w[0, 1]
        py = w[0, 2, 3]
        t = py/px
        assert t == 2*d and w[0, 2, 0]/w[0, 2] == 1-d/2
        # Count off-port occupations independently by the renewal reward formula.
        ex = F(1, 5)*3
        ey = F(4, 5)*(1 + 2*(d/2)/(d/2))
        r = ey/ex
        assert r == 4
        score = (r-1)*(t*t-r)/((1+r)**2*(1+t)**2)
        assert score == (0 if d == 1 else F(-9, 100))
        print("  mass odds", r, "hit odds", t, "four-bit mean", score)
        w = words(SHORT, [one, d, d], 4)
        score = sum((1 if i == j else -1)*w[0, i, 0, j]
                    for i, j in product((1, 2), repeat=2))/w[0,]
        assert score == (1-d)*F(9, 100)
        print("  three-tick mean", score)


def solve(A, b):
    """Exact elimination on a small nonsingular matrix."""
    M = [[F(x) for x in row]+[F(v)] for row, v in zip(A, b)]
    for i in range(len(M)):
        k = next(k for k in range(i, len(M)) if M[k][i])
        M[i], M[k] = M[k], M[i]
        M[i] = [x/M[i][i] for x in M[i]]
        for j in range(len(M)):
            if j != i and M[j][i]:
                M[j] = [x-M[j][i]*v for x, v in zip(M[j], M[i])]
    return [row[-1] for row in M]


def mixed_hits():
    rng = Random(574)
    for _ in range(24):
        n = rng.randint(3, 6)
        c = [[0]*n for _ in range(n)]
        for i in range(n):
            for j in range(i, n):
                c[i][j] = c[j][i] = rng.randint(int(j == i+1), 4)
        mass = list(map(sum, c))
        d = [F(1)]+[F(1, rng.randint(1, 6)) for _ in range(n-2)]+[F(1)]
        states = [(i, j) for i, j in product(range(n), repeat=2) if c[i][j]]
        A, rhs = [], []
        for i, j in states:
            row = [F(int((i, j) == edge)) for edge in states]
            if 0 < j < n-1:
                for k, count in enumerate(c[j]):
                    if count:
                        pr = d[j]*F(count, mass[j]) + (1-d[j])*int(k == i)
                        row[states.index((j, k))] -= pr
            A.append(row)
            rhs.append(int(j == n-1))
        prob = solve(A, rhs)
        observed = sum(c[i][j]*v for (i, j), v in zip(states, prob) if i == 0)
        # Compare with an independent scalar Dirichlet solve.
        W = [[c[i][j]/(1/d[i]+1/d[j]-1) for j in range(n)] for i in range(n)]
        A = [[int(i == j)*sum(W[i])-W[i][j] for j in range(1, n-1)]
             for i in range(1, n-1)]
        h = [F(0)]+solve(A, [row[-1] for row in W[1:-1]])+[F(1)]
        predicted = sum(x*y for x, y in zip(W[0], h))
        assert predicted == observed
    print("24 exact directed hitting solves matched the reduced conductances")


def tubes():
    """Build every site and port. Check the harmonic potential at every site."""
    for d in (3, 4, 5):
        odds = []
        for L in (1, 2, 3):
            sites = list(product(range(1, L+1), repeat=d))
            mass = 0
            current = F(0)
            for v in sites:
                drops = []
                for i in range(d):
                    for sign in (-1, 1):
                        a = v[i] + sign
                        if i == 0 and a == 0:
                            current += F(v[0], L)
                            value = 0
                        elif i == 0 and 1 <= a <= L:
                            value = a
                        else:
                            # Sideways and reflected steps keep the longitudinal value.
                            value = v[0]
                        drops.append(F(value-v[0], L))
                mass += len(drops)
                if v[0] < L:
                    assert sum(drops) == 0
            assert mass == 2*d*L**d and current == L**(d-2)
            odds.append((mass, current))
        r = F(odds[1][0], odds[0][0])
        t = odds[1][1]/odds[0][1]
        score = (r-1)*(t*t-r)/((1+r)**2*(1+t)**2)
        assert (score > 0)-(score < 0) == d-4
        print("Tube d", d, "length 2 versus 1, mass and hit odds", r, t,
              "four-bit mean", score)


def thermal():
    """Single Gibbs copy. Check detailed balance on all matrix units."""
    c = np.asarray(EXAMPLE, float)
    n = len(c)
    p = c/c.sum(axis=1, keepdims=True)
    pi = c.sum(axis=1)/c.sum()
    energy = -np.log(pi)
    total = (energy[:, None]+energy).ravel()
    lam = 0.4
    U = np.eye(n*n)
    for i in range(n):
        for j in range(i+1, n):
            q = lam*p[i, j]/pi[j]
            close(q, lam*p[j, i]/pi[i])
            assert 0 <= q <= 1
            a, b = n*i+j, n*j+i
            U[a, a], U[b, b] = np.sqrt(1-q), -np.sqrt(1-q)
            U[a, b] = U[b, a] = np.sqrt(q)
    close(U @ U, np.eye(n*n))
    close(U*total, total[:, None]*U)
    units = np.eye(n*n).reshape(n*n, n, n)
    def step(X):
        op = U.T @ np.kron(X, np.eye(n)) @ U
        return np.einsum("ibjb,b->ij", op.reshape(n, n, n, n), pi)
    Q = np.array([step(x).ravel() for x in units]).T
    weights = np.tile(pi, n)
    close(weights[:, None]*Q, Q.T*weights)
    ids = np.arange(n)*(n+1)
    close(Q[np.ix_(ids, ids)], (1-lam)*np.eye(n)+lam*p)
    print("Gibbs gate passed energy, all matrix-unit balance and slowed P checks")


def operator_check():
    # A separate complex involution, unrelated to the channel permutation.
    rng = np.random.default_rng(574573)
    sizes = [2, 2, 3, 1]
    n = sum(sizes)
    Q, _ = np.linalg.qr(rng.normal(size=(n, n))+1j*rng.normal(size=(n, n)))
    U = Q.conj().T @ np.diag([1, -1]*(n//2)) @ Q
    close(U @ U, np.eye(n))
    blocks = np.repeat(np.arange(len(sizes)), sizes)
    rows, cols = np.where(blocks[:, None] == blocks[None, :])
    types = blocks[rows]
    # Complex matrix units realize the complexification of the real
    # Hermitian space. L columns are identity blocks, before normalization.
    L = ((types[:, None] == np.arange(len(sizes))) & (rows == cols)[:, None]).astype(float)
    N = len(rows)
    assert N == sum(a*a for a in sizes)
    A = U[np.ix_(rows, rows)] * U[np.ix_(cols, cols)].conj()
    close(A, A.conj().T)
    H = np.flatnonzero(types != 0)
    origin = L[:, 0]/np.sqrt(sizes[0])
    mark = L[:, -1]
    h = L[H].sum(axis=1)/np.sqrt(sizes[0])
    # Direct physical post-measurement evolution for an unnormalized branch.
    def tick(X, d):
        Y = U @ X @ U.conj().T
        Z = np.zeros_like(Y)
        Z[rows, cols] = Y[rows, cols]
        Z[rows[types == 0], cols[types == 0]] = 0
        return (1-d)*Z + d*np.diag(np.diag(Z))

    def minimize(E, pins):
        free = np.flatnonzero(pins == 0)
        x = (pins == 1).astype(complex)
        x[free] = np.linalg.solve(E[np.ix_(free, free)], -(E @ x)[free])
        return np.vdot(x, E @ x).real/sizes[0]

    results = []
    for d in (0., 0.5, 1.):
        R = np.diag(np.where(types == 0, 0., np.where(rows == cols, 1., np.sqrt(1-d))))
        R += np.outer(origin, origin)
        K = R @ A @ R
        close(K, K.conj().T)
        close(K @ L.sum(axis=1), L.sum(axis=1))
        T = K[np.ix_(H, H)]
        eig, vec = np.linalg.eigh(T)
        assert abs(eig).max() < 1-1.e-8
        mu = abs(vec.conj().T @ h)**2
        f = (K @ origin)[H]
        close(f, h-T@h)
        close(mu.sum(), 3)
        close(np.dot(1-eig, mu), np.vdot(h, f))
        X = tick(np.diag((blocks == 0)/sizes[0]), d)
        for k in range(12):
            # All off-port histories are summed, retaining actual coherences.
            p = np.trace((U @ X @ U.conj().T)[:sizes[0], :sizes[0]])
            close(p, np.dot((1-eig)**2 * eig**k, mu))
            X = tick(X, d)
        E = np.eye(N)-K
        # Boundary blocks must be pinned fully, including off-diagonals.
        pins = np.where((types == 0) | (types == len(sizes)-1),
                        np.where(mark > 0, 1, -1), 0)
        measured = minimize(E, pins)
        classical = minimize(L.T @ E @ L, np.array([-1, 0, 0, 1]))
        assert measured < classical
        # Independent first-hitting sum with the marker also removed.
        X = tick(np.diag((blocks == 0)/sizes[0]), d)
        hit = 0.
        for _ in range(2000):
            hit += X[-1, -1].real
            X[-1, -1] = 0
            if np.trace(X).real < 1.e-14:
                break
            X = tick(X, d)
        assert np.trace(X).real < 1.e-14
        close(hit, measured)
        results.append(measured)
    assert np.all(np.diff(results) > 0)
    print("Complex involution, 12 return masses per control, all operator checks passed")
    print("Hit probabilities at delta 0, 1/2, 1 and site bound",
          *(f"{a:.7f}" for a in results+[classical]))


def dark_check():
    for m, delta in product((2, 5, 17), (0., 1.e-3, 1.)):
        v = np.ones(m)/np.sqrt(m)
        U = np.zeros((m+1, m+1))
        U[0, 1:] = U[1:, 0] = v
        U[1:, 1:] = np.eye(m)-np.outer(v, v)
        close(U@U, np.eye(m+1))
        X = np.outer(v, v)
        for k in range(10):
            X = (1-delta)*X+delta*np.diag(np.diag(X))
            Y = U[:, 1:] @ X @ U[:, 1:].T
            a, b = delta*(m-1)/m, delta/m
            close(Y[0, 0], 1-a if k == 0 else a*b*(1-b)**(k-1))
            X = Y[1:, 1:]
    print("Dark sector, 90 direct return probabilities matched")


if __name__ == "__main__":
    operator_check()
    dark_check()
    controls()
    mixed_hits()
    tubes()
    thermal()
