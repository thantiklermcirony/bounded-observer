"""Energy.md. Synthetic finite-dimensional tests, Python 3.11 with NumPy."""
from math import comb, exp, sqrt

import numpy as np

from recover import C, I, adj, bounds, close, evaluate, flow, iso, kron, norm, polar, psi, r

rng = np.random.default_rng(40607)


def op(A):
    return np.linalg.norm(A, 2)


def block_gate(levels, scale):
    """Unitary with independent blocks on exactly equal energy labels."""
    levels = np.asarray(levels)
    u = np.zeros((len(levels), len(levels)), dtype=complex)
    for k in np.unique(levels):
        ix = np.flatnonzero(levels == k)
        u[np.ix_(ix, ix)] = flow(len(ix), scale)
    close(u @ adj(u), I(len(levels)))
    return u


def sequence(U, x, count):
    """Isometry in output, final memory, input order."""
    d = len(x)
    u = U.reshape(2, d, 2, d)
    v = x.reshape(1, d, 1)
    for _ in range(count):
        v = np.einsum('adbi,pic->padcb', u, v, optimize=True)
        v = v.reshape(2*v.shape[0], d, -1)
    return v


def contraction(U, x, pairs):
    target = psi
    for _ in range(1, pairs):
        target = kron(target, psi)
    Y = sequence(U, x, 2*pairs)
    return np.einsum('o,odi->di', target.conj(), Y)


def thermal():
    count = 0
    gap = 1.
    for levels in ([0], [0, 2, 4], [0, 0, 1], [0, 1, 1, 2],
                   [0, 0, 1, 2, 2, 3], [0, .5, 1, 1.5, 2.5, 4]):
        k = np.array(levels)
        d = len(k)
        en = np.r_[k, k+gap]
        for _ in range(3):
            U = block_gate(en, 1.)
            close(U @ np.diag(en), np.diag(en) @ U)
            # Probability for mixed qubits, each pure basis preparation of memory.
            px = np.array([norm(contraction(U, x, 1))**2/4 for x in I(d)])
            close(px.mean(), .25)
            for beta in (0., .05, .7, 4., 20.):
                weights = np.exp(-beta*k)
                Z = weights.sum()
                q = exp(-beta*gap)
                p = px @ weights / Z
                links = sum(exp(-beta*l)*min(np.sum(k == l), np.sum(k == l+gap))
                            for l in np.unique(k))/Z
                cap = (1-q**(d-1))/(1-q**d) if beta > 0 else (d-1)/d
                assert links <= cap+1e-12
                upper = (1+(1-q)*links)/4
                assert p <= upper+1e-12 and upper <= (2-q)/4+1e-12
                # Independent rank calculation within each conserved shell.
                total = k[None, :]+np.array([0, 1, 1, 2])[:, None]*gap
                initial = np.broadcast_to(weights/(4*Z), total.shape)
                bound = 0.
                for l in np.unique(k):
                    rank = int(np.sum(k == l))
                    bound += np.sort(initial[total == l+gap])[-rank:].sum()
                close(bound, upper)
                # Both incoming qubits have the memory temperature.
                probe = np.array([1., q])/(1+q)
                thermal_state = kron(np.diag(probe), np.diag(weights/Z))
                close(U @ thermal_state @ adj(U), thermal_state)
                prob = sum(weights[j]*np.sum(
                    abs(contraction(U, x, 1))**2*kron(probe, probe))
                    for j, x in enumerate(I(d)))/Z
                close(prob, q/(1+q)**2)
                count += 1
    print(f"{count} Gibbs settings: energy-shell bound, chain refinement and fixed state passed.")


def spectrum(U, K, x, p, gap, pairs):
    """Check the ordered spectrum in an arbitrary memory basis."""
    n = 2*pairs
    d = 2**n
    kappa = np.vdot(x, K @ x).real
    close(K @ x, kappa*x)
    joint = kron(I(2), K)+kron(np.diag([0., gap]), I(d))
    eta = op(U @ joint-joint @ U)
    A = contraction(U, x, pairs)
    W = polar(A)
    predicted = np.array([kappa+(j.bit_count()-pairs)*gap for j in range(d)])
    L = np.diag(predicted)
    assert p > 1-1/d
    low = sqrt(d*p-d+1)
    assert np.linalg.svd(A, compute_uv=False).min()+1e-10 >= low
    assert op(K @ A-A @ L) <= n*eta+1e-10
    distance = op(adj(W) @ K @ W-L)
    ordered = np.max(abs(np.linalg.eigvalsh(K)-np.sort(predicted)))
    assert ordered <= distance+1e-10 and distance <= n*eta/low+1e-10
    if eta < 1e-11:
        close(np.linalg.eigvalsh(K), np.sort(predicted))
    return W, ordered, n*eta/low


