"""Finite checks for Robust.md. Synthetic data only.

Run python -B robust.py with extract.py and repair.py alongside this file.
Rows of the verifier isometry are ordered by port, then plus and minus.
Output registers use the lexicographic sign order (-1,+1).
"""

from itertools import product

import numpy as np
from numpy.linalg import eigvalsh, norm, svd

from extract import (EMBED, I, SIGNS, X, Y, Z, dilate, direct_loss, equal,
                     kron, le, local, random_complex, sequence, unitary)
from repair import CUBES, cubic_image, phase_image


def words(n):
    return np.array(list(product(SIGNS, repeat=n)), dtype=int)


def wrong(word):
    return 2*np.arange(len(word)) + (1+word)//2


def read(ops, site, vectors, reverse=False):
    return local(sequence(ops, reverse=reverse), site, vectors)


def act(op, site, vectors):
    return local(op[None], site, vectors)[0]


def calibrate(h, n):
    equal(h.conj().T @ h, np.eye(n+1))
    rays = []
    for word in words(n):
        erased = h[wrong(word)]
        vals = eigvalsh(erased.conj().T @ erased)
        equal(vals[0], 0.)
        le(1/(1+(n-1)**2), vals[1])
        ray = h @ svd(erased)[2][-1].conj()
        probabilities = np.ones(2*n)/n
        probabilities[wrong(word)] = 0
        equal(abs(ray)**2, probabilities)
        rays.append(ray)
    return np.array(rays)


def fixture(kind, h, n, rays):
    """Return original binary sign contractions and a purification in the image."""
    a = np.empty((3, n+1, 2, 2), complex)
    if kind == "adversary":
        # The cubic counterexample passes all original tests. Pair checks detect it.
        a[:] = I
        a[:, 1:] = [X, Y, Z]
        state = np.kron(CUBES, np.array([1., 0.])) / np.sqrt(6)
    elif kind == "unsharp":
        for j, i in product(range(3), range(n+1)):
            u = unitary()
            a[j, i] = (u * np.array([.73, -.92])) @ u.conj().T
        state = h @ random_complex((n+1, 16))
    else:
        # Two occupied words. The unobserved spectator makes the input mixed.
        u = [unitary() for _ in range(3)]
        indices = [1, 2**n-2]
        labels = words(n)[indices]
        anchors = np.array([[1, -1], [-1, 1], [-1, -1]])
        for j in range(3):
            signs = np.column_stack([anchors[j], anchors[j, :, None]*labels])
            for i in range(n+1):
                a[j, i] = (u[j]*signs[:, i]) @ u[j].conj().T
        state = np.zeros((2*n, 16), complex)
        for b, spectator in enumerate(([1, 0], [.6, .8j])):
            sector = kron(*(p[:, b] for p in u), spectator)
            state += (1, 2j)[b] * np.outer(rays[indices[b]], sector)/np.sqrt(5)
        if kind == "near":
            noise = h @ random_complex((n+1, 16))
            state += 1e-5 * noise/norm(noise)
            rot = np.cos(1e-5)*I + 1j*np.sin(1e-5)*X
            a[1, 0] = rot @ a[1, 0] @ rot.conj().T
            a[0, 1] *= 1 - 1e-10
    state /= norm(state)
    equal(h @ (h.conj().T @ state), state)
    return state, a


def active_errors(ops, site, vectors):
    """Residual at each port. Leading axes may include a register of A."""
    errors = []
    for i, op in enumerate(ops):
        pair = vectors[..., 2*i:2*i+2, :]
        errors.append(norm(act(op, site, pair) - pair*np.array([[1], [-1]])))
    return np.array(errors)


