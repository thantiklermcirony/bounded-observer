"""Finite numerical checks of Rivals.md. Python 3.11 and NumPy."""
import os
os.environ["OPENBLAS_NUM_THREADS"] = "1"
os.environ["OMP_NUM_THREADS"] = "1"
import numpy as np

I, X, Y, Z = (np.asarray(a, dtype=complex) for a in (
    [[1, 0], [0, 1]], [[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]))
gamma = [np.kron(X, I), np.kron(Y, I), np.kron(Z, X), np.kron(Z, Y)]


def check(a, b, tol=1e-10):
    assert np.max(np.abs(a-b)) < tol


def rotation(i, j, theta):
    return np.cos(theta/2)*np.eye(4) + np.sin(theta/2)*gamma[j]@gamma[i]


def align(t):
    x = np.arctan(t)
    return rotation(0, 2, x) @ rotation(1, 3, x) @ rotation(0, 1, -x)


def lists(r, folded):
    slot = np.diag([np.sqrt(r)] + [0.]*(r-1))
    w = [gamma[1], -gamma[0]] if folded else gamma[2:]
    return np.array([np.kron(slot, x) for x in gamma[:2] + w])


def bare(p, t):
    return p[:2] + t*p[2:]


def rank(p):
    cols = p.reshape(4, -1)
    gram = (cols @ cols.conj().T).real / p.shape[-1]
    check(np.diag(gram), np.ones(4))
    return np.linalg.matrix_rank(gram, tol=1e-8)


def shift(r, folded, periodic):
    link = np.zeros((4*r, 4*r), complex)
    for i in range(r):
        j = (i+1) % r
        dest = j if periodic else i+1
        step = align(dest) @ align(i).conj().T if folded else np.eye(4)
        link[4*j:4*j+4, 4*i:4*i+4] = step
    check(link.conj().T @ link, np.eye(4*r))
    return link


def orbit(link, coeff, count):
    p = np.eye(len(link))
    values = []
    for t in range(count):
        values.append(p @ bare(coeff, t) @ p.conj().T)
        p = link @ p
    return np.array(values)


def active_phases(link, g, r):
    c = g[0] - 1j*g[1]
    d = g[2] - 1j*g[3]
    v = (c+1j*d)/2
    normalized = []
    for _ in range(r):
        normalized.append(v)
        v = link @ v @ link.conj().T
    # B is periodic. The orbit DFT is its spectral resolution on v.
    coeff = np.fft.fft(normalized, axis=0)/r
    w = np.sum(np.abs(coeff)**2, axis=(1, 2))/len(link)
    check(w, np.ones(r)/r)
    return np.count_nonzero(w > 1e-9)


def clock_test(m, periodic):
    r = m if periodic else m-1
    f, g = lists(r, True), lists(r, False)
    a, b = shift(r, True, periodic), shift(r, False, periodic)
    assert (rank(f), rank(g)) == (2, 4)
    check(np.linalg.matrix_power(b, r), np.eye(4*r))
    if periodic:
        d = np.zeros_like(a)
        for j in range(r):
            d[4*j:4*j+4, 4*j:4*j+4] = align(j)
        check(a, d @ b @ d.conj().T)
        check(np.linalg.matrix_power(a, r), np.eye(4*r))
    else:
        assert np.linalg.norm(np.linalg.matrix_power(a, r)-np.eye(4*r)) > 1
    x, y = orbit(a, f, m+1), orbit(b, g, m+1)
    check(x[:m], y[:m])
    assert np.linalg.norm(x[m]-y[m]) > 1e-3
    phases = active_phases(b, g, r)
    assert phases == r
    print(f"{m:3d} {r:5d} {4*r:5d} {phases:6d}   2/4      "
          f"{str(periodic):5s}       matched")


def chain(link, p, contacts, local):
    # link is the inverse action. A forward port uses its adjoint.
    m, r = len(local), len(link)
    width = 2*r
    h = np.zeros((width*m, width*m), complex)
    gauge = np.zeros_like(h)
    for t in range(m):
        sl = slice(width*t, width*(t+1))
        gauge[sl, sl] = np.kron(I, np.linalg.matrix_power(link, t))
        x, y = bare(p, t)
        h[sl, sl] = np.kron(Z, x) + np.kron(I-Z, y) + np.kron(local[t], np.eye(r))
        if t > 0:
            prev = slice(width*(t-1), width*t)
            h[sl, prev] = np.kron(contacts[t-1], link.conj().T)
            h[prev, sl] = h[sl, prev].conj().T
    check(h, h.conj().T)
    return h, gauge @ h @ gauge.conj().T


def chain_test(rng):
    m, r = 5, 4
    def random(n):
        return rng.normal(size=(n, 2, 2)) + 1j*rng.normal(size=(n, 2, 2))
    local, contacts = random(m), random(m-1)
    local = (local + local.conj().transpose(0, 2, 1))/2
    x, a = chain(shift(r, True, False), lists(r, True), contacts, local)
    y, b = chain(shift(r, False, False), lists(r, False), contacts, local)
    assert np.linalg.norm(x-y) > 1
    check(a, b)
    print(f"Chain generator dimension {len(x)}. Transformed matrices agree.")


def lag_test(rng):
    kappa = 4*np.pi/np.expm1(4*np.pi)
    trials = 0
    for m in range(3, 13):
        h = np.arange(m-1)[None, :] - np.arange(m-1)[:, None]
        for s in range(1, m-1):
            phases = np.exp(2j*np.pi*rng.random(s))
            u, v = rng.normal(size=(2, s)) + 1j*rng.normal(size=(2, s))
            v /= np.linalg.norm(v)
            cols = np.array([phases**t*(u+(1-1j*t)/(1+1j*t)*v) for t in range(m)])
            gram = cols.conj() @ cols.T
            powers = phases[:, None, None]**h
            def corr(a, b):
                return np.einsum('j,jpq->pq', a.conj()*b, powers)
            p, z, x, y = corr(u, u), corr(v, v), corr(u, v), corr(v, u)
            positive = 2*z/(2+1j*h)
            assert np.linalg.eigvalsh(positive)[0] >= kappa - 1e-10
            reduced = z-(x+y)/2
            assert np.linalg.matrix_rank(reduced, tol=1e-8) <= s
            error = 0.
            for lag in range(m-1):
                for t in range(m-lag):
                    den = 1+1j*lag+t*(t+lag)
                    predicted = (den*(p-x-y+z)+(2+1j*lag)*(x+y)
                                 + 1j*(2*t+lag)*(y-x)-2j*lag*z)
                    check(gram[t, t+lag]*den, predicted[0, lag])
                    error = max(error, abs(gram[t, t+lag]-gram[0, lag]))
            assert error >= kappa/(10*2**s*m**3)
            trials += 1
    print(f"Lag expansion, integral kernel and rank checks passed for {trials} phase lists.")


if __name__ == "__main__":
    for i in range(4):
        for j in range(4):
            check(gamma[i] @ gamma[j] + gamma[j] @ gamma[i], 2*(i == j)*np.eye(4))
    print("  m slots   dim phases   ranks    same period  transported lists")
    for m in (3, 4, 5, 8, 13, 21):
        for periodic in (False, True):
            clock_test(m, periodic)
    rng = np.random.default_rng(375)
    chain_test(rng)
    lag_test(rng)