def ladders():
    gap = 1.7
    for pairs in (1, 2):
        n = 2*pairs
        d = 2**n
        # The first slot is emitted and the input is inserted at the end.
        shift = np.rollaxis(I(2*d).reshape((2,)*(n+1)+(2*d,)), 0, n+1).reshape(2*d, 2*d)
        if pairs == 1:
            close(shift, C)
        x0 = psi if pairs == 1 else kron(psi, psi)
        W = flow(d, 1.7)
        U = kron(I(2), W) @ shift @ kron(I(2), adj(W))
        x = W @ x0
        close(norm(contraction(U, x, pairs))**2/d, 1)
        for shift_gap in (0., .03):
            k = np.array([.8+(gap+shift_gap)*j.bit_count() for j in range(d)])
            K = W @ np.diag(k) @ adj(W)
            # (1-w)|x><x| + w I/d is stationary and has known success.
            for w in (0., .01):
                p = 1-w+w/d
                _, err, cap = spectrum(U, K, x, p, gap, pairs)
                close(err, pairs*shift_gap)
            print(f"{pairs} pair(s), D={d}, gap shift={shift_gap:.2f}: "
                  f"ordered deviation {err:.8f}, tolerance {cap:.8f}.")


def energy_match(U, x):
    """Initial two random energy bits, last two inputs mixed, all labels summed."""
    Y = sequence(U, x, 4).reshape(4, 4, 4, 4, 4)
    post = np.einsum('s,sodhc->odhc', psi.conj(), Y)
    return sum(norm(post[a, :, a, :])**2 for a in range(4))/16


def delayed():
    gap = 1.7
    levels = np.array([0, 1, 1, 2])
    Q0 = np.stack([psi, I(4)[0], I(4)[3], abs(psi)], axis=1)
    count = 0
    for scale in (0., .003, .009, .014):
        rows = []
        for j in range(12):
            basis = flow(4, 1.1)
            H = basis @ np.diag(.43+gap*levels) @ adj(basis)
            R = np.diag(np.exp(1j*rng.uniform(-np.pi, np.pi, 2)))
            perturb = block_gate(np.r_[levels, levels+1], scale)
            U = (kron(I(2), basis) @ perturb @ kron(R, I(4))
                 @ C @ kron(I(2), adj(basis)))
            X = basis @ block_gate(levels, scale) @ Q0
            w = (1+j % 3)*.00025 if j % 2 else 0.
            weights = np.array([1-w, w/3, w/2, w/6])
            rho = (X*weights) @ adj(X)
            close(H @ rho, rho @ H)
            A = np.array([contraction(U, x, 1) for x in X.T])
            close(A[0], np.einsum('ijk,i->jk', iso(U, X[:, 0])[1], psi))
            prob = np.array([norm(a)**2/4 for a in A])
            close(prob.sum(), 1.)
            p = weights @ prob
            assert p >= .99
            W, _, _ = spectrum(U, H, X[:, 0], p, gap, 1)
            D = kron(I(2), adj(W)) @ U @ kron(I(2), W) @ adj(C)
            L = np.trace(adj(D).reshape(2, 4, 2, 4), axis1=1, axis2=3)/4
            returned = adj(polar(L))
            close(returned, r @ adj(polar(L @ r)))
            close(np.diag(np.diag(returned)), returned)
            coherent = weights @ np.array([evaluate(U, x, returned)[1] for x in X.T])
            matched = weights @ np.array([energy_match(U, x) for x in X.T])
            limit = bounds(max(0., 1-p))[-1]
            if w == 0:
                limit /= p
            assert limit <= coherent+1e-10 and coherent <= matched+1e-10
            # Swap the highest-probability eigenvector with the ground state.
            swap = X @ I(4)[[1, 0, 2, 3]] @ adj(X)
            reduction = np.trace(H @ (rho-swap @ rho @ adj(swap))).real
            assert reduction >= gap*(2*p-1)-1e-10
            rows.append([p, matched, coherent, limit])
            count += 1
        p, matched, coherent, limit = np.min(rows, axis=0)
        print(f"Perturbation {scale:.3f}, minima: p {p:.7f}, "
              f"energy {matched:.7f}, Bell {coherent:.7f}, bound {limit:.7f}.")
    print(f"{count} stationary preparations including {count//2} mixed, all passed.")


if __name__ == '__main__':
    thermal()
    ladders()
    delayed()
    assert bounds(.001)[-1] > .9459
    hits = sum(comb(128, k)*9459**k*541**(128-k) for k in range(115))
    assert 100*hits < 10000**128 and 100*999**4603 < 1000**4603
    print(f"Lower tail through 114 at 0.9459: {hits/10000**128:.9f}.")
    print(f"No misses among 4603 at 0.999: {999**4603/1000**4603:.9f}.")
    print("Synthetic calculations only. No measurement data.")
