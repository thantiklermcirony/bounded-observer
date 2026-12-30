"""Synthetic R431 stability checks. Python 3.11 and NumPy, no data files."""

import os

for name in ("OMP_NUM_THREADS", "OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS"):
    os.environ[name] = "1"

from functools import reduce
from itertools import combinations, product
from math import sqrt

import numpy as np


I, X, Y, Z = (np.eye(2), np.array([[0, 1], [1, 0]]),
              np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]))
P = (I, X, Y, Z)
norm = np.linalg.norm


def word(n, labels):
    return reduce(np.kron, (P[labels.get(i, 0)] for i in range(n)))


def push(h, p):
    return 1j * (h @ p - p @ h)


def singles(n, size):
    return np.array([word(size, {i: a}) for i in range(n) for a in (1, 2, 3)])


def block(p, q):
    a, b = p.reshape(len(p), -1), q.reshape(len(q), -1)
    values = a.conj() @ b.T / p.shape[-1]
    assert np.max(abs(values.imag)) < 1e-10
    return values.real


def self_return(h, p, t):
    vals, vecs = np.linalg.eigh(h)
    weights = abs(vecs.conj().T @ p @ vecs) ** 2 / len(h)
    return np.sum(weights * np.cos(t * (vals[:, None] - vals[None, :])))


def path_check():
    h = sum(word(4, {i: a, i + 1: a}) for i in range(3) for a in (1, 2, 3))
    k = word(4, {0: 1, 1: 3, 2: 3, 3: 1})
    p = singles(4, 4)
    q = p[2]
    pairs = np.array([word(4, {i: a, j: b}) for i, j in combinations(range(4), 2)
                      for a, b in product((1, 2, 3), repeat=2)])
    first = push(h, p)
    second = block(p, push(h, first))
    base = push(h, push(h, q))
    tangent = push(k, push(h, q)) + push(h, push(k, q))
    slope = 2 * np.vdot(base, tangent).real / len(q)
    assert slope == 32
    print("Heisenberg path with signed XZZX perturbation")
    print(f"Fourth Z1 derivative, coefficient linear in eta   {slope:.0f}")
    # For the path all edges preserve X. The budget defect in operator
    # norm is eta^2 per site, the signed and cross-block errors are zero.
    bound = sqrt(sum(1 + 2 * positive_root(1, d)**2 for d in (1, 2, 2, 1)))
    print(f"Simultaneous bound on residual divided by |eta|  {bound:.6f}")
    print("eta        max second defect    symmetric return slope at t=0.15")
    for eta in (1 / 4, 1 / 8, 1 / 32, 1 / 128, 1 / 512):
        predicted = np.diag([-4 * eta**2 if a != b else 0
                             for b in (1, 3, 3, 1) for a in (1, 2, 3)])
        values = []
        for sign in (1, -1):
            g = h + sign * eta * k
            f = push(g, p)
            assert np.array_equal(block(p, f), block(p, first))
            assert np.array_equal(block(pairs, f), block(pairs, first))
            assert np.array_equal(block(p, push(g, f)) - second, predicted)
            values.append(self_return(g, q, 0.15))
        ratio = (values[0] - values[1]) / (2 * eta)
        assert 0.00062 < ratio < 0.00065
        print(f"{eta:<10.7f} {np.max(abs(predicted)):>16.9g} {ratio:>27.11f}")


def positive_root(u, v):
    return v + sqrt(v * v + u)


def certify(n, edges, x, z, b, omega, a):
    # All inputs here are derivative error bounds and target parameters.
    budgets = b.copy()
    T, E = {}, {}
    for i in range(n):
        outgoing = [e for e in edges if e[0] == i]
        if not outgoing:
            T[i] = sqrt(3 * budgets[i])
            continue
        ratios, c, weights = {}, {}, {}
        for e in outgoing:
            j = edges[e]
            m, v = j.T @ x, j.T @ z
            assert abs(m @ v) < 1e-12
            ratios[e] = norm(v) / norm(m)
            cofj = np.linalg.det(j) * np.linalg.inv(j).T
            c[e] = norm(j, 2) * norm(np.linalg.inv(cofj), 2)
            weights[e] = norm(j) * c[e]
        Xb = sqrt(budgets[i] + 2 * sum(a[e] for e in outgoing))
        Zb = positive_root(
            budgets[i] + 2 * sum(ratios[e] * omega[e] + ratios[e]**2 * a[e]
                                 for e in outgoing), Xb * sum(ratios.values()))
        U = sqrt((Xb**2 + Zb**2) / (1 - abs(x @ z)))
        T[i] = positive_root(
            3 * budgets[i] + 2 * sum(weights[e] * omega[e] for e in outgoing),
            U * sum(weights.values()))
        for e in outgoing:
            E[e] = c[e] * (omega[e] + U * T[i])
            budgets[e[1]] += 2 * norm(edges[e], 2) * E[e]
    return T, E