def game(original, small, n):
    t = n-2
    a = np.array([[dilate(m) for m in row] for row in small])
    state = original @ kron(EMBED, EMBED, EMBED, I).T
    ops = a[:, 1:] @ a[:, :1]
    anchor = kron(*a[:, 0], I)
    p = norm((state - state @ anchor.T)/2)**2
    equal(p, direct_loss(original, small[:, 0], 1))
    losses = np.zeros(3)
    pair_losses = np.zeros(t)
    for j, i in product(range(3), range(n)):
        ports = [i+1 if k == j else 0 for k in range(3)]
        m = kron(*a[range(3), ports], I)
        for b, sign in enumerate((1, -1)):
            row = 2*i+b
            prob = norm((state[row] - sign*m @ state[row])/2)**2
            equal(prob, direct_loss(original[row], small[range(3), ports], sign))
            losses[j] += prob
    transfer = np.zeros(t)
    for i in range(t):
        ports = [i+1, i+1, 0]
        m = kron(*a[range(3), ports], I)
        pair_losses[i] = norm((state - state @ m.T)/2)**2
        equal(pair_losses[i], direct_loss(original, small[range(3), ports], 1))
        transfer[i] = norm(act(ops[0, i], 0, state)
                           - act(ops[1, i].conj().T, 1, state))
        equal(transfer[i], norm(state @ (m @ anchor).T - state))
        le(transfer[i], 2*(np.sqrt(p) + np.sqrt(pair_losses[i])))
    alpha = 2*(np.sqrt(p) + np.sqrt(losses.max()))
    rho = np.sqrt(2)*np.sum(np.sqrt(p) + np.sqrt(pair_losses))
    errors = np.array([active_errors(ops[j], j, state) for j in range(3)])
    for j in range(3):
        le(norm(errors[j]), 2*(np.sqrt(p)+np.sqrt(losses[j])))
    return state, ops, errors, transfer, alpha, rho, p, losses, pair_losses


def prefix_and_sections(h, n, rays, state, ops, errors, transfer, alpha, rho):
    t = n-2
    checked = words(t)
    for i in range(t+1):
        f = read(ops[0, :i], 0, state)
        g = read(ops[1, :i].conj().transpose(0, 2, 1), 1, state, reverse=True)
        le(norm(f-g), np.sum(transfer[:i])/np.sqrt(2))
        le(norm(f-g), rho)
    # f is the complete coherent readout of checked signs at A.
    bad = np.array([f[k, wrong(s)] for k, s in enumerate(checked)])
    for i in range(t):
        le(norm(bad[:, i]), errors[0, i]/2 + np.sum(transfer[:i])/np.sqrt(2))
    le(norm(bad), alpha/2 + np.sqrt(t)*rho)
    delta = np.sqrt(n*t)*(alpha/2 + np.sqrt(t)*rho)
    projected = np.empty_like(f)
    rotation = np.ones((len(checked), 4), complex)
    for k, s in enumerate(checked):
        excluded = wrong(s)
        basis = h @ svd(h[excluded])[2][t:].conj().T
        equal(basis.shape, (2*n, 3))
        projected[k] = basis @ (basis.conj().T @ f[k])
        equal(projected[k, excluded], 0.)
        # Explicitly zero the excluded rows by the calibrated single flips.
        corrected = f[k].copy()
        for a, row in enumerate(excluded):
            flipped = s.copy()
            flipped[a] *= -1
            target = np.r_[flipped, 1, 1]
            idx = np.flatnonzero(np.all(words(n) == target, axis=1))[0]
            ray = rays[idx]
            equal(abs(ray[row]), 1/np.sqrt(n))
            corrected -= np.outer(ray/ray[row], f[k, row])
        equal(corrected[excluded], 0.)
        equal(h @ (h.conj().T @ corrected), corrected)
        le(norm(projected[k]-f[k]), norm(corrected-f[k]))
        le(norm(corrected-f[k]), np.sqrt(n*t)*norm(bad[k]))
        normal = svd(basis[-4:])[0][:, -1]
        equal(abs(normal), .5)
        rotation[k] = 2*normal.conj()*[1, 1, -1, -1]
    le(norm(projected-f), delta)
    residual = np.array([active_errors(ops[j], j, projected) for j in range(3)])
    for j in range(3):
        le(norm(residual[j]), norm(errors[j]) + 2*delta + (2*rho if j == 0 else 0))
    return f, projected, rotation, delta, residual


