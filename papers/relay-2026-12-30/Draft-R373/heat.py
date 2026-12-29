"""Finite checks for Heat.md. Run with Python 3 and NumPy, assertions enabled."""
from itertools import combinations
import numpy as np


def entropy(x):
    vals = np.linalg.eigvalsh(x) if x.ndim == 2 else x
    assert np.min(vals) > -2e-12 and np.isclose(np.sum(vals), 1)
    vals = vals[vals > 0]
    return -vals @ np.log(vals)


def test_data(energies, beta=(0.25, 1.7), prior=(0.45, 0.55)):
    e, beta, prior = map(np.asarray, (energies, beta, prior))
    p = np.exp(-np.outer(beta, e))
    p /= p.sum(1, keepdims=True)
    m = prior @ p
    r = p * prior[:, None] / m
    b = beta @ r
    gap = e[None, :] - e[:, None]
    ell = np.log(m[:, None] / m)
    kl = np.sum(r[:, :, None] * np.log(r[:, :, None] / r[:, None, :]), axis=0)
    assert np.allclose(kl, b[:, None] * gap - ell, atol=1e-12, rtol=0)
    mask = gap != 0
    c = np.min(kl[mask] / gap[mask] ** 2)
    pts = [(ell[i, j] / gap[i, j] ** 2, b[i] / gap[i, j], i, j)
           for i, j in zip(*np.where(mask))]
    choices = [(y, [(1.0, i, j)]) for x, y, i, j in pts if x >= 0]
    for (x, y, i, j), (u, v, k, l) in combinations(pts, 2):
        if x * u < 0:
            t = u / (u - x)
            choices.append((t*y + (1-t)*v, [(t, i, j), (1-t, k, l)]))
    cret, weights = min(choices)
    assert cret + 1e-12 >= c > 0
    return e, beta, prior, p, m, b, gap, ell, kl, c, cret, weights


def quantum(data, u, sigma):
    e, beta, prior, p, m, b, gap, ell, kl, c, cret, _ = data
    d, s = len(e), len(sigma)
    out = np.array([u @ np.kron(np.diag(ps), sigma) @ u.conj().T for ps in p])
    omega = np.einsum('s,sij->ij', prior, out)
    tau = np.trace(omega.reshape(d, s, d, s), axis1=0, axis2=2)
    ds = entropy(tau) - entropy(sigma)
    energy = np.repeat(e, s)
    w = np.diagonal(out, axis1=1, axis2=2).real @ energy - p @ e
    mean = (prior * beta) @ w
    # Distinct bases for the incoming and outgoing controller.
    lam, a = np.linalg.eigh(sigma)
    nu, z = np.linalg.eigh(tau)
    transformed = np.kron(np.eye(d), z.conj().T) @ u @ np.kron(np.eye(d), a)
    modsq = np.abs(transformed.reshape(d, s, d, s)) ** 2
    f = np.einsum('jcik,k,i->ij', modsq, lam, m)
    jump = np.sum(f * gap**2)
    comm = (energy[:, None] - energy[None, :]) * u
    hs = np.trace(comm @ np.kron(np.diag(m), sigma) @ comm.conj().T).real
    assert abs(hs - jump) < 1e-10
    # Chain rule on classical arrays from the two spectral bases.
    lhs = ((prior[:, None] * p)[:, None, None, :, None]
           * lam[None, None, None, None, :] * modsq[None, ...])
    rhs = ((prior[:, None] * p)[:, :, None, None, None]
           * nu[None, None, :, None, None] * modsq[None, ...])
    def divergence(l, r):
        mask = l > 1e-14
        assert np.all(r[mask] > 0)
        return l[mask] @ np.log(l[mask] / r[mask])
    joint = divergence(lhs, rhs)
    residual = divergence(lhs.sum(0), rhs.sum(0))
    assert max(abs(mean + ds - joint), abs(joint - np.sum(f*kl) - residual),
               abs(residual - ds - np.sum(f * ell))) < 1e-9
    assert mean + ds + 1e-10 >= c*jump
    if ds <= 1e-12:
        assert mean + 1e-10 >= cret*jump
    return w, mean, ds, jump, tau


def swap_test():
    data = test_data([0, 1.3])
    e, _, _, p, m, _, _, _, _, c, cret, _ = data
    u = np.eye(4)[[0, 2, 1, 3]]
    w, _, _, _, _ = quantum(data, u, np.diag(p[0]))
    variance = p[0] @ (e**2) - (p[0] @ e)**2
    assert abs(w[0]) < 1e-12 and variance > 0
    print(f"One-temperature swap   W0=0   J0={2*variance:.8f}")
    _, mean, ds, jump, tau = quantum(data, u, np.diag(m))
    assert abs(ds) < 1e-12 and np.allclose(tau, np.diag(m))
    assert abs(mean/jump - cret) < 1e-12
    print(f"Mixture-return swap    B={mean:.8f}   J={jump:.8f}"
          f"   B/J={mean/jump:.8f}   c_ret={cret:.8f}   c={c:.8f}")


