"""Check Faster.md with deterministic finite-dimensional matrix examples.

Place extract.py alongside this file. Run python -B faster.py with NumPy.
"""

from itertools import product

import numpy as np
from numpy.linalg import eigvalsh, norm

from extract import (EMBED, I, SIGNS, dilate, direct_loss, equal, fixture,
                     kron, le, psi)


def step(q, j, vector):
    """Apply q at reader j with spectator last, preserving leading axes."""
    shape = vector.shape[:-1]
    front = np.moveaxis(vector.reshape(*shape, 8, 8, 8, 2), len(shape) + j, 0)
    result = q @ front.reshape(8, -1)
    return np.moveaxis(result.reshape(front.shape), 0, len(shape) + j).reshape(vector.shape)


def sequence(ops, backwards=False):
    """Kraus blocks labelled by port, independently of application order."""
    eye = np.eye(8)
    blocks = []
    for word in product(SIGNS, repeat=len(ops)):
        order = range(len(word))
        w = eye
        for i in reversed(order) if backwards else order:
            w = (eye + word[i]*ops[i]) @ w / 2
        blocks.append(w)
    flat = np.array(blocks).reshape(-1, 8)
    equal(flat.conj().T @ flat, eye)
    return np.array(blocks)


def prepare(kind, n, tau):
    original, small = fixture(kind, n)
    a = np.array([[dilate(h) for h in row] for row in small])
    state = original @ kron(EMBED, EMBED, EMBED, I).T
    v, w = state[0], np.sqrt(n) * state[1:]
    s = kron(*a[:, 0], I)
    p = norm((state - state @ s.T)/2)**2
    equal(p, direct_loss(original, small[:, 0], 1))
    r, d, dp = np.zeros((3, 3, n))
    active = 0.
    ops = a[:, 1:] @ a[:, :1]
    q = np.zeros((3, n, 8, 8), complex)
    for j, i in product(range(3), range(n)):
        settings = [i+1 if h == j else 0 for h in range(3)]
        m = kron(*(a[h, b] for h, b in enumerate(settings)), I)
        u = m @ s
        r[j, i] = norm(m @ v - w[i])
        d[j, i] = norm(u @ v - w[i])
        dp[j, i] = norm(u @ w[i] - v)
        le(d[j, i], r[j, i] + norm(s @ v - v))
        le(dp[j, i], r[j, i] + norm(s @ w[i] - w[i]))
        for y in SIGNS:
            eta = (v + y*w[i]) / np.sqrt(2*n)
            prob = norm((eta - y * m @ eta)/2)**2
            raw = original[0] / np.sqrt(2*n) + y * original[i+1] / np.sqrt(2)
            equal(prob, direct_loss(raw, small[range(3), settings], y))
            active += prob/3
        q[j, i, :4, 4:] = ops[j, i]
        q[j, i, 4:, :4] = ops[j, i].conj().T
        equal(q[j, i], q[j, i].conj().T)
        equal(q[j, i] @ q[j, i], np.eye(8))
    equal(norm(r)**2, 6*n*active)
    loss = tau*p + (1-tau)*active
    plus = np.vstack([np.eye(4), np.eye(4)]) / np.sqrt(2)
    embedded = state @ kron(plus, plus, plus, I).T
    v, w = embedded[0], np.sqrt(n) * embedded[1:]
    e = np.array([[norm(step(q[j, i], j, v) - w[i])
                   for i in range(n)] for j in range(3)])
    equal(e**2, (d**2 + dp**2)/2)
    le(norm(e)**2, 6*n*(np.sqrt(active)+np.sqrt(p))**2)
    le(6*n*(np.sqrt(active)+np.sqrt(p))**2, 6*n*loss/(tau*(1-tau)))
    return v, w, q, e, loss


def check_prefix(q, j, k, i, v, wi, expect_reversal):
    f = sequence(q[j, :i])
    g = sequence(q[k, :i], backwards=True)
    cross = sum(kron(a.conj().T, b) for a, b in zip(f, g))
    expected = np.eye(64)
    x = v.copy()
    squares = telescoping = losses = 0.
    for a in reversed(range(i)):
        qa, qb = q[j, a], q[k, a]
        proj = (np.eye(64) + kron(qa, qb))/2
        equal(proj @ proj, proj)
        equal(proj, proj.conj().T)
        expected = proj @ expected
        dv = (v - step(qa, j, step(qb, k, v)))/2
        dx = (x - step(qa, j, step(qb, k, x)))/2
        telescoping += np.vdot(dv, dx).real
        losses += norm(dx)**2
        gap = norm(step(qa, j, v) - step(qb, k, v))**2
        equal(4*norm(dv)**2, gap)
        squares += gap
        x -= dx
    equal(cross, expected)
    t = np.vdot(v, v - x).real
    equal(t, telescoping)
    equal(losses, norm(v)**2 - norm(x)**2)
    le(losses, 2*t)
    le(t*t, squares * losses / 4)
    le(2*t, squares)
    fv = np.array([step(b, j, v) for b in f])
    gv = np.array([step(b, k, v) for b in g])
    fw = np.array([step(b, j, wi) for b in f])
    gw = np.array([step(b, k, wi) for b in g])
    equal(norm(fv-gv)**2, 2*t)
    if expect_reversal:
        same = np.array([step(b, k, v) for b in sequence(q[k, :i])])
        equal(norm(fv-gv), 0.)
        equal(norm(fv-same), 1/np.sqrt(2))
    return np.sqrt(squares), fv, gv, fw, gw