def remaining(f, projected, rotation, ops, residual, n, R):
    # The phases are used only for the proof, never fed to a reader.
    u = projected[:, -4:] * rotation[:, :, None]
    v = u[:, 0] + u[:, 1]
    equal(v, u[:, 2] + u[:, 3])
    diff = [u[:, i] - u[:, i+1] for i in (0, 2)]
    for j, i in product(range(3), range(2)):
        op = ops[j, i-2]
        d = norm(act(op, j, v) - diff[i])
        dp = norm(act(op, j, diff[i]) - v)
        equal(d**2+dp**2, 2*residual[j, i-2]**2)
        le(d, np.sqrt(2)*R)
        le(residual[j, i-2], R)

    def distance(z):
        return norm(read(ops[0, -2:-1], 0, z) - read(ops[1, -2:-1], 1, z))

    ell = distance(v)
    le(ell, residual[0, -2] + residual[1, -2])
    le(distance(diff[1]), ell + 2*np.sqrt(2)*residual[2, -1])
    second = distance(u[:, 2:])
    equal(second**2, (ell**2 + distance(diff[1])**2)/2)
    le(second, ell + 2*residual[2, -1])
    le(second, 4*R)

    def finish(prefix):
        out = read(ops[0, -2:], 0, prefix)
        return out.swapaxes(0, 1).reshape(2**n, 2*n, -1)

    section_words = finish(projected)
    bad = np.array([s[wrong(x)] for s, x in zip(section_words, words(n))])
    equal(bad[:, :-2], 0.)
    equal(norm(bad[:, -2]), residual[0, -2]/2)
    le(norm(bad[:, -1]), residual[0, -1]/2 + second)
    le(norm(bad), np.sqrt(20.5)*R)
    actual = finish(f)
    equal(norm(section_words-actual), norm(projected-f))
    return actual


def finish_checks(state, ops, rays, a_words, n, delta, R, alpha):
    equal(read(ops[0], 0, state), a_words)
    bad = np.array([row[wrong(x)] for row, x in zip(a_words, words(n))])
    le(norm(bad), delta + np.sqrt(20.5)*R)
    r = np.einsum("xu,xuk->xk", rays.conj(), a_words)
    kappa = norm(a_words - rays[:, :, None]*r[:, None, :])
    gap_factor = np.sqrt(1+(n-1)**2)
    le(kappa, gap_factor*norm(bad))
    K = gap_factor*(delta+np.sqrt(20.5)*R)
    le(kappa, K)
    idx = np.arange(2**n)
    costs = []
    for j in (1, 2):
        q = np.array([norm(act(op, j, r) - words(n)[:, i, None]*r)
                      for i, op in enumerate(ops[j])])
        le(norm(q), np.sqrt(n)*(alpha + 2*kappa))
        actual = read(ops[j], j, r)
        actual[idx, idx] -= r
        costs.append(norm(actual))
        le(costs[-1], np.sum(q)/np.sqrt(2))
        le(costs[-1], n*(alpha+2*K)/np.sqrt(2))

    # Evaluate the full three-register projector one A-word block at a time.
    fail = success = overlap_error = 0.
    for i, block in enumerate(a_words):
        output = read(ops[2], 2, read(ops[1], 1, block))
        kept = rays[i].conj() @ output[i, i]
        success += norm(kept)**2
        overlap_error += norm(kept-r[i])**2
        output[i, i] -= np.outer(rays[i], kept)
        fail += norm(output)**2
    equal(fail+success, 1.)
    le(np.sqrt(fail+overlap_error), kappa+sum(costs))
    bound = min(1., (K + np.sqrt(2)*n*(alpha+2*K))**2)
    le(fail, bound)
    return fail, bound


def verify(kind, n, h):
    rays = calibrate(h, n)
    raw, small = fixture(kind, h, n, rays)
    state, ops, errors, transfer, alpha, rho, p, l, q = game(raw, small, n)
    f, projected, rotation, delta, residual = prefix_and_sections(
        h, n, rays, state, ops, errors, transfer, alpha, rho)
    R = alpha + 2*(rho+delta)
    a_words = remaining(f, projected, rotation, ops, residual, n, R)
    fail, bound = finish_checks(state, ops, rays, a_words, n, delta, R, alpha)
    if kind == "exact":
        equal(fail, 0.)
        equal(p+l.sum()+q.sum(), 0.)
        print(f"exact n={n} all losses and failure zero within tolerance")
        return
    if kind == "near" and not (0 < fail < bound < 1):
        raise AssertionError("Near-perfect bound must be nontrivial")
    if kind == "adversary":
        equal(p+l.sum(), 0.)
        equal(q[0], 1/3)
        le(.1, fail)
    print(f"{kind} n={n} anchor={p:.5g} max_active={l.max():.5g} "
          f"max_pair={q.max():.5g} failure={fail:.6g} bound={bound:.5g}")


if __name__ == "__main__":
    cubic = cubic_image(3, (0, 1, 2))[0]
    extended = cubic_image(4, (0, 2, 3))[0]
    verify("exact", 2, phase_image(2))
    verify("exact", 4, extended)
    verify("near", 3, cubic)
    verify("near", 4, phase_image(4))
    verify("unsharp", 4, extended)
    verify("adversary", 3, cubic)
    print("All finite checks passed.")