def no_entropy_test():
    data = test_data([0, 1, 2, 3])
    g = np.polynomial.polynomial.polyfromroots([*np.exp(-data[1]), 1.]) * (-0.25)
    # Explicit permutation followed by real rotations, with a pure controller.
    u = np.zeros((32, 32))
    used = set()
    for i, gi in enumerate(g):
        j = i + (1 if gi > 0 else -1)
        rows = [8*i + 2*i, 8*j + 2*i + 1]
        used.update(rows)
        ca, sa = np.sqrt(1 - abs(gi)), np.sqrt(abs(gi))
        u[np.ix_(rows, [8*i, 8*i+1])] = [[ca, -sa], [sa, ca]]
    u[sorted(set(range(32)) - used), [j for j in range(32) if j % 8 >= 2]] = 1
    assert np.allclose(u.T @ u, np.eye(32))
    w, _, ds, jump, _ = quantum(data, u, np.diag([1.] + [0.]*7))
    assert max(abs(w)) < 1e-12 and min(ds, jump) > 0
    print(f"Pure-controller example W0=W1=0   J={jump:.8f}   entropy gain={ds:.8f}")


def ladder(data, h, i, j):
    # Evolve the two affected sequences of probabilities by the actual cycle.
    m, b, gap, ell = data[4:8]
    y = np.exp(-np.arange(h*h+1)/h)
    sigma = np.array([y/m[i], y/m[j]])
    sigma /= sigma.sum()
    w = np.array([m[i], m[j]])[:, None] * sigma
    new = np.array([np.r_[w[0, 1:], w[1, -1]], np.r_[w[0, 0], w[1, :-1]]])
    tau = sigma + (new-w)
    ds = entropy(tau.ravel()) - entropy(sigma.ravel())
    f, back = w[0, 0], w[1, -1]
    mean = gap[i, j] * (b[i]*f - b[j]*back)
    jump = gap[i, j]**2 * (f+back)
    residual = ds+(f-back)*ell[i, j]
    exact = np.sum(new*np.log(new/w))
    assert abs(exact - (f-back)/h) < 1e-12
    assert -1e-11 <= residual <= exact + 1e-11
    return np.array([mean, jump, ds])/f


def sharpness_test():
    data = test_data([0., 0.7, 2., 3.1])
    gap, _, kl, c, cret, weights = data[6:]
    ratio = np.full(gap.shape, np.inf)
    np.divide(kl, gap**2, out=ratio, where=gap != 0)
    u, v = np.unravel_index(np.argmin(ratio), gap.shape)
    print(f"Four-level constants   c={c:.8f}   c_ret={cret:.8f}")
    print("h   single (B+dS)/J   flagged B/J   flagged dS/J")
    for h in (10, 30, 100, 300):
        mean, jump, ds = ladder(data, h, u, v)
        # Weighted blocks expressed per common forward mass, a slight uphill bias.
        flows = [(w/gap[i,j]**2, i, j) for w, i, j in weights]
        flows.append((5/h, 0, 1))
        a, z, s = sum(t*ladder(data, h, i, j) for t, i, j in flows)
        assert (mean+ds)/jump >= c-1e-10
        assert s < 0 and a/z >= cret-1e-10
        print(f"{h:3d} {((mean+ds)/jump):15.8f} {a/z:13.8f} {s/z:14.8f}")


def random_checks():
    rng = np.random.default_rng(373)
    def random_matrix(m, n):
        return rng.normal(size=(m, n)) + 1j*rng.normal(size=(m, n))
    ntest = 0
    for energies in ([0., 1.], [0., 0., .6, 2.], [0., .1, 1., 1.7, 2.]):
        data = test_data(energies)
        for s in range(1, 5):
            n = len(energies)*s
            for rank in range(1, s+1):
                for _ in range(12):
                    u, _ = np.linalg.qr(random_matrix(n, n))
                    a = random_matrix(s, rank)
                    sigma = a @ a.conj().T
                    quantum(data, u, sigma/np.trace(sigma).real)
                    ntest += 1
    print(f"Complex unitary checks {ntest} passed, including rank-deficient inputs")


if __name__ == "__main__":
    swap_test()
    no_entropy_test()
    sharpness_test()
    random_checks()
