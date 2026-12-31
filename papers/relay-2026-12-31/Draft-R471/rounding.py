"""R471. Check signed Clifford averaging and dimension rounding in small examples.

The group code uses n low bits for the increasing word and one high bit
for the central minus sign. All traces of P below are unnormalized.
Only the generator errors and the individual word errors use normalized HS.
"""
import os
for key in ("OPENBLAS_NUM_THREADS", "MKL_NUM_THREADS", "OMP_NUM_THREADS"):
    os.environ[key] = "1"

import numpy as np


TOL = 2e-10
I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]], dtype=complex)
Z = np.diag([1., -1.]).astype(complex)


def group(n):
    """mul[g,h] and digit matrix for z^s x_1^a1 ... x_n^an."""
    codes = np.arange(2 << n)
    bits = (codes[:, None] >> np.arange(n)) & 1
    inversions = bits @ np.tril(np.ones((n, n), dtype=int), -1) @ bits.T
    mul = codes[:, None] ^ codes[None, :] ^ ((inversions % 2) << n)
    assert np.all(np.sort(mul, axis=1) == codes)
    assert np.all(mul[1 << n] == (codes ^ (1 << n)))
    assert np.array_equal(mul[mul[:, :, None], codes], mul[codes[:, None, None], mul])
    return mul, bits


def audit(gamma):
    n, d, _ = gamma.shape
    mul, bits = group(n)
    size = len(mul)
    unit = np.eye(d)
    assert np.max(np.abs(gamma - gamma.conj().transpose(0, 2, 1))) < TOL
    assert np.max(np.abs(gamma @ gamma - unit)) < TOL

    # Only i>j can be out of order when multiplying two increasing words.
    e = np.zeros((n, n))
    for i in range(n):
        for j in range(i):
            anti = gamma[i] @ gamma[j] + gamma[j] @ gamma[i]
            e[i, j] = np.linalg.norm(anti) / np.sqrt(d)
    swaps = bits @ e @ bits.T
    rho = np.empty((size, d, d), dtype=complex)
    for g in range(size):
        word = -unit if g >> n else unit
        for i in np.flatnonzero(bits[g]):
            word = word @ gamma[i]
        rho[g] = word
    defects = rho[:, None] @ rho[None, :] - rho[mul]
    defect2 = np.sum(np.abs(defects)**2, axis=(-2, -1)) / d
    assert np.all(np.sqrt(defect2) <= swaps + TOL)

    # V has block h equal to rho(h)^* / sqrt(size).
    # Apply L_g by moving row block h to gh, without forming L_g.
    v = rho.conj().transpose(0, 2, 1).reshape(size*d, d) / np.sqrt(size)
    assert np.linalg.norm(v.conj().T @ v - unit) < TOL
    rows = (mul[:, :, None]*d + np.arange(d)).reshape(size, -1)
    p = np.zeros((size*d, size*d), dtype=complex)
    residual = 0.
    for g, move in enumerate(rows):
        lv = np.empty_like(v)
        lv[move] = v
        p += (lv @ lv.conj().T) / size
        residual += np.linalg.norm(lv - v @ rho[g])**2 / size
    for move in rows:
        assert np.max(np.abs(p[np.ix_(move, move)] - p)) < TOL
    assert np.linalg.norm(p[rows[1 << n]] + p) < TOL
    assert abs(np.trace(p) - d) < TOL

    loss = np.trace(p - p @ p).real
    sharp = d * np.mean(swaps**2)
    coarse = d * e.sum()**2
    # Digit independence gives the very same averaged swap bound in closed form.
    formula = d * (e.sum()**2 + e.sum(axis=0) @ e.sum(axis=0)
                   + e.sum(axis=1) @ e.sum(axis=1) + np.sum(e**2)) / 16
    assert abs(sharp - formula) < TOL
    assert abs(residual - d * defect2.mean()) < TOL
    assert -TOL <= loss <= residual + TOL
    assert residual <= sharp + TOL and sharp <= coarse + TOL

    lam = np.linalg.eigvalsh(p)
    assert lam.min() > -TOL and lam.max() < 1 + TOL
    # Half-eigenvalues count in the rank. The tie cases below have exact
    # Pauli or scalar entries. Separate these from resolved off-threshold values.
    dist = np.abs(lam - .5)
    assert np.all((dist < TOL) | (dist > 1e-7))
    ties = int(np.count_nonzero(dist < TOL))
    rank = int(np.count_nonzero(lam > .5 + TOL)) + ties
    assert rank % (1 << (n // 2)) == 0
    assert abs(rank - d) <= 2 * loss + TOL
    return rank, ties, max(0., loss), residual, sharp, coarse


def rotate(ops, scale, rng):
    """Conjugate each generator independently, keeping it an involution."""
    out = []
    for a in ops:
        h = rng.normal(size=a.shape) + 1j*rng.normal(size=a.shape)
        eig, u = np.linalg.eigh((h + h.conj().T) / 2)
        gate = (u * np.exp(1j*scale*eig)) @ u.conj().T
        out.append(gate @ a @ gate.conj().T)
    return np.array(out)


def examples(n):
    rng = np.random.default_rng(47100 + n)
    ops = np.array([X, Y, Z][:n] if n < 4 else
                   [np.kron(X, I), np.kron(Y, I), np.kron(Z, X), np.kron(Z, Y)])
    yield "exact", ops
    yield "small", rotate(ops, .02, rng)
    yield "large", rotate(ops, .45 if n == 2 else .75, rng)
    yield "scalar", np.ones((n, 1, 1), dtype=complex)
    mixed = np.pad(ops, ((0, 0), (0, 1), (0, 1)))
    mixed[:, -1, -1] = 1
    yield "extra", mixed
    if n == 4:
        yield "repeat", np.array([X, Y, Z, X])


if __name__ == "__main__":
    print("n case    d unit rank ties        loss    residual    avg-swap      coarse")
    count = 0
    for n in (2, 3, 4):
        for label, gamma in examples(n):
            d = gamma.shape[1]
            r, ties, loss, residual, sharp, coarse = audit(gamma)
            if label == "exact":
                assert r == d and sharp == 0 and loss < TOL
            if label == "small":
                assert r == d and 0 < sharp < .5 and ties == 0
            if label == "scalar" and n == 2:
                assert r == ties == 2 and abs(2*loss - 1) < TOL
            print(f"{n} {label:7s} {d} {1 << (n//2):4d} {r:4d} {ties:4d}"
                  f" {loss:11.7f} {residual:11.7f} {sharp:11.7f} {coarse:11.7f}")
            count += 1
    print(count, "examples passed. The two-generator scalar case saturates the rank bound.")
