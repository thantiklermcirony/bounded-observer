"""Deterministic finite checks of Triangle.md. Python 3.11 and NumPy only.

The checker is explicitly represented in an orthogonal outcome basis. Each
row carries the unnormalized reader vector at that outcome. Any such array
is a legitimate joint pure state with a projective checker measurement.
"""

from itertools import combinations, product

import numpy as np
from numpy.linalg import eigvalsh, norm


rng = np.random.default_rng(532)
I = np.eye(2, dtype=complex)
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1., -1.])
E = np.vstack((I, np.zeros_like(I)))
ID = np.eye(64)
PAIRS = tuple(combinations(range(3), 2))


def same(a, b):
    np.testing.assert_allclose(a, b, atol=2e-11, rtol=2e-11)


def le(a, b):
    if not a <= b + 2e-11*max(1, abs(a), abs(b)):
        raise AssertionError(f"{a} > {b}")


def tensor(a, b, c):
    return np.kron(np.kron(a, b), c)


def at(op, j):
    return tensor(*(op if j == k else np.eye(4) for k in range(3)))


def apply(op, vectors):
    return vectors @ op.T


def random_complex(shape):
    return rng.normal(size=shape) + 1j*rng.normal(size=shape)


def dilate(a):
    val, u = np.linalg.eigh(a)
    defect = 1-val**2
    le(0, min(defect))
    defect[abs(defect) < 1e-13] = 0
    d = (u*np.sqrt(defect)) @ u.conj().T
    ans = np.block([[a, d], [d, -a]])
    same(ans @ ans, np.eye(4))
    same(E.conj().T @ ans @ E, a)
    return ans


def rounded(r):
    val, u = np.linalg.eigh((r+r.conj().T)/2)
    # Snap eigenvalues at the declared tie convention to machine precision.
    signs = np.where(val < -1e-13, -1., 1.)
    b = (u*signs) @ u.conj().T
    same(b @ b, np.eye(4))
    return b


def sequence(b, words, reverse=False):
    blocks = []
    for word in words:
        block = np.eye(4)
        order = range(len(word))
        for i in reversed(order) if reverse else order:
            block = (np.eye(4)+word[i]*b[i]) @ block / 2
        blocks.append(block)
    tall = np.vstack(blocks)
    same(tall.conj().T @ tall, np.eye(4))
    return np.array(blocks)


def loss_bound(e):
    return 4*e/(1+e)**2 if e <= 1 else 1.


def fixture(name, n, fresh):
    """Each input has two-dimensional original readers and an arbitrary checker."""
    a = np.empty((3, n+1, 2, 2), complex)
    outcomes = list(product(range(3), range(n), (-1, 1)))
    raw = np.zeros((len(outcomes), 8), complex)
    if name in ("exact", "near"):
        # Opposite word sectors, a nonuniform checker and an omitted index.
        a[:, 0] = [I, Z, Z]
        signs = np.array([1 if i % 2 == 0 else -1 for i in range(n)])
        for j, i in product(range(3), range(n)):
            a[j, i+1] = signs[i]*Z @ a[j, 0]
        for row, (j, i, y) in enumerate(outcomes):
            if i+1 < n:
                raw[row, 0 if y == signs[i] else 7] = (
                    (i+1)*(1 if fresh else j+1)*(1 if y == 1 else 1.2j))
        raw /= norm(raw)
        if name == "near":
            # Misalign one setting and make another slightly unsharp.
            rot = np.cos(.002)*I + 1j*np.sin(.002)*X
            a[0, 1] = rot @ a[0, 1] @ rot.conj().T
            a[2, 2] *= 1-2e-6
            noise = random_complex(raw.shape)
            if fresh:
                noise.reshape(3, -1)[:] = noise.reshape(3, -1)[0].copy()
            raw += .001*noise/norm(noise)
    elif name == "phase":
        # Pair products perfect, negative anchor, imaginary ratios.
        a[:, 0] = X
        a[:, 1:] = Y
        raw[0, [0, 7]] = (1, -1)
    elif name == "sharp":
        # A disagreement sector attaining the constant 2-sqrt(2).
        a[:, 0] = X
        a[:, 1] = [-X, -X, Y]
        h = tensor(X, X, X)
        for j, k in PAIRS:
            h += tensor(*(a[s, 1 if s in (j, k) else 0] for s in range(3)))
        raw[0] = np.linalg.eigh(h)[1][:, -1]
    elif name == "Pauli":
        a[:, 0] = I
        a[:, 1:] = [X, Y, Z]
        raw = random_complex(raw.shape)
    elif name == "unsharp":
        for j, i in product(range(3), range(n+1)):
            u = np.linalg.qr(random_complex((2, 2)))[0]
            a[j, i] = (u*np.array([.91, -.76])) @ u.conj().T
        raw = random_complex(raw.shape)
    else:
        raise ValueError(name)
    raw /= norm(raw)
    if fresh:
        for block in raw.reshape(3, -1):
            same(block, raw.reshape(3, -1)[0])
    return a, raw, outcomes


