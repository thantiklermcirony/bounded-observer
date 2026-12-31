"""Check the intermediate bounds of Extraction.md. Python 3.11 and NumPy only.

Vectors use verifier index first, then three local factors and a spectator.
Output registers are labelled in ascending index order even for a reversed
sequence of local operations. Numerical checks are finite examples only.
"""

from itertools import product

import numpy as np
from numpy.linalg import eigvalsh, norm


SIGNS = (-1, 1)
I = np.eye(2)
X = np.array([[0, 1], [1, 0]], dtype=complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1])
EMBED = np.vstack((I, np.zeros_like(I)))
RNG = np.random.default_rng(5312026)


def equal(a, b):
    np.testing.assert_allclose(a, b, atol=3e-12, rtol=3e-12)


def le(a, b):
    if a > b + 3e-12 * max(1, abs(a), abs(b)):
        raise AssertionError(f"{a} > {b}")


def kron(*arrays):
    a = 1.
    for b in arrays:
        a = np.kron(a, b)
    return a


def random_complex(shape):
    return RNG.normal(size=shape) + 1j * RNG.normal(size=shape)


def unitary():
    return np.linalg.qr(random_complex((2, 2)))[0]


def psi(word):
    return np.r_[1., np.array(word) / np.sqrt(len(word))] / np.sqrt(2)


def fixture(kind, n):
    # Original sign contractions, before dilation.
    a = np.empty((3, n + 1, 2, 2), complex)
    if kind == "Bell":
        # First two readers mirror X,Y,Z. The third is idle.
        a[:] = I
        a[0, 1:] = [X, Y, Z]
        a[1, 1:] = a[0, 1:].transpose(0, 2, 1)
        omega = kron(I.ravel(), [1, 1j], [1, 0]) / 2
        state = np.array([omega / np.sqrt(2)] + [
            kron(p, I, I, I) @ omega / np.sqrt(2*n) for p in (X, Y, Z)])
    elif kind == "unsharp":
        for j, i in product(range(3), range(n + 1)):
            u = unitary()
            a[j, i] = (u * RNG.uniform(-.97, .97, 2)) @ u.conj().T
        state = random_complex((n + 1, 16))
    else:
        u = [unitary() for _ in range(3)]
        labels = np.array([[1, 1, -1], [-1, 1, 1]])[:, :n]
        anchors = np.array([[1, -1], [-1, 1], [-1, -1]])
        for j in range(3):
            signs = np.column_stack([anchors[j], anchors[j, :, None] * labels])
            for i in range(n + 1):
                a[j, i] = (u[j] * signs[:, i]) @ u[j].conj().T
        state = np.zeros((n + 1, 16), complex)
        for t, spectator in enumerate(([1, 0], [.6, .8j])):
            sector = kron(*(q[:, t] for q in u), spectator)
            state += (1, 2j)[t] * np.outer(psi(labels[t]), sector) / np.sqrt(5)
        if kind == "near":
            noise = random_complex(state.shape)
            state += .0002 * noise / norm(noise)
            a[0, 1] *= 1 - 2e-8
    return state / norm(state), a


def dilate(a):
    # Remove machine roundoff at the exact +/-1 eigenvalues of reflections.
    eig, u = np.linalg.eigh(a)
    le(np.max(abs(eig)), 1.)
    defect = 1 - eig**2
    defect[abs(defect) < 1e-13] = 0
    d = (u * np.sqrt(defect)) @ u.conj().T
    big = np.block([[a, d], [d, -a]])
    equal(big @ big, np.eye(4))
    equal(big, big.conj().T)
    equal(EMBED.T @ big @ EMBED, a)
    return big


def direct_loss(vectors, settings, answer):
    """Enumerate all original local POVM outcomes on unnormalised vectors."""
    total = loss = 0.
    for answers in product(SIGNS, repeat=3):
        effects = [(I + s * a) / 2 for s, a in zip(answers, settings)]
        probability = np.vdot(vectors, vectors @ kron(*effects, I).T)
        equal(probability.imag, 0.)
        le(0., probability.real)
        total += probability.real
        if np.prod(answers) != answer:
            loss += probability.real
    equal(total, norm(vectors)**2)
    return loss


