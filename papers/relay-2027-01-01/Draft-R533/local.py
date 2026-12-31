"""Finite positive-history examples for Local.md. NumPy only, no file access.

All four families act on ONE common space. Registers used to implement
projective decoders are private scratch paths. Branch weights are norms.
"""

from itertools import combinations, permutations, product
import numpy as np


N = 4
D = 4*N
eye = np.eye(D, dtype=complex)
masks = np.arange(N)
prior = np.array([.13, .32, .29, .26])
pi = np.array([.22, .35, .28, .15])
chi = np.array([[(-1)**((x & s).bit_count()) for s in range(N)] for x in range(N)])
lam = chi @ pi
delta = (1-max(abs(lam[1:])))/2
rng = np.random.default_rng(533)


def adj(a):
    return a.conj().swapaxes(-1, -2)


def sq(v):
    return np.vdot(v, v).real


def same(a, b):
    np.testing.assert_allclose(a, b, atol=1e-10, rtol=1e-10)


def le(a, b):
    if not a <= b + 1e-10*max(1, abs(a), abs(b)):
        raise AssertionError(f"{a} > {b}")


def unitary(d, angle):
    m = rng.normal(size=(d, d)) + 1j*rng.normal(size=(d, d))
    q = np.linalg.qr(m)[0]
    return (q*np.exp(1j*angle*rng.uniform(-1, 1, d))) @ adj(q)


def examples(name):
    # Each source block has four positions 0,b,c,g. These are not reader sites.
    h = eye[:, ::4]
    ops = np.zeros((4, N, D, D), complex)
    for u, s, pos in product(range(N), range(N), range(4)):
        a_word = u if pos in (0, 3) else u ^ 1
        col = 4*u + pos
        ops[0, s, col ^ 3, col] = chi[a_word, s]
        ops[1, s, col ^ 1, col] = chi[u, s]
        ops[2, s, col ^ 2, col] = chi[u, s]
        ops[3, s, col, col] = chi[u, s]
    if name != "switch":
        angle = np.pi if name == "generic" else .004
        h = unitary(D, angle) @ h
        for site, s in product(range(4), range(N)):
            # The small multiplicity in the verifier family tests the
            # projection onto a proper subalgebra of all carrier matrices.
            u = (unitary(D, angle) if site != 3 else
                 np.kron(unitary(N, 4*angle), np.eye(4)))
            if name == "sharp":
                ops[site, s] = u @ ops[site, s] @ adj(u)
            else:
                ops[site, s] = u @ ops[site, s]
    for op in ops.reshape(-1, D, D):
        same(adj(op) @ op, eye)
    same(adj(h) @ h, np.eye(N))
    return h, ops


def branch(op, sign):
    return (eye + sign*op)/2


def ordered(a, b, c, h):
    return np.real([np.vdot(h, c @ b @ a @ h),
                    np.vdot(a @ h, c @ b @ h),
                    np.vdot(b @ h, c @ a @ h),
                    np.vdot(c @ h, b @ a @ h)])


