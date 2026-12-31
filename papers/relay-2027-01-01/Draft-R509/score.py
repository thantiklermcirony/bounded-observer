"""Deterministic numerical checks for Score.md. Run with Python 3 and NumPy."""

from itertools import combinations

import numpy as np


TOL = 1e-10


def close(x, y):
    np.testing.assert_allclose(x, y, rtol=0, atol=TOL)


def adj(x):
    return x.swapaxes(-2, -1).conj()


def tr(x):
    return np.trace(x, axis1=-2, axis2=-1)


def ray(x):
    return x[..., :, None] * x[..., None, :].conj()


def preparations(m, rng):
    """Rotate the entire family. Only the first m labels are necessarily pure."""
    def gaussian():
        return rng.normal(size=(m, m)) + 1j * rng.normal(size=(m, m))

    u, _ = np.linalg.qr(gaussian())
    labels = list(ray(u.T))
    for i, j in combinations(range(m), 2):
        phase = np.exp(2j * np.pi * rng.random())
        for z in (phase, 1j * phase):
            v = (u[:, i] + z * u[:, j]) / np.sqrt(2)
            g = gaussian()
            mixed = g @ adj(g)
            labels.append(0.85 * ray(v) + 0.15 * mixed / tr(mixed))
    return np.array(labels)


class Device:
    """Simulate projected joint inputs and a weighted partial trace.

    A=0 gives the ideal instrument. A reset replaces the retained state by
    I/m with the specified probability while leaving the sign unchanged.
    """

    def __init__(self, a, reset=0.0):
        m = self.m = len(a)
        self.a, self.reset = a, reset
        eye = np.eye(m * m)
        swap = eye.reshape(m, m, m, m).swapaxes(0, 1).reshape(eye.shape)
        self.s, self.h = (eye + swap) / 2, (eye - swap) / 2
        self.eq = self.s @ np.kron(np.eye(m), a) @ self.s
        self.eb = self.h @ np.kron(np.eye(m), np.eye(m) - a) @ self.h
        self.effect = self.eq + self.eb

    def branches(self, x, y):
        m = self.m
        w = np.einsum("...ij,...kl->...ikjl", x, y)
        w = w.reshape(*w.shape[:-4], m * m, m * m)
        sym, anti = self.s @ w @ self.s, self.h @ w @ self.h

        def weighted(v, b):
            # Cyclicity within slot two converts the two square roots into b.
            v = v.reshape(*v.shape[:-2], m, m, m, m)
            return np.einsum("...ikjl,lk->...ij", v, b)

        def output(b):
            f = weighted(sym, b) + weighted(anti, np.eye(m) - b)
            return (1 - self.reset) * f + self.reset * tr(f)[..., None, None] * np.eye(m) / m

        return output(self.a), output(np.eye(m) - self.a)

    def rate(self, x, y, effect=None):
        e = self.effect if effect is None else effect
        p = np.einsum("...ij,...kl,jlik->...", x, y, e.reshape((self.m,) * 4))
        close(p.imag, 0)
        return p.real


def observe(device, labels):
    """Use the device's sign rates and the ability to feed its returns back."""
    m, n = device.m, len(labels)
    x, y = labels[:, None], labels[None, :]
    p = device.rate
    table = p(x, y)
    minus, plus = device.branches(x, y)
    close(tr(minus), table)
    close(tr(plus), 1 - table)
    for f in (minus, plus):
        close(f, f.swapaxes(0, 1))
        close(f, adj(f))
        assert np.linalg.eigvalsh(f).min() > -TOL

    # An orthonormal basis of the zero-sum coefficient space.
    basis, _ = np.linalg.qr(np.eye(n)[:, :-1] - np.eye(n)[:, -1:])
    gamma = np.linalg.eigvalsh(-basis.T @ table @ basis).min()
    rank = np.linalg.matrix_rank(table, tol=TOL)
    r, mid = minus + plus, (x + y) / 2
    loss = p(r, mid) - (p(r, r) + p(mid, mid)) / 2
    close(loss, -p(r - mid, r - mid) / 2)
    if gamma > TOL:
        assert loss.min() >= -TOL
        norm = np.abs(np.linalg.eigvalsh(r - mid)).sum(axis=-1)
        assert np.mean(norm**2) <= 2 * n * loss.mean() / gamma + TOL
    # Full-rank alternative, comparing both returns against every label.
    diff = p(r[:, :, None], labels) - p(mid[:, :, None], labels)
    squared = np.mean(diff**2)
    block = table[:m, :m]
    score = block[~np.eye(m, dtype=bool)].mean() - np.diag(block).mean()
    return table, rank, gamma, loss.mean(), squared, score, minus, plus


