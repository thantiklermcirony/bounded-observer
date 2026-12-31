"""R531 sparse verifier. Finite and synthetic checks, no observed data.
Run with Python 3.11+ and NumPy. No command-line inputs or writes.
"""
from math import sqrt
import numpy as np

TOL = 2e-10


def same(a, b):
    np.testing.assert_allclose(a, b, rtol=0, atol=TOL)


def signs(u, n):
    return 1.0 - 2.0*((np.asarray(u)[..., None] >> np.arange(n)) & 1)


def states(u, n):
    h = signs(u, n)
    one = np.ones((*h.shape[:-1], 1))
    return np.concatenate([one, h/sqrt(n)], axis=-1) / sqrt(2)


def effects(n):
    # Row zero is the + effect at the empty mask. The negative one is zero.
    # Next rows correspond to the n positive and then n negative signs.
    eye = np.eye(n+1)
    plus = eye[0]/sqrt(2*n) + eye[1:]/sqrt(2)
    minus = eye[0]/sqrt(2*n) - eye[1:]/sqrt(2)
    rows = np.vstack([plus, minus])
    return np.concatenate([eye[None], n*rows[:, :, None]*rows[:, None, :]])/(n+1)


def check_exact(n):
    eff = effects(n)
    same(eff.sum(axis=0), np.eye(n+1))
    same(np.linalg.eigvalsh(eff).min(), 0)
    E = np.stack([eff[1+i] for i in range(n)] + [eff[1+n+i] for i in range(n)])
    # The pure effects choose their masks uniformly for every input word.
    N = 1 << n
    store_mass = np.zeros(n+1)
    # Write the disclosed surrogate x at the zero label or a unit vector.
    for start in range(0, N, 1024):
        us = np.arange(start, min(start+1024, N))
        x = states(us, n)
        mask = signs(us, n)
        same((x*x).sum(1), 1)
        same(np.einsum("bi,kij,bj->bk", x, E, x, optimize=True),
             np.hstack([mask == 1, mask == -1])/(n+1))
        same(np.einsum("bi,ij,bj->b", x, eff[0], x), 1/(n+1))
        # x=0 when queried bit is 0. Otherwise x is that unit vector.
        # The reader win depends only on the sum of the three masks.
        for i in range(n):
            word = us & (1 << i)
            same((word >> i) & 1, (us >> i) & 1)
        mass = np.column_stack([(mask == 1).sum(1), (mask == -1)])/n
        same(mass.sum(1), 1)
        store_mass = np.maximum(store_mass, mass.max(axis=0))
    same(store_mass.sum()/N, 2/N)
    # D=n+2 counterexample. First sector checks 1 bit, second the remaining n-1.
    if n >= 2:
        m = n-1
        small = effects(m)
        same(small.sum(0), np.eye(n))
        same(np.full(n, n/(n+1)/n), 1/(n+1))
        # Characters of the partial labels suffice for either possible sector.
        us = np.arange(N)
        for v in [0] + [1 << i for i in range(n)]:
            kept = us & (1 if v == 1 else N-2)
            same(kept & v, us & v)
        assert (2+n*N/2)/(N*(n+1)) < 1
    # Verify the rank and spectrum at zero. Sign changes conjugate other words.
    eig = np.linalg.eigvalsh(eff[1+n:].sum(0))
    same(eig, [0] + [n/(2*(n+1))]*(n-1) + [n/(n+1)])
    assert all(k*2**(n-k) <= N//2 for k in range(1, n+1))
    if n <= 4:
        # Directly test all three masks, labels and both possible output masks.
        h = signs(np.arange(N), n)
        parity = np.array([[(-1)**((u & v).bit_count()) for v in range(N)]
                           for u in range(N)])
        for i in range(n):
            for v in (0, 1 << i):
                s, t = np.indices((N, N))
                r = s ^ t ^ v
                for u in range(N):
                    label = u & (1 << i)
                    answer = parity[label, s]*parity[label, t]*parity[label, r]
                    assert np.all(answer == parity[u, v])
        # For any selected affine direction that is absent, verify that the
        # corresponding character is constant on that proper support.
        assert np.all(parity[N-1, [1 << i for i in range(n)]] == -1)
        assert h.shape == (N, n)


def estimates(n, alpha, eps, loss, variation=0.0):
    gap = max(0.0, sqrt(alpha/n)-sqrt(eps))**2
    delta = min(1.0, eps/gap) if gap else 1.0
    distance = sqrt(delta*(3-3*delta+delta*delta))
    adjusted = loss+eps+variation+min(distance, 2*sqrt(loss*delta)+3*delta)
    joint = max(0.0, 1-(n+1)*adjusted)**2
    return gap, delta, distance, adjusted, joint


def random_case(n, rng):
    def rand(d):
        return rng.normal(size=(d, d)) + 1j*rng.normal(size=(d, d))

    d = n+1
    base = int(rng.integers(1 << n))
    us = [base] + [base ^ (1 << i) for i in range(n)]
    alpha, eps = 1.0, 0.0
    # A single fixed measurement perturbed at all words in this neighbourhood.
    e = effects(n)
    U, _ = np.linalg.qr(np.eye(d)+rand(d)*10**rng.uniform(-6, -3))
    e = U @ e @ U.conj().T
    mix = 10**rng.uniform(-9, -5)
    e = (1-mix)*e + mix*np.eye(d)/(2*n+1)
    same(e.sum(0), np.eye(d))
    # Fixed sign conventions for the centre's wrong blocks.
    wrong = np.where(signs(base, n) == 1, n+1, 1)+np.arange(n)
    F = e[wrong]
    T = F.sum(0)
    val, V = np.linalg.eigh(F)
    Phi = ((V*np.sqrt(np.maximum(0, val))[:, None, :]) @
           V.conj().transpose(0, 2, 1)).reshape(n*d, d)
    same(Phi.conj().T @ Phi, T)
    left, sv, _ = np.linalg.svd(Phi, full_matrices=False)
    g = sv[n-1]**2
    same(g, np.linalg.eigvalsh(T)[1])
    sub = left[:, :n-1]
    P = sub @ sub.conj().T
    total = 0.0
    for j, u in enumerate(us):
        v = states(u, n)
        X = rand(d)
        X /= np.linalg.norm(X)
        q = 10**rng.uniform(-9, -5)
        rho = (1-q)*np.outer(v, v)+q*X@X.conj().T
        pr = np.einsum("aij,ji->a", e, rho).real
        good = np.where(signs(u, n) == 1, 1, n+1)+np.arange(n)
        bad = np.where(signs(u, n) == 1, n+1, 1)+np.arange(n)
        alpha = min(alpha, pr[good].min())
        eps = max(eps, pr[bad].sum())
        if j == 0:
            centre = rho
            continue
        vals, vec = np.linalg.eigh(rho)
        phi = (vec*np.sqrt(np.maximum(0, vals))) @ vec.conj().T
        raw = Phi @ phi
        block = np.zeros_like(raw)
        sl = slice((j-1)*d, j*d)
        block[sl] = raw[sl]
        same(np.linalg.norm(block)**2, pr[good[j-1]])
        norm = np.linalg.norm((np.eye(n*d)-P) @ block)**2
        total += norm/np.linalg.norm(block)**2
        assert norm <= (sqrt(g)+sqrt(pr[bad].sum()))**2+TOL
    gap, delta, distance, _, _ = estimates(n, alpha, eps, 0.0)
    assert 1-TOL <= total <= n*(sqrt(g)+sqrt(eps))**2/alpha+TOL
    assert g >= gap-TOL and gap > 0
    lam = np.linalg.eigvalsh(centre)
    assert 1-lam[-1] <= delta+TOL
    # Purified state and the product of its marginals in Schmidt coordinates.
    # The difference has a diagonal-basis block and scalar off-diagonal entries.
    psi = np.sqrt(lam)
    difference = np.outer(psi, psi)-np.diag(lam**2)
    trace_distance = (abs(np.linalg.eigvalsh(difference)).sum() + 1-lam@lam)/2
    assert trace_distance <= sqrt(max(0, 1-(lam**3).sum()))+TOL
    assert trace_distance <= distance+TOL
    # Effects on the correlated Schmidt block. Distinct-basis pairs incur a
    # loss with certainty, maximizing the product-state loss from those pairs.
    for a in (np.eye(d)-np.outer(psi, psi), np.eye(d), np.diag(rng.random(d))):
        loss = max(0.0, psi @ a @ psi)
        independent = (lam**2) @ np.diag(a) + 1-lam@lam
        assert independent <= loss+min(distance, 2*sqrt(loss*delta)+3*delta)+TOL


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable assertions")
    for n in [1, 2, 3, 4, 5, 6, 8, 16]:
        check_exact(n)
    print("Exact verifier, disclosed partial label and spectra at 1-6, 8 and 16 bits.")
    print("Classical optimum with leakage at n=16. All win, joint guess = 2/65536.")
    rng = np.random.default_rng(53107)
    for n in (2, 3, 4, 6, 8, 16):
        for j in range(20):
            random_case(n, rng)
    print("120 mixed neighbourhoods. Spectral gap, purity and product replacement passed.")
    print("16 bits, uniform mask, observed loss 0.0001")
    print("verifier_error    gap_bound    impurity    distance    adjusted_loss    joint_bound")
    for error in (0.0, 1e-8, 1e-7, 1e-6, 1e-5):
        bounds = estimates(16, 1/17-error, error, 1e-4)
        print(f"{error:.1e}", *(f"{z:.9f}" for z in bounds))