def scores(h, ops):
    a, b, c, z = ops
    errors = np.empty((N, N))
    q0 = np.zeros(N)
    loss = np.zeros(N)
    terms = np.zeros((N, 4))
    for u, j in product(range(N), range(N)):
        g = h[:, u]
        sign = chi[u, j]
        good_v = branch(z[j], sign) @ g
        bad_v = branch(z[j], -sign) @ g
        errors[u, j] = sq(bad_v)
        same(sq(good_v) + sq(bad_v), 1.)
        loss[u] += pi[j]*sq(bad_v)
        for s, t in product(range(N), repeat=2):
            abc = a[s], b[t], c[s ^ t ^ j]
            means = ordered(*abc, g)
            weight = pi[j]/N**2
            terms[u] += weight*sign*means
            prob = correct = wrong = 0.
            for x, y, w in product((-1, 1), repeat=3):
                path = branch(abc[2], w) @ branch(abc[1], y) @ branch(abc[0], x)
                prob += sq(path @ g)
                if x*y*w == sign:
                    correct += sq(path @ g)
                else:
                    wrong += sq(path @ g)
                    q0[u] += weight*sq(path @ g)
                    loss[u] += weight*sq(path @ good_v)
            le(abs(prob-1.), 1e-12)
            le(abs((2*correct-1)-sign*means.mean()), 1e-12)
            # Move the verifier to each other position, preserving the
            # relative order of the three readers.
            for k in range(1, 4):
                late_e = late_p = 0.
                for x, y, w in product((-1, 1), repeat=3):
                    left = g
                    controls = [branch(op, val) for op, val in zip(abc, (x, y, w))]
                    for p0 in controls[:k]:
                        left = p0 @ left
                    good = branch(z[j], sign) @ left
                    bad = branch(z[j], -sign) @ left
                    for p0 in controls[k:]:
                        good = p0 @ good
                        bad = p0 @ bad
                    late_e += sq(bad)
                    late_p += sq(bad) + (x*y*w != sign)*sq(good)
                le(errors[u, j], 2**k*late_e)
                le(np.sqrt(wrong),
                   np.sqrt(max(0., late_p-late_e))+np.sqrt(late_e))
    e = errors @ pi
    same(terms.mean(axis=1), 1-2*q0)
    for j in range(N):
        le(e[j], loss[j])
        le(np.sqrt(q0[j]), np.sqrt(max(0., loss[j]-e[j]))+np.sqrt(e[j]))
    return errors, q0, loss, terms


def fourier_checks(h, ops, terms, q0):
    coeff = np.einsum("xs,rsab->rxab", chi/N, ops[:3])
    a, b, c = coeff
    for row in coeff:
        same(np.sum(adj(row) @ row, axis=0), eye)
        same(np.sum(row @ adj(row), axis=0), eye)
    misses = np.empty((N, 3))
    for u in range(N):
        g = h[:, u]
        t = np.array([ordered(a[x], b[x], c[x], g) for x in range(N)])
        # Check the stronger absolute-value estimate before taking real parts.
        amplitudes = [[], [], [], []]
        for x in range(N):
            aa, bb, cc = a[x], b[x], c[x]
            for k, amp in enumerate((np.vdot(g, cc @ bb @ aa @ g),
                                     np.vdot(aa @ g, cc @ bb @ g),
                                     np.vdot(bb @ g, cc @ aa @ g),
                                     np.vdot(cc @ g, bb @ aa @ g))):
                amplitudes[k].append(amp)
        le(max(np.sum(abs(np.array(amplitudes)), axis=1)), 1.)
        same(lam[np.arange(N) ^ u] @ t, terms[u])
        eps = (1-terms[u])/2
        same(eps.sum(), 4*q0[u])
        le(max(1-t[u]-eps/delta), 0.)
        misses[u] = [1-sq(row[u] @ g) for row in coeff]
        le(misses[u].sum(), 8*q0[u]/delta)
    return coeff, misses


def load_paths(coeff, target):
    """Project onto a coherent answer and undo the entire transform.

    Return its column of path blocks on the blank register. The underlying
    unitary has blocks coeff[i xor j] by Fourier orthogonality.
    """
    blocks = adj(coeff[np.arange(len(coeff)) ^ target]) @ coeff[target]
    same(np.sum(adj(blocks) @ blocks, axis=0), adj(coeff[target]) @ coeff[target])
    same(blocks[0], adj(coeff[target]) @ coeff[target])
    return blocks