def projection_test(v, projections, budget, mismatch):
    """Check all steps of the telescoping and overlap estimates."""
    u = v.copy()
    first = second = overlap = 0.
    for p in reversed(projections):
        same(p, p.conj().T)
        same(p @ p, p)
        dv = v - apply(p, v)
        du = u - apply(p, u)
        first += norm(dv)**2
        second += norm(du)**2
        overlap += np.vdot(dv, du).real
        u -= du
    t = 1-np.vdot(v, u).real
    same(t, overlap)
    same(second, 1-norm(u)**2)
    le(first, budget)
    le(t*t, first*second)
    le(second, 2*t-t*t)
    le(t, 2*budget/(1+budget))
    le(mismatch, 1-abs(np.vdot(v, u))**2)
    le(mismatch, loss_bound(budget))


def certify(name, n, fresh=False):
    small, raw, outcomes = fixture(name, n, fresh)
    v = apply(tensor(E, E, E), raw)
    a = np.array([[dilate(op) for op in row] for row in small])
    r = a[:, 1:] @ a[:, :1]
    b = np.array([[rounded(op) for op in row] for row in r])
    bb = np.array([[at(op, j) for op in row] for j, row in enumerate(b)])
    words = np.array(list(product((-1, 1), repeat=n)))
    count = len(words)
    full = [sequence(bj, words) for bj in b]
    back = [sequence(bj, words, True) for bj in b]
    for j in range(3):
        same(b[j] @ a[j, 0], a[j, 0] @ b[j])

    def comparison(ports):
        op = tensor(*a[range(3), ports])
        same(op @ op, ID)
        same(apply(op, v) @ tensor(E, E, E).conj(),
             apply(tensor(*small[range(3), ports]), raw))
        return op

    s = comparison([0, 0, 0])
    p = norm(apply(ID-s, v))**2/4
    m = np.array([[comparison([i+1 if k == j else 0 for k in range(3)])
                   for i in range(n)] for j in range(3)])
    pair = {}
    q = {}
    local_losses, errors, unanimity = [], [], []
    for i in range(n):
        h = s.copy()
        d = ID.copy()
        total = p
        for j, k in PAIRS:
            op = comparison([i+1 if u in (j, k) else 0 for u in range(3)])
            pair[j, k, i] = pair[k, j, i] = op
            val = norm(apply(ID-op, v))**2/4
            q[j, k, i] = q[k, j, i] = val
            h += op
            total += val
            d = d @ ((ID + bb[j, i] @ bb[k, i])/2)
            same(op @ m[j, i], at(r[k, i], k))
        same(total, 2 - np.vdot(v, apply(h, v)).real/2)
        # Direct operator inequality including sectors outside the input.
        le(0., eigvalsh(2*ID - h/2 - (2-np.sqrt(2))*(ID-d))[0])
        err = norm(apply(ID-d, v))**2
        le(err, total/(2-np.sqrt(2)))
        for j in range(3):
            diff = at(r[j, i] - b[j, i], j)
            le(0., eigvalsh(8*ID-2*h-diff.conj().T @ diff)[0])
            le(norm(apply(diff, v))**2, 4*total)
        local_losses.append(total)
        errors.append(err)
        unanimity.append(d)
    qsum = sum(q.values())/2
    budget = (n*p+qsum)/(2-np.sqrt(2))
    actual_budget = sum(errors)
    le(actual_budget, budget)
    d = loss_bound(budget)
    d_actual = loss_bound(actual_budget)

    # Global word distribution, computed without a compatibility assumption.
    extracted = np.einsum("aij,bkl,cmq,rjlq->rabcikm", *full,
                          v.reshape(-1, 4, 4, 4), optimize=True)
    probs = np.sum(abs(extracted)**2, axis=(-1, -2, -3))
    same(probs.sum(), 1.)
    idx = np.arange(count)
    agreement = probs[:, idx, idx, idx]
    any_bad = 1-agreement.sum()
    le(any_bad, 1.5*d_actual)
    if name == "Pauli":
        le(1., norm(b[0, 0] @ b[0, 1] - b[0, 1] @ b[0, 0]))

    # Compare the two interleaved words with a doubled reversed remote word.
    for j, k in PAIRS:
        other = 3-j-k
        cross = np.zeros_like(ID, dtype=complex)
        for u in range(count):
            factors = [None]*3
            factors[j] = full[j][u].conj().T
            factors[k] = full[k][u].conj().T
            factors[other] = back[other][u]
            cross += tensor(*factors)
        expected = ID
        for proj in unanimity:
            expected = expected @ proj
        same(cross, expected)
        pair_probs = probs.sum(axis=(0, 1+other))
        mismatch = 1-np.trace(pair_probs)
        projection_test(v, unanimity, actual_budget, mismatch)

    # Single-sign transfer and state-dependent comparison of original ports.
    single = {}
    for j, k, i in product(range(3), range(3), range(n)):
        if j == k:
            continue
        other = 3-j-k
        cross = np.zeros_like(ID, dtype=complex)
        mismatch = np.zeros(len(v))
        intertwine = anchor_error = 0.
        orig = E @ small[j, i+1] @ E.conj().T
        for u, x in enumerate(words):
            remote_good = (np.eye(4) + x[i]*b[k, i])/2
            factors = [None]*3
            factors[j] = full[j][u].conj().T
            factors[k] = remote_good
            factors[other] = back[other][u]
            cross += tensor(*factors)
            factors[j] = full[j][u]
            factors[k] = np.eye(4)-remote_good
            factors[other] = np.eye(4)
            mismatch += np.sum(abs(apply(tensor(*factors), v))**2, axis=1)
            w = full[j][u]
            diff = w @ orig - x[i]*a[j, 0] @ w
            intertwine += norm(apply(at(diff, j), v))**2
            diff0 = w @ E @ small[j, 0] @ E.conj().T - a[j, 0] @ w
            anchor_error += norm(apply(at(diff0, j), v))**2
        single[j, k, i] = mismatch
        projs = [(ID + bb[j, t] @ bb[other, t])/2 if t != i else unanimity[t]
                 for t in range(n)]
        expected = ID
        for proj in projs:
            expected = expected @ proj
        same(cross, expected)
        projection_test(v, projs, actual_budget, mismatch.sum())
        le(np.sqrt(intertwine), 2*(np.sqrt(q[j, k, i])+np.sqrt(local_losses[i])
                                  +np.sqrt(errors[i])+np.sqrt(d_actual)))
        le(np.sqrt(anchor_error), 2*np.sqrt(p))

    # The checked sign, reader role and index can all be jointly correlated.
    active = gamma = wrong = disagrees = selected = success = 0.
    for row, (j, i, y) in enumerate(outcomes):
        eta = v[row]
        active += norm((m[j, i]-y*ID) @ eta)**2/4
        success += agreement[row, words[:, i] == y].sum()
        for k in range(3):
            if k == j:
                continue
            other = 3-j-k
            gamma += norm((pair[j, k, i]-ID) @ eta)**2/8
            wrong += norm((bb[k, i]-y*ID) @ eta)**2/8
            disagrees += single[other, k, i][row]/2
            marginal = probs[row].sum(axis=tuple(t for t in range(3) if t != other))
            selected += marginal[words[:, i] != y].sum()/2
    divisor = 3 if fresh else 2
    le(gamma, qsum/divisor)
    le(wrong, 2*(np.sqrt(active)+np.sqrt(gamma))**2)
    le(disagrees, d_actual)
    le(selected, wrong+disagrees)
    le(1-success, any_bad+selected)
    le(np.sqrt(p), 2*np.sqrt(active) + np.sqrt(3*qsum))
    bound = min(1., 2.5*d + 2*(np.sqrt(active)+np.sqrt(qsum/divisor))**2)
    le(1-success, bound)
    if name == "exact":
        same(success, 1.)
        same(p+active+qsum, 0.)
    if name == "near" and not (0 < 1-success < bound < 1):
        raise AssertionError("Near-perfect case must give a nontrivial guarantee")
    if name == "sharp":
        same(actual_budget, 1.)
        same(local_losses[0], 2-np.sqrt(2))
    if name == "phase":
        same(p, 1.)
        same(qsum, 0.)
    print(f"{name:7} n={n} fresh_role={fresh} failure={max(0.,1-success):.6g} "
          f"bound={bound:.6g}")