def sequence(ops, reverse=False):
    """Return an array of local Kraus blocks indexed by canonical sign words."""
    blocks = []
    for word in product(SIGNS, repeat=len(ops)):
        w = np.eye(4)
        order = range(len(ops))
        for i in reversed(order) if reverse else order:
            w = (w + word[i] * ops[i] @ w) / 2
        blocks.append(w)
    w = np.array(blocks)
    flat = w.reshape(-1, 4)
    equal(flat.conj().T @ flat, np.eye(4))
    return w


def local(blocks, j, vector):
    """Apply a single reader's blocks. Keep output signs on the leading axis."""
    shape = vector.shape[:-1]
    tensors = vector.reshape(*shape, 4, 4, 4, 2)
    front = np.moveaxis(tensors, len(shape) + j, 0)
    out = np.tensordot(blocks, front, axes=([2], [0]))
    return np.moveaxis(out, 1, 1 + len(shape) + j).reshape(len(blocks), *shape, -1)


def check_projectors(words, target):
    n = len(words[0])
    eye = np.eye(n+1)
    projectors = np.array([np.outer(t, t) for t in target])
    for x, y in product(range(len(words)), repeat=2):
        overlap = 1 - np.count_nonzero(words[x] != words[y]) / n
        equal(target[x] @ target[y], overlap)
        equal(eigvalsh(projectors[x] + projectors[y])[-1], 1 + overlap)
        if x != y:
            le(1 + overlap, 2 - 1/n)
        for z in range(len(words)):
            all_bad = eye - projectors[x] if x == y == z else eye
            sum_bad = 3*eye - projectors[x] - projectors[y] - projectors[z]
            if x == y == z:
                equal(sum_bad, 3 * all_bad)
            le(0., eigvalsh(n * sum_bad - all_bad)[0])


