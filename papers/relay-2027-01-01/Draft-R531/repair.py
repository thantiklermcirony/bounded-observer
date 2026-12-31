"""Repair.md. Finite NumPy checks, no experimental data or file access."""
from itertools import combinations, product
import numpy as np


def same(a, b):
    np.testing.assert_allclose(a, b, rtol=0, atol=2e-10)


def rank(A):
    return np.linalg.matrix_rank(A, tol=1e-10)


def coordinates(indices):
    return (2*np.asarray(indices, int)[:, None] + np.arange(2)).ravel()


def phase_image(n):
    # Character.md: the first minus sign rotates all other pairs.
    A = np.zeros((2*n, n+1), complex)
    A[:2, :2] = np.eye(2)
    for j in range(1, n):
        A[2*j, :2] = (1, np.exp(1j*j))
        A[2*j:2*j+2, j+1] = (-1, 1)
    return np.linalg.qr(A)[0]


Z = np.array([[1, 1], [1, -1], [1, 1j], [1, -1j],
              [np.sqrt(2), 0], [0, np.sqrt(2)]])/np.sqrt(2)
CUBES = np.array([np.kron(v, np.kron(v, v)) for v in Z])
BASE = np.linalg.svd(CUBES, full_matrices=False)[0][:, :4]


def cubic_image(n, core):
    # Complex.md in pair order. Every new pair sums to the first core pair.
    extra = sorted(set(range(n)) - set(core))
    A = np.zeros((2*n, n+1), complex)
    A[coordinates(core), :4] = BASE
    for j, i in enumerate(extra, 4):
        A[2*i, :4] = BASE[0] + BASE[1]
        A[2*i:2*i+2, j] = (-1, 1)
    assert rank(A) == n+1
    return np.linalg.qr(A)[0], extra


def sections(H):
    n = H.shape[1]-1
    same(H.conj().T @ H, np.eye(n+1))
    count = 0
    for free in combinations(range(n), 2):
        checked = np.delete(np.arange(n), free)
        # Exhaust all sections through six bits, then sample two per free pair.
        signs = (product((0, 1), repeat=n-2) if n <= 6
                 else (np.zeros(n-2, int), checked % 2))
        for s in signs:
            wrong = 2*checked + 1 - np.asarray(s, int)
            restriction = H[wrong]
            assert rank(restriction) == n-2
            section = H @ np.linalg.svd(restriction)[2][n-2:].conj().T
            assert section.shape == (2*n, 3)
            same(section[wrong], 0)
            A = section[coordinates(free)]
            assert rank(A) == 3
            normal = np.linalg.svd(A)[0][:, -1]
            same(abs(normal), 0.5)
            M = (2*normal.conj()*[1, 1, -1, -1])[:, None]*A
            same(M[0]+M[1], M[2]+M[3])
            lift = section @ np.linalg.pinv(M)
            same(lift @ M, section)
            for b, c in product(range(2), repeat=2):
                target = np.eye(4)[b]+np.eye(4)[2+c]
                ray = lift @ target
                excluded = np.r_[wrong, 2*free[0]+1-b, 2*free[1]+1-c]
                assert rank(H[excluded]) == n
                expected = np.ones(2*n)
                expected[excluded] = 0
                same(abs(ray), expected)
            count += 1
    return count


def unchecked(n, core):
    H, extra = cubic_image(n, core)
    rows = np.zeros((2*n, 8), complex)
    rows[coordinates(core)] = CUBES
    rows[2*np.asarray(extra, int)] = CUBES[0]+CUBES[1]
    rows /= np.sqrt(2*n)
    same(H @ (H.conj().T @ rows), rows)
    assert rank(H.conj().T @ rows) == 4
    # Honest words on the core, with all added signs plus.
    honest = []
    for bits in product(range(2), repeat=3):
        wrong = 2*np.asarray(core)+1-bits
        excluded = np.r_[wrong, 2*np.asarray(extra, int)+1]
        ray = H @ np.linalg.svd(H[excluded])[2][-1].conj()
        expected = np.ones(2*n)/n
        expected[excluded] = 0
        same(abs(ray)**2, expected)
        honest.append(ray)
    same(rows @ rows.conj().T, np.array(honest).T @ np.array(honest).conj()/8)
    # Every individual active answer is deterministic given the row and role.
    identity = np.eye(2)
    obs = [identity]*n
    for j, i in enumerate(core):
        basis = Z[2*j:2*j+2]
        obs[i] = basis.T @ np.diag([1, -1]) @ basis.conj()
    for role in range(3):
        a = np.moveaxis(rows.reshape(n, 2, 2, 2, 2), 2+role, 2).reshape(n, 2, 2, 4)
        same(np.asarray(obs)[:, None] @ a, a*np.array([1, -1])[None, :, None, None])
    # Bypass the verifier. Pair marginals dominate the symmetric projector / n.
    sym = (np.eye(4)+np.eye(4)[[0, 2, 1, 3]])/2
    for j, k in combinations(range(3), 2):
        a = rows.reshape(-1, 2, 2, 2).transpose(j+1, k+1, 0, 4-j-k).reshape(4, -1)
        rho = a @ a.conj().T
        assert np.linalg.eigvalsh(rho-sym/n).min() > -2e-10
        for i, op in enumerate(obs):
            loss = (1-np.trace(rho @ np.kron(op, op)).real)/2
            if i in core:
                assert loss >= 1/n-2e-10
            else:
                same(loss, 0)


if __name__ == "__main__":
    assert rank(CUBES) == 4
    for n in (2, 3, 4, 5, 6, 16):
        total = sections(phase_image(n))
        if n >= 3:
            total += sections(cubic_image(n, (0, 1, 2))[0])
        triples = list(combinations(range(n), 3)) if n <= 6 else [(0, 1, 2), (2, 8, 15)]
        for core in triples:
            unchecked(n, core)
        print(f"n={n}: {total} sections, {4*total} calibrated lifts, {len(triples)} unchecked triples")