def star(name, n=3, tau=.5):
    """Check the separate R531 star consequence on projective qubit inputs."""
    word = np.array([1, -1, 1])
    a = np.empty((3, n+1, 2, 2), complex)
    a[:, 0] = [I, Z, Z]
    for j, i in product(range(3), range(n)):
        a[j, i+1] = word[i]*Z @ a[j, 0]
    raw = np.zeros((n+1, 8), complex)
    raw[:, 0] = np.r_[1, word/np.sqrt(n)]/2
    raw[:, -1] = 1j*np.r_[1, -word/np.sqrt(n)]/2
    if name == "near":
        rot = np.cos(.002)*I + 1j*np.sin(.002)*X
        a[0, 1] = rot @ a[0, 1] @ rot.conj().T
        noise = random_complex(raw.shape)
        raw += .001*noise/norm(noise)
    if name == "generic":
        raw = random_complex(raw.shape)
        for j, i in product(range(3), range(n+1)):
            u = np.linalg.qr(random_complex((2, 2)))[0]
            a[j, i] = u @ Z @ u.conj().T
    raw /= norm(raw)
    p = norm((raw-apply(tensor(*a[:, 0]), raw))/2)**2
    active = 0.
    r = a[:, 1:] @ a[:, :1]
    b = np.zeros((3, n, 4, 4), complex)
    b[:, :, :2, 2:] = r
    b[:, :, 2:, :2] = r.conj().swapaxes(-1, -2)
    plus = np.vstack((I, I))/np.sqrt(2)
    state = apply(tensor(plus, plus, plus), raw)
    v, w = state[0], np.sqrt(n)*state[1:]
    errors = np.zeros((3, n))
    bb = np.array([[at(op, j) for op in row] for j, row in enumerate(b)])
    rsum = 0.
    for j, i in product(range(3), range(n)):
        m = tensor(*(a[k, i+1 if k == j else 0] for k in range(3)))
        for y in (-1, 1):
            eta = raw[0]/np.sqrt(2*n) + y*raw[i+1]/np.sqrt(2)
            active += norm((eta - y*m @ eta)/2)**2/3
        rsum += norm(m @ raw[0] - np.sqrt(n)*raw[i+1])**2
        errors[j, i] = norm(bb[j, i] @ v - w[i])
        single = tensor(*(r[k, i] if k == j else I for k in range(3)))
        d = norm(single @ raw[0]-np.sqrt(n)*raw[i+1])
        dp = norm(np.sqrt(n)*single @ raw[i+1]-raw[0])
        same(errors[j, i]**2, (d*d + dp*dp)/2)
    same(rsum, 6*n*active)
    total = tau*p + (1-tau)*active
    energy = norm(errors)**2
    le(energy, 6*n*(np.sqrt(active)+np.sqrt(p))**2)
    le(energy, 6*n*total/(tau*(1-tau)))
    budget = sum(norm((bb[j, i]-bb[k, i]) @ v)**2
                 for i in range(n) for j, k in PAIRS)/8
    le(budget, 3*energy/8)

    words = np.array(list(product((-1, 1), repeat=n)))
    size = len(words)
    idx = np.arange(size)
    full = [sequence(row, words) for row in b]
    out = np.einsum("aij,bkl,cmq,rjlq->rabcikm", *full,
                    state.reshape(n+1, 4, 4, 4), optimize=True)
    out = out.reshape(n+1, size, size, size, 64)
    same(norm(out), 1.)
    diag = out[:, idx, idx, idx, :]
    off = out.copy()
    off[:, idx, idx, idx, :] = 0
    le(norm(off[0])**2, 6*budget)
    le(norm(off[1:]), np.sqrt(6*budget)+np.sqrt(energy/(2*n)))
    for j, k in PAIRS:
        other = 3-j-k
        vals = np.sum(abs(out)**2, axis=(1+other, 4))
        vals[:, idx, idx] = 0
        le(vals[0].sum(), 4*budget)
        for i in range(n):
            le(np.sqrt(n*vals[i+1].sum()), 2*np.sqrt(budget)+errors[other, i])
    k = np.argmin(norm(errors, axis=1))
    j = (k+1) % 3
    block = np.moveaxis(out, 1+j, 1).reshape(n+1, size, -1)
    for i in range(n):
        actual = norm(np.sqrt(n)*block[i+1] - words[:, i, None]*block[0])
        le(actual, errors[k, i]+4*np.sqrt(budget))
    targets = np.column_stack([np.ones(size), words/np.sqrt(n)])/np.sqrt(2)
    witness = np.sqrt(2)*targets.T[:, :, None]*diag[0]
    distance = norm(off)**2 + norm(diag-witness)**2
    retained = np.einsum("xi,ixs->xs", targets, diag)
    fail = norm(off)**2 + norm(diag - targets.T[:, :, None]*retained)**2
    same(fail, 1-norm(retained)**2)
    le(fail, distance)
    le(distance, 6*budget + (np.sqrt(6*budget)+np.sqrt(energy/(2*n)))**2
       + (4*np.sqrt(budget)+np.sqrt(energy/(3*n)))**2)
    c = 9/4+(1.5+1/np.sqrt(2*n))**2+(np.sqrt(6)+1/np.sqrt(3*n))**2
    le(distance, c*energy)
    bound = min(1., c*6*n*total/(tau*(1-tau)))
    le(fail, bound)
    if name == "near" and not (0 < fail < bound < 1):
        raise AssertionError("Near-perfect star case must be nontrivial")
    if name == "exact":
        same(fail, 0.)
        print("star exact failure zero within tolerance")
    else:
        print(f"star {name} failure={fail:.6g} bound={bound:.6g}")