def check_blocks(words):
    n = len(words[0])
    gap = 3 - np.sqrt(9 - 8/n)
    for x, y, z in product(words, repeat=3):
        u = (x + y + z) / np.sqrt(n)
        h = 3*np.eye(n+1)
        h[0, 1:] = -u
        h[1:, 0] = -u
        # Independent design matrix for the sum of the three word costs.
        design = np.vstack([np.column_stack((-a/np.sqrt(n), np.eye(n)))
                            for a in (x, y, z)])
        equal(h, design.T @ design)
        vals = eigvalsh(h)
        equal(vals[[0, -1]], [3-norm(u), 3+norm(u)])
        bad = np.eye(n+1)
        if np.array_equal(x, y) and np.array_equal(y, z):
            bad -= np.outer(psi(x), psi(x))
            equal(h @ psi(x), 0.)
        else:
            le(norm(u)**2, 9-8/n)
        le(0., eigvalsh(h - gap*bad)[0])


def verify(v, w, q, e, loss, tau, kind, chosen):
    n = len(w)
    if chosen:
        order = np.argsort(np.sum(e**2, axis=0), kind="stable")
        w, q, e = w[order], q[:, order], e[:, order]
    state = np.vstack((v, w/np.sqrt(n))).reshape(n+1, 8, 8, 8, 2)
    words = np.array(list(product(SIGNS, repeat=n)))
    check_blocks(words)
    size = len(words)
    full = [sequence(ops) for ops in q]
    out = np.einsum("aij,bkl,cmq,rjlqt->rabcikmt", *full, state,
                    optimize=True).reshape(n+1, size, size, size, -1)
    equal(norm(out), 1.)
    prefix, delta = np.zeros((2, 3, n))
    variance = np.zeros(n)
    for i in range(n):
        rows = np.array([step(q[j, i], j, v) for j in range(3)])
        variance[i] = norm(rows - np.roll(rows, -1, axis=0))**2
        equal(variance[i], 3*norm(rows - rows.mean(axis=0))**2)
        le(variance[i], 3*norm(e[:, i])**2)
    for j in range(3):
        k, m = (j+1) % 3, (j+2) % 3
        by_word = np.moveaxis(out, 1+j, 1).reshape(n+1, size, -1)
        for i in range(n):
            reverse_test = kind == "Bell" and j == 0 and i == 2 and not chosen
            lim, fv, gv, fw, gw = check_prefix(q, j, k, i, v, w[i], reverse_test)
            prefix[j, i] = lim
            le(norm(fw-gw), lim + 2*e[m, i])
            equal(norm(gw - step(q[j, i], j, gv)), e[j, i])
            before_tail = norm(fw - step(q[j, i], j, fv))
            le(before_tail, norm(fw-gw) + norm(fv-gv) + e[j, i])
            actual = norm(np.sqrt(n)*by_word[i+1] - words[:, i, None]*by_word[0])
            equal(actual, before_tail)
            le(actual, 2*lim + 2*e[m, i] + e[j, i])
            delta[j, i] = actual
    weights = np.arange(n-1, -1, -1)
    equal(norm(prefix)**2, weights @ variance)
    cost = weights @ np.sum(e**2, axis=0)
    le(norm(prefix)**2, 3*cost)
    le(cost, (n-1)*norm(e)**2 / (2 if chosen else 1))
    coeff = np.sqrt((6 if chosen else 12)*(n-1)) + 3
    le(norm(delta), 2*norm(prefix) + 3*norm(e))
    le(norm(delta), coeff*norm(e))
    indices = np.arange(size)
    diag = out[:, indices, indices, indices, :]
    targets = np.array([psi(x) for x in words])
    kept = np.einsum("xi,ixs->xs", targets, diag)
    out[:, indices, indices, indices, :] -= targets.T[:, :, None] * kept
    fail = norm(out)**2
    equal(fail, 1-norm(kept)**2)
    b = (3 + np.sqrt(9 - 8/n))/8
    le(fail, b*norm(delta)**2)
    bound = min(1., b*coeff**2 * 6*n*loss/(tau*(1-tau)))
    le(fail, bound)
    if kind == "exact":
        equal(loss, 0.)
        equal(fail, 0.)
    if kind == "near" and not (0 < fail < bound < 1):
        raise AssertionError("Near-perfect case must be nontrivial")
    return fail, bound


if __name__ == "__main__":
    for kind, n, tau in (("exact", 1, .35), ("exact", 3, .5), ("near", 3, .35),
                         ("Bell", 3, .5), ("unsharp", 2, .7)):
        data = prepare(kind, n, tau)
        fixed = verify(*data, tau, kind, False)
        sorted_case = verify(*data, tau, kind, True)
        if kind == "exact":
            print(f"exact n={n} both orders zero loss and failure within tolerance")
        else:
            print(f"{kind} n={n} loss={data[-1]:.6g} "
                  f"fixed failure/bound={fixed[0]:.6g}/{fixed[1]:.6g} "
                  f"chosen failure/bound={sorted_case[0]:.6g}/{sorted_case[1]:.6g}")
    print("All finite checks passed, including the reversed-prefix comparison.")