def dense_check():
    # K5, one spectator, four outgoing edges at the first step. Each
    # outgoing matrix has the prescribed orthogonality for nonorthogonal x,z.
    n, size = 5, 6
    x = np.array([1., 0., 0.])
    z = np.array([1., 1., 0.]) / sqrt(2)
    edges = {}
    perturb = {}
    h = np.zeros((2**size, 2**size), complex)
    d = np.zeros_like(h)
    for index, (i, j) in enumerate(combinations(range(n), 2)):
        J = np.roll(np.array([[1., 0., 0.], [-1., 1., 0.], [0., 0., 1.]]),
                    index % 3, axis=1)
        edges[i, j] = J
        B = np.roll(np.diag([1., -1., 1.]), (index + 1) % 3, axis=1)
        perturb[i, j] = B
        for u, v in product(range(3), repeat=2):
            p = word(size, {i: u + 1, j: v + 1})
            h += J[u, v] * p
            d += B[u, v] * p
    # Include both hidden pair slices and a term across the whole active set.
    k = sum(word(size, labels) for labels in
            ({0: 2, 1: 3, 5: 1}, {0: 1, 4: 1, 5: 3}, {1: 1, 3: 2, 5: 2},
             {1: 2, 2: 3, 3: 1}, {0: 3, 1: 1, 2: 3, 3: 2, 4: 1}))
    p = singles(n, size)
    second = block(p, push(h, push(h, p)))
    print("K5 test with nonorthogonal x,z and a spectator")
    print("eta        true residual   conservative bound   bound/eta")
    previous = None
    for eta in (1 / 16, 1 / 64, 1 / 256):
        g = h + eta * k + eta**2 * d
        diff = block(p, push(g, push(g, p))) - second
        b, omega, a = {}, {}, {}
        for i in range(n):
            ii = slice(3 * i, 3 * i + 3)
            diag = diff[ii, ii]
            b[i] = norm(diag / 4 - np.trace(diag) * np.eye(3) / 8, 2)
            for j in range(i + 1, n):
                jj = slice(3 * j, 3 * j + 3)
                omega[i, j] = norm(diff[ii, jj]) / 8
                # X_i coefficient, obtained from Y_i input and Z_i output.
                m = edges[i, j].T @ x
                out = sum(m[v] * word(size, {i: 3, j: v + 1}) for v in range(3))
                a[i, j] = abs(np.vdot(out, push(g - h, p[3 * i + 1]))) / (2 * len(h))
        T, E = certify(n, edges, x, z, b, omega, a)
        total = sqrt(sum(t * t for t in T.values()))
        true = norm(g - h) / sqrt(len(h))
        assert true <= total
        # Independently check every local certificate on the actual residual.
        remainder = g - h
        for i in range(n):
            local = norm(push(remainder, p[3 * i:3 * i + 3])) / sqrt(8 * len(h))
            assert local <= T[i] + 1e-12
            for j in range(i + 1, n):
                B = eta**2 * perturb[i, j]
                assert norm(B) <= E[i, j] + 1e-12
                for u, v in product(range(3), repeat=2):
                    remainder -= B[u, v] * word(size, {i: u + 1, j: v + 1})
        if previous is not None:
            assert 0.995 < (total / eta) / previous < 1.005
        previous = total / eta
        print(f"{eta:<10.7f} {true:>13.8f} {total:>20.6g} {total / eta:>13.6g}")


if __name__ == "__main__":
    path_check()
    dense_check()
    print("Synthetic matrices only. No experimental input.")