def decoder(h, z, e):
    # A basis of the verifier algebra, found by closing the span under
    # multiplication by generators and their adjoints.
    gen = np.concatenate((z, adj(z)))
    basis = [eye/np.sqrt(D)]
    for a in basis:
        for op in gen:
            m = op @ a
            for _ in range(2):
                for b in basis:
                    m -= np.vdot(b, m)*b
            if sq(m) > 1e-17:
                basis.append(m/np.sqrt(sq(m)))
        le(len(basis), D**2)
    basis = np.array(basis)
    same(basis.reshape(len(basis), -1) @ adj(basis.reshape(len(basis), -1)),
         np.eye(len(basis)))

    def project(m):
        return np.einsum("kab,k->ab", basis, np.einsum("kab,ab->k", basis.conj(), m))

    rho = np.array([prior[u]*np.outer(h[:, u], h[:, u].conj()) for u in range(N)])
    sigma = np.array([project(r) for r in rho])
    same(sigma, adj(sigma))
    le(0., np.linalg.eigvalsh(sigma).min())
    same(np.trace(sigma, axis1=1, axis2=2), prior)
    for op in gen:
        same(np.trace((rho-sigma) @ op, axis1=1, axis2=2), 0.)
    vals, unit = np.linalg.eigh(sigma.sum(axis=0))
    pos = vals > 1e-11
    inv = (unit[:, pos]/np.sqrt(vals[pos])) @ adj(unit[:, pos])
    effects = inv @ sigma @ inv
    effects[0] += eye - unit[:, pos] @ adj(unit[:, pos])
    same(effects.sum(axis=0), eye)
    for op in effects:
        same(project(op), op)
        le(0., np.linalg.eigvalsh(op)[0])
    corr = np.einsum("uab,xba->ux", sigma, effects).real
    same(corr, np.einsum("uab,xba->ux", rho, effects))
    failure = 1-np.trace(corr)
    for j in masks:
        h_j = np.einsum("u,uab->ab", chi[:, j], sigma)
        bias = np.trace((z[j]+adj(z[j])) @ h_j/2).real
        prod = chi[:, j] @ corr @ chi[:, j]
        same(prod, np.trace(h_j @ inv @ h_j @ inv))
        le(bias**2, prod)
    le(2*delta*failure, 1-(1-2*e)**2)
    # Use an explicit block swap of the blank and the decoding isometry.
    root = []
    for p in effects:
        vals, u = np.linalg.eigh(p)
        root.append((u*np.sqrt(np.maximum(vals, 0.))) @ adj(u))
    v = np.vstack([eye, np.zeros((N*D, D))])
    w = np.vstack([np.zeros_like(eye), *root])
    swap = np.eye(len(v)) - v @ adj(v) - w @ adj(w) + v @ adj(w) + w @ adj(v)
    same(swap @ swap, np.eye(len(v)))
    blocks = []
    for x in range(N):
        keep = np.zeros_like(v)
        keep[(x+1)*D:(x+2)*D] = root[x]
        p = (swap @ keep).reshape(N+1, D, D)
        same(np.sum(adj(p) @ p, axis=0), effects[x])
        blocks.append(p)
    return effects, blocks, failure, len(basis)