def classical(n):
    """Enumerate the hidden-coordinate source. Optimize the n=2 local maps."""
    count = 2**n
    rows = []
    frequencies = np.zeros((3, n))
    for word, bad, index, reader in product(range(count), range(n), range(n), range(3)):
        if index == bad:
            continue
        local = [word]*3
        local[reader] ^= 1 << bad
        for t, (j, k) in enumerate(PAIRS):
            frequencies[t, bad] += local[j] != local[k]
        bit = (word >> index) & 1
        for u in local:
            same((u >> index) & 1, bit)
        rows.append((*local, index, bit))
    same(frequencies / len(rows), 2/(3*n))
    if n == 2:
        # Enumerate all A,B maps. Given those, the best C output is chosen
        # independently at each C input by maximizing the number of successes.
        maps = np.array(list(product(range(count), repeat=count)))
        score = np.zeros((len(maps), len(maps)), int)
        for c in range(count):
            best = np.zeros_like(score)
            for z in range(count):
                good = np.zeros_like(score)
                for a, b, u, i, bit in rows:
                    if u == c and (z >> i) & 1 == bit:
                        good += np.outer(maps[:, a] == z, maps[:, b] == z)
                best = np.maximum(best, good)
            score += best
        opt = 1-score.max()/len(rows)
        le(1/3, opt)
        print(f"classical n=2 optimal deterministic failure={opt:.6g}")
    else:
        print(f"classical n={n} every pair loss={2/(3*n):.6g} active loss=0")


if __name__ == "__main__":
    certify("exact", 3, True)
    certify("near", 3, True)
    certify("near", 3)
    certify("Pauli", 3)
    certify("unsharp", 3)
    certify("sharp", 1)
    certify("phase", 1)
    classical(2)
    classical(4)
    star("exact")
    star("near")
    star("generic")
    print("All finite checks passed.")