def check_score_proof(device, labels):
    """Test the phase identity, traceless reduction and bound on mixed inputs."""
    p, m = device.rate, device.m
    # The rotated preparations make this computational plane nontrivial.
    x, y = np.eye(m)[:2]
    ax, ay = (p(ray(v), ray(v)) for v in (x, y))
    w = np.kron(x, y) + np.kron(y, x)
    w = w.reshape(m, m)
    b = w @ device.a.T @ adj(w)
    close([b[0, 0], b[1, 1]], [ay, ax])
    close(p(ray(x), ray(y), device.eq), (ax + ay) / 4)
    for r in (0.5, 1.0, 2.0):
        v = x + r * np.array([1, -1, 1j, -1j])[:, None] * y
        f, _ = device.branches(ray(v), ray(v))
        k = f.mean(axis=0)
        close(k, ax * ray(x) + r**2 * b + r**4 * ay * ray(y))
        close(k[1, 1], r**2 * k[0, 0])

    x, y = labels[:, None], labels[None, :]
    delta = x - y
    values, vectors = np.linalg.eigh(delta)
    projectors = ray(vectors.swapaxes(-2, -1))
    q = p(delta, delta, device.eq)
    close(q, (values**2 * p(projectors, projectors)).sum(axis=-1) / 2)
    assert q.min() >= -TOL
    g = p(x, y) - (p(x, x) + p(y, y)) / 2
    b = lambda u, v: p(u, v, device.eb)
    close(g, b(x, y) - (b(x, x) + b(y, y) + q) / 2)
    assert (g - (1 - tr(x @ y).real) / 2).max() <= TOL


def run(m):
    labels = preparations(m, np.random.default_rng(509 + m))
    n = m * m
    assert np.linalg.matrix_rank(labels.reshape(n, n)) == n
    x, y = labels[:, None], labels[None, :]
    mid, jordan = (x + y) / 2, x @ y + y @ x
    ideal = Device(np.zeros((m, m)))
    table, rank, gamma, loss, squared, score, minus, plus = observe(ideal, labels)
    assert rank == n and gamma > TOL
    close([loss, squared, score], [0, 0, 0.5])
    close(table, (1 - tr(x @ y)) / 2)
    close(minus, mid / 2 - jordan / 4)
    close(plus, mid / 2 + jordan / 4)
    check_score_proof(ideal, labels)

    # All off-diagonal anchor rates are right, but one matching rate is wrong.
    t = 1 / 8
    rival = Device(t * labels[m - 1])
    bad, rank, gap, loss, squared, c, minus, plus = observe(rival, labels)
    assert rank == n and gap > TOL and c < 0.5
    close([loss, squared, c], [0, 0, 0.5 - t / m])
    close(minus + plus, mid)
    close(bad, table + tr(rival.a @ jordan) / 2)
    close(bad[:m, :m], (1 - np.eye(m)) / 2 + np.diag([0] * (m - 1) + [t]))
    check_score_proof(rival, labels)

    # A small reset preserves every isolated sign probability.
    reset = Device(ideal.a, reset=0.1)
    same, rank, gap, loss, squared, score, _, _ = observe(reset, labels)
    assert rank == n and gap > TOL and loss > TOL and squared > TOL
    close(same, table)
    close(score, 0.5)
    close(loss, reset.reset**2 * np.mean(tr(mid @ mid) - 1 / m) / 4)

    duplicate = labels.copy()
    duplicate[-1] = duplicate[-2]
    _, rank, gap, l, s, score, _, _ = observe(ideal, duplicate)
    assert rank == n - 1 and abs(gap) <= TOL
    close([l, s, score], [0, 0, 0.5])
    print(f"m={m}  pairs={n*n:3d}  ideal C=0.500000 L=0 gamma={gamma:.6f}"
          f"  rival C={c:.6f}  reset L={loss:.8f}  duplicate rank={rank}/{n}")


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Run without -O so the checks are enabled.")
    for dimension in range(2, 6):
        run(dimension)
    print("All numerical checks passed.")
