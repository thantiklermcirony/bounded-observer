"""Checks for the three-reader counterexample in Complex.md.
Run with Python 3.10+ and NumPy. No input data, downloads or file writes.
"""
from itertools import product, combinations
from math import sqrt
from functools import reduce
import numpy as np


def same(a, b):
    np.testing.assert_allclose(a, b, atol=2e-12, rtol=0)


def projector(state):
    return np.outer(state, state.conj())


def marginal(amplitude, keep):
    # Row index is the verifier. The next three axes are reader qubits.
    a = amplitude.reshape(-1, 2, 2, 2)
    axes = [j+1 for j in keep]
    a = a.transpose(axes + [j for j in range(4) if j not in axes])
    a = a.reshape(2**len(keep), -1)
    return a @ a.conj().T


def honest_state(s, t, r):
    if r == 1:
        c = [1j*s*t, (s+1j*t)/sqrt(3), 1/sqrt(3), 0]
    else:
        c = [0, 1j*s*t/sqrt(3), (s+1j*t)/sqrt(3), 1]
    return np.array(c) / sqrt(2)


def run():
    signs = (1, -1)
    words = list(product(signs, repeat=3))
    outcomes = list(product(range(3), signs))
    identity = np.eye(2)
    pauli = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]])
    z = np.array([[1, 1], [1, -1], [1, 1j], [1, -1j], [sqrt(2), 0], [0, sqrt(2)]])/sqrt(2)
    for a, (k, b) in enumerate(outcomes):
        same(pauli[k] @ z[a], b*z[a])
    T = np.array([[u**3, sqrt(3)*u*u*v, sqrt(3)*u*v*v, v**3] for u, v in z])
    same(T.conj().T @ T, 1.5*np.eye(4))
    W = sqrt(2/3)*T
    same(W.conj().T @ W, np.eye(4))

    honest = np.stack([honest_state(*x) for x in words])
    same(np.linalg.norm(honest, axis=1), 1)
    honest_probs = np.abs(W @ honest.T)**2
    expected = np.array([[x[k] == b for x in words] for k, b in outcomes])/3
    same(honest_probs, expected)
    honest_marginal = honest.T @ honest.conj() / len(words)
    same(honest_marginal, np.eye(4)/4)

    psi = np.array([[a.bit_count() == j for a in range(8)] for j in range(4)], float)
    psi /= 2*np.linalg.norm(psi, axis=1, keepdims=True)
    same(psi @ psi.conj().T, honest_marginal)
    output = W @ psi
    same(output, [np.kron(np.kron(v, v), v)/sqrt(6) for v in z])
    same(np.linalg.norm(output, axis=1)**2, np.full(6, 1/6))
    print("All eight words calibrated. Both verifier marginals equal I_4/4.")

    # Condition first on activity. Each transcript includes outcome, role,
    # and every individual answer. Input ports are fixed by outcome and role.
    active = np.zeros((6, 3, 8))
    baseline = np.zeros_like(active)
    for a, (k, b) in enumerate(outcomes):
        for role in range(3):
            for m, answers in enumerate(words):
                ops = [(identity + y*(pauli[k] if j == role else identity))/2
                       for j, y in enumerate(answers)]
                active[a, role, m] = np.vdot(output[a], reduce(np.kron, ops) @ output[a]).real/3
                for col, x in enumerate(words):
                    answer = tuple(x[k] if j == role else 1 for j in range(3))
                    if answer == answers:
                        baseline[a, role, m] += honest_probs[a, col]/(3*len(words))
    same(active.sum(), 1)
    same(active, baseline)
    assert np.count_nonzero(active > 1e-12) == 18
    same(active[active > 1e-12], 1/18)
    for tau in (0.25, 0.5, 0.71):
        # Anchors always give all plus. Its other seven answer cells vanish.
        anchor = np.array([tau] + [0.]*7)
        same(np.r_[anchor, (1-tau)*active.ravel()], np.r_[anchor, (1-tau)*baseline.ravel()])
    print("Full active law agrees on 144 cells. All three anchor weights checked.")

    swap = np.eye(4)[[0, 2, 1, 3]]
    for pair in combinations(range(3), 2):
        rho = marginal(psi, pair)
        same(rho, (np.eye(4)+swap)/6)
        same(np.linalg.eigvalsh(rho), [0, 1/3, 1/3, 1/3])
        for v, w in product(z, repeat=2):
            F, G = projector(v), projector(w)
            val = np.trace(rho @ np.kron(F, G))
            same(val, (np.trace(F)*np.trace(G)+np.trace(F@G))/6)
            assert val.real > 0
    print("All three pair marginals equal the symmetric projector divided by three.")

    L = np.einsum("wi,ijk->wjk", words, pauli)
    same(L @ L, np.tile(3*identity, (8, 1, 1)))
    F = (identity + L/sqrt(3))/8
    same(F.sum(axis=0), identity)
    assert np.linalg.eigvalsh(F).min() > -2e-12
    same((sqrt(3)*identity - L) @ F, 0)
    upper = 0.5 + sqrt(3)*np.trace(identity)/12
    for site in range(3):
        p = 0.0
        for a, (k, b) in enumerate(outcomes):
            local = marginal(output[a], (site,))
            same(local, projector(z[a])/6)
            for x, effect in zip(words, F):
                if x[k] == b:
                    p += np.trace(local @ effect).real
        same(p, upper)
    print(f"Single-reader optimal advance success at every site {upper:.12f}.")
    print("Finite checks passed.")


if __name__ == "__main__":
    run()