def verify(kind, n, tau):
    original, small = fixture(kind, n)
    a = np.array([[dilate(h) for h in row] for row in small])
    state = original @ kron(EMBED, EMBED, EMBED, I).T
    v = state[0]
    w = np.sqrt(n) * state[1:]
    equal(norm(v)**2 + norm(w)**2 / n, 1.)
    s = kron(*a[:, 0], I)
    av = norm(s @ v - v)
    aw = np.array([norm(s @ t - t) for t in w])
    # Use squared norms for reported losses, avoiding cancellation near zero.
    p = norm((state - state @ s.T) / 2)**2
    equal(p, direct_loss(original, small[:, 0], 1))
    equal(av**2 + norm(aw)**2 / n, 4*p)
    r, d, dp = np.zeros((3, 3, n))
    ops = a[:, 1:] @ a[:, :1]
    active = 0.
    for j, i in product(range(3), range(n)):
        settings = [i+1 if h == j else 0 for h in range(3)]
        m = kron(*(a[h, b] for h, b in enumerate(settings)), I)
        pji = m @ s
        equal(pji, kron(*(ops[j, i] if h == j else np.eye(4)
                          for h in range(3)), I))
        ri = r[j, i] = norm(m @ v - w[i])
        di = d[j, i] = norm(pji @ v - w[i])
        dpi = dp[j, i] = norm(pji @ w[i] - v)
        le(di, ri + av)
        le(dpi, ri + aw[i])
        subtotal = 0.
        for y in SIGNS:
            eta = (v + y * w[i]) / np.sqrt(2*n)
            raw = original[0] / np.sqrt(2*n) + y * original[i+1] / np.sqrt(2)
            prob = norm((eta - y * m @ eta) / 2)**2
            equal(prob, direct_loss(raw, small[range(3), settings], y))
            subtotal += prob
        equal(subtotal, ri**2 / (2*n))
        active += subtotal / 3
    equal(norm(r)**2, 6*n*active)
    loss = tau*p + (1-tau)*active
    le(p + active, loss / min(tau, 1-tau))
    energy = norm(d)**2 + norm(dp)**2
    le(energy, 24*n*(p + active))

    # Apply all three local word isometries to the entire state at once.
    full = [sequence(row) for row in ops]
    words = np.array(list(product(SIGNS, repeat=n)))
    size = len(words)
    out = np.einsum("aij,bkl,cmq,rjlqt->rabcikmt", *full,
                    state.reshape(n+1, 4, 4, 4, 2), optimize=True)
    out = out.reshape(n+1, size, size, size, -1)
    equal(norm(out), 1.)
    target = np.array([psi(x) for x in words])
    check_projectors(words, target)
    prefix, bound, actual = np.zeros((3, 3, n))
    wrong_order = None
    sum_bad = 0.
    for j in range(3):
        k, h = (j+1) % 3, (j+2) % 3
        # Move the jth output register to the first word axis.
        block = np.moveaxis(out, 1+j, 1).reshape(n+1, size, -1)
        for i in range(n):
            f = sequence(ops[j, :i])
            g = sequence(ops[k, :i], reverse=True)
            fv, gv = local(f, j, v), local(g, k, v)
            fw, gw = local(f, j, w[i]), local(g, k, w[i])
            lim = prefix[j, i] = np.sum(d[j, :i] + d[k, :i]) / np.sqrt(2)
            le(norm(fv - gv), lim)
            le(norm(fw - gw), norm(fv - gv) + 2*d[h, i])
            if kind == "Bell" and j == 0 and i == 2:
                wrong_order = norm(fv - local(sequence(ops[k, :i]), k, v))
                equal(norm(fv - gv), 0.)
                equal(wrong_order, 1 / np.sqrt(2))
            b = sequence(ops[j, i:i+1])
            remote = sequence(ops[k, i:i+1])
            equal(norm(local(b, j, v) - local(remote, k, v)),
                  norm(local(ops[j, i:i+1], j, v)
                       - local(ops[k, i:i+1], k, v)) / np.sqrt(2))
            single = np.hypot(d[j, i], dp[j, i]) / np.sqrt(2)
            equal(norm(local(b, j, w[i]) - np.array(SIGNS)[:, None]
                       * local(b, j, v)), single)
            z = np.array(SIGNS)[:, None, None]
            equal(norm(local(b, j, gw) - z * local(b, j, gv)), single)
            before_tail = norm(local(b, j, fw) - z * local(b, j, fv))
            le(before_tail, single + norm(fv - gv) + norm(fw - gw))
            actual[j, i] = norm(np.sqrt(n) * block[i+1]
                                - words[:, i, None] * block[0])
            equal(actual[j, i], before_tail)
            bound[j, i] = 2*lim + 2*d[h, i] + single
            le(actual[j, i], bound[j, i])
        projection = np.einsum("xi,ixs->xs", target, block)
        bad = norm(block - target.T[:, :, None] * projection)**2
        witness = np.sqrt(2) * target.T[:, :, None] * block[0]
        equal(norm(block - witness)**2, norm(actual[j])**2 / n)
        le(bad, norm(actual[j])**2 / n)
        le(bad, norm(bound[j])**2 / n)
        sum_bad += bad

    idx = np.arange(size)
    diagonal = out[:, idx, idx, idx, :]
    kept = np.einsum("xi,ixs->xs", target, diagonal)
    residual = out.copy()
    residual[:, idx, idx, idx, :] -= target.T[:, :, None] * kept
    fail = norm(residual)**2
    equal(fail, 1 - norm(kept)**2)
    le(fail, n * sum_bad)
    le(n * sum_bad, norm(bound)**2)
    triangle = np.tril(np.ones((n, n)), -1)
    le(norm(triangle, 2), np.sqrt(n * (n-1) / 2))
    equal(prefix, (d + np.roll(d, -1, axis=0)) @ triangle.T / np.sqrt(2))
    le(norm(prefix), np.sqrt(n * (n-1)) * norm(d))
    c = 2*np.sqrt(n * (n-1)) + 2 + 1/np.sqrt(2)
    le(norm(bound), c * np.sqrt(energy))
    predicted = min(1., c**2 * 24*n*loss / min(tau, 1-tau))
    le(fail, predicted)
    if kind == "exact":
        equal(loss, 0.)
        equal(fail, 0.)
    if kind == "near":
        if not 0 < loss < 1e-6 or not 0 < fail < predicted < 1:
            raise AssertionError("Near-perfect test must be nontrivial")
    if kind == "exact":
        print(f"{kind:7} n={n} tau={tau:.2f} loss and extraction failure zero within tolerance")
    else:
        print(f"{kind:7} n={n} tau={tau:.2f} loss={loss:.6g} "
              f"extraction_failure={fail:.6g} bound={predicted:.6g}")
    if wrong_order is not None:
        print(f"Bell prefix discrepancy reversed=0 same_order={wrong_order:.9f}")


if __name__ == "__main__":
    verify("exact", 1, .35)
    verify("exact", 3, .50)
    verify("near", 3, .35)
    verify("Bell", 3, .50)
    verify("unsharp", 2, .70)
    print("All finite checks passed.")

