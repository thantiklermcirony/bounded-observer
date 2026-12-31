"""R531 internal star experiment. Deterministic finite checks, NumPy only."""

from itertools import product

import numpy as np


X = np.array([[0., 1.], [1., 0.]])
Z = np.diag([1., -1.])


def check(a, b):
    np.testing.assert_allclose(a, b, rtol=0, atol=1e-11)


def kron(*factors):
    out = 1.
    for a in factors:
        out = np.kron(out, a)
    return out


def advance(ops, anticommuting):
    """Test the lower-bound measurement with sigma = I/d."""
    n = len(ops)
    d = len(ops[0])
    eye = np.eye(d)
    total = np.zeros_like(eye)
    weighted = np.zeros_like(eye)
    win = 0.
    for x in product((-1, 1), repeat=n):
        t = sum(s * p for s, p in zip(x, ops))
        if anticommuting:
            check(t @ t, n * eye)
            check(np.linalg.eigvalsh(t)[-1], np.sqrt(n))
        w = eye + t / np.sqrt(n)
        f = w @ w / (2 ** (n + 1))
        assert np.linalg.eigvalsh(f)[0] >= -1e-11
        total += f
        weighted += f @ t
        for s, p in zip(x, ops):
            win += np.trace(f @ (eye + s * p)) / (2 * n * d)
    check(total, eye)
    check(weighted, np.sqrt(n) * eye)
    check(win, (1 + 1 / np.sqrt(n)) / 2)
    return win


def two(n):
    generators = [
        kron(*([Z] * i + [X] + [np.eye(2)] * (n - 2 - i)))
        for i in range(n - 1)
    ] + [kron(*([Z] * (n - 1)))]
    d = 2 ** (n - 1)
    # Coefficient matrices of two-reader vectors in the verifier basis.
    omega = np.eye(d) / np.sqrt(d)
    v = np.array([omega / np.sqrt(2)]
                 + [p @ omega / np.sqrt(2 * n) for p in generators])
    rows = v.reshape(n + 1, -1)
    check(rows @ rows.T, np.diag([.5] + [.5 / n] * n))
    for i, p in enumerate(generators, 1):
        for y in (-1, 1):
            eta = v[0] / np.sqrt(2 * n) + y * v[i] / np.sqrt(2)
            check(np.vdot(eta, eta), 1 / (2 * n))
            check(p @ eta, y * eta)
            check(eta @ p, y * eta)  # second reader measures p transpose
            check(n * eta @ eta.T, (np.eye(d) + y * p) / (2 * d))
    if n == 2:
        swap = np.eye(4)[[0, 2, 1, 3]]
        symmetric = (np.eye(4) + swap) / 2
        phi = omega.ravel()
        check(rows.T @ rows, (symmetric + np.outer(phi, phi)) / 4)
    # Also check a family with nonzero anticommutators.
    advance([X] * (n - 1) + [Z], False)
    best = advance(generators, True)
    print(f"two readers n={n} d={d}  game=1  advance optimum={best:.9f}")


def three():
    # Three occupied word sectors, plus an unused two-dimensional space.
    n = 2
    words = np.array([[1, 1], [-1, 1], [1, -1]])
    anchors = np.array([[1, -1, 1], [-1, 1, 1], [-1, -1, 1]])
    check(np.prod(anchors, axis=0), 1)
    rng = np.random.default_rng(531)
    states = []
    readers = []
    for a in anchors:
        u, _ = np.linalg.qr(rng.normal(size=(5, 5)) + 1j * rng.normal(size=(5, 5)))
        live, spare = u[:, :3], u[:, 3:]
        states.append(live)
        isometry = np.eye(10)[:, :5]
        ports = []
        dilated = []
        signs = np.column_stack([a, a[:, None] * words])
        for k, pauli in enumerate((X, Z, X)):
            t = (k + 1) / 4
            m = ((live * signs[:, k]) @ live.conj().T
                 + t * spare @ pauli @ spare.conj().T)
            defect = np.sqrt(1 - t * t) * spare @ spare.conj().T
            big = np.block([[m, defect], [defect, -m]])
            check(big @ big, np.eye(10))
            check(big @ isometry @ live, isometry @ (live * signs[:, k]))
            ports.append(m)
            dilated.append(big)
        readers.append(ports)
        for k, m in enumerate(ports):
            for h, m2 in enumerate(ports):
                projected = isometry.T @ dilated[k] @ dilated[h] @ isometry
                check(projected @ live, m @ m2 @ live)
                check((m @ m2 - m2 @ m) @ live, 0)
                if k != h:
                    assert np.linalg.norm(projected - m @ m2) > .1
        assert np.linalg.norm(ports[0] @ ports[1] - ports[1] @ ports[0]) > .1

    # Superposition across three sectors with nontrivial phases.
    labels = np.column_stack([np.ones(3) / np.sqrt(2), words / np.sqrt(2*n)])
    weights = np.array([1, 2j, -3]) / np.sqrt(14)
    sectors = np.array([kron(*(u[:, s] for u in states)) for s in range(3)])
    v = labels.T @ (weights[:, None] * sectors)
    check(np.vdot(v, v), 1.)
    b = kron(*(r[0] for r in readers))
    check(b @ v.T, v.T)
    for j, ports in enumerate(readers):
        for i in range(1, n + 1):
            c = kron(*(r[i if h == j else 0] for h, r in enumerate(readers)))
            for y in (-1, 1):
                eta = v[0] / np.sqrt(2*n) + y * v[i] / np.sqrt(2)
                check(c @ eta, y * eta)
        for s, word in enumerate(words):
            local = np.eye(5, dtype=complex)
            for i, y in enumerate(word, 1):
                local = local @ (np.eye(5) + y * ports[i] @ ports[0]) / 2
            read = kron(*(local if h == j else np.eye(5) for h in range(3)))
            check(read @ v.T, weights[s] * np.outer(sectors[s], labels[s]))
    print("three readers n=2  perfect scores and common words on occupied support")
    print("unused space  incompatible effects and nonmultiplicative compression")


if __name__ == "__main__":
    for length in (2, 3, 4, 5, 6):
        two(length)
    three()