def verify(name):
    h, ops = examples(name)
    errors, q0, loss, terms = scores(h, ops)
    coeff, misses = fourier_checks(h, ops, terms, q0)
    p, e, q = prior @ loss, prior @ errors @ pi, prior @ q0
    effects, vblocks, fail, dim = decoder(h, ops[3], e)
    # There are two source bits. Sampling outside a proper span means
    # first rejecting zero, then rejecting zero and the first chosen mask.
    e_by_mask = prior @ errors
    cost = 0.
    for j, k in permutations(range(1, N), 2):
        weight = pi[j]/(1-pi[0])*pi[k]/(1-pi[0]-pi[j])
        cost += weight*(e_by_mask[j]+e_by_mask[k])
    le(cost, 2*e/delta)
    # Test all orders on every basis. Unused private paths may be traced
    # out after their one operation, since no later step touches them.
    all_orders = list(permutations(range(5)))
    local_orders = list(permutations(range(4)))
    per_basis = np.zeros((3, len(all_orders)))
    algebra = np.zeros(len(local_orders))
    ordered_fail = np.zeros(2)
    for u in range(N):
        g = h[:, u]
        start = np.outer(g, g.conj())
        if name in ("switch", "sharp"):
            for reader in range(3):
                port = ops[reader]
                two = np.zeros(2)
                full = 0.
                for s in masks:
                    for i, bit in enumerate((1, 2)):
                        t = s ^ bit
                        wanted = chi[u, bit]
                        error = sum(sq(branch(port[t], -x*wanted)
                                       @ branch(port[s], x) @ g) for x in (-1, 1))
                        same(error, sq((port[t]-wanted*port[s]) @ g)/4)
                        two[i] += error/N
                    for x in (-1, 1):
                        v = branch(port[s], x) @ g
                        success = v.copy()
                        for bit in (1, 2):
                            success = branch(port[s ^ bit], x*chi[u, bit]) @ success
                        full += (sq(v)-sq(success))/N
                le(two.max(), misses[u, reader])
                le(full, 4*two.sum())
        branches = [load_paths(row, u) for row in coeff]
        for j in masks:
            vcoef = np.array([branch(ops[3, j], sign) for sign in (1, -1)])
            branches.append(load_paths(vcoef, int(chi[u, j] == -1)))
        branches.append(vblocks[u])

        def serial(order):
            state = start
            for j in order:
                m = branches[j]
                state = np.sum(m @ state @ adj(m), axis=0)
            return 1-np.trace(state).real

        for b, (j, k) in enumerate(combinations(range(1, N), 2)):
            ids = [0, 1, 2, j+3, k+3]
            for o, order in enumerate(all_orders):
                bad = serial([ids[i] for i in order])
                le(bad, 4*(misses[u].sum()+errors[u, j]+errors[u, k]))
                per_basis[b, o] += prior[u]*bad
        for o, order in enumerate(local_orders):
            bad = serial([[0, 1, 2, 7][i] for i in order])
            le(bad, 4*(misses[u].sum()+1-np.vdot(g, effects[u] @ g).real))
            algebra[o] += prior[u]*bad
        a, b, c = coeff[:, u]
        for o, z in enumerate((c @ b @ a @ g, b @ c @ a @ g)):
            bad = 1-np.vdot(z, effects[u] @ z).real
            alpha = max(0., 1-np.vdot(g, z).real)
            fu = max(0., 1-np.vdot(g, effects[u] @ g).real)
            le(bad, (np.sqrt(2*alpha)+np.sqrt(fu))**2)
            ordered_fail[o] += prior[u]*bad
        if name == "switch":
            same(sq(c @ b @ a @ g), 1.)
            same(sq(c @ a @ b @ g), 0.)
            same(sq(c @ coeff[0, u ^ 1] @ b @ g), 1.)
            same(sq((ops[0, 1] @ ops[1, 0]-ops[1, 0] @ ops[0, 1]) @ g), 4.)
            for j, k in permutations(range(3), 2):
                for s, t, x, y in product(masks, masks, (-1, 1), (-1, 1)):
                    prob = sq(branch(ops[k, t], y) @ branch(ops[j, s], x) @ g)
                    le(abs(prob-.25), 1e-12)
    best = np.argsort(e_by_mask[1:])[:2] + 1
    ix = list(combinations(range(1, N), 2)).index(tuple(sorted(best)))
    le(per_basis[ix].max(), 4*(8*q+2*e)/delta)
    le(per_basis[ix].max(), 4*(2+16)*p/delta)
    le(algebra.max(), 4*(8*q+2*e)/delta)
    le(algebra.max(), 72*p/delta)
    le(ordered_fail[0], (np.sqrt(8*q)+np.sqrt(2*e))**2/delta)
    le(ordered_fail[0], 26*p/delta)
    if name in ("switch", "sharp"):
        le(ordered_fail.mean(), (np.sqrt(2*q)+np.sqrt(2*e))**2/delta)
        le(ordered_fail.mean(), 10*p/delta)
    if name == "switch":
        same(per_basis, 0.)
        same(p, 0.)
        print("switch  pair frequencies identical, ABC=1 BAC=0, buffered all orders=1")
    else:
        if name != "generic" and not (0 < per_basis[ix].max() < 72*p/delta < 1):
            raise AssertionError("near-perfect examples must be nontrivial")
        print(f"{name:7} p={p:.6g} verifier span={dim} "
              f"worst basis-order failure={per_basis[ix].max():.6g} "
              f"bound={min(1,72*p/delta):.6g}")


if __name__ == "__main__":
    for case in ("switch", "sharp", "unitary", "generic"):
        verify(case)
    print("Every two-bit basis and all 120 orders checked.")

