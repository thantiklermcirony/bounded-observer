"""R464. Checks of the seven-direction inverse problem and acoustic limit."""

from itertools import combinations, product
from math import cos, pi, sqrt

import numpy as np


S = np.array([s for s in product((0, 1), repeat=3) if any(s)], dtype=int)
E = np.eye(3, dtype=int)
RAYS = np.array([*E, *(i - j for i, j in combinations(E, 2)), (1, 1, 1)])
K = RAYS * (pi / 2)
PARITY = (-1) ** (S.sum(axis=1) + 1)
R, CAP = 0.5, 20


def examples():
    w = np.where(S.sum(axis=1) == 2, 4, 6) / 72
    base = w[:, None, None] * np.eye(2)
    hidden = base + PARITY[:, None, None] * np.diag([1, -1]) / 24
    visible = base.copy()
    visible[np.all(S == E[0], axis=1)] += np.array([[0, 1], [1, 0]]) / 24
    return {"scalar": base, "hidden": hidden, "split": visible}


def combine(coefficients, a):
    return np.einsum("s,sij->ij", coefficients, a)


def symbol(a, k):
    return combine(4 * np.sin(S @ k / 2)**2, a)


def acoustic(a, p):
    return combine((S @ p)**2, a)


def factors(a):
    # B_s^* B_s = A_s. The B_s need not be symmetric.
    return np.linalg.cholesky(a).transpose(0, 2, 1)


def bell(a, k):
    lam = np.linalg.eigvalsh(symbol(a, k))
    assert 0 <= lam.min() and lam.max() < pi**2
    phase = np.exp(1j * np.sqrt(lam))
    h = (1 - R) * phase / (1 - R * phase)
    x, y = h.real.mean(), (h**2).real.mean()
    assert abs(score(x, y) - np.var(h.real)) < 1e-13
    return x, y, np.var(h.real)


def score(x, y):
    return (y + (1 - R + 2 * R * x) / (1 + R)) / 2 - x*x


def capped(a, k):
    # Independently evolve the full vertex and edge block at the chosen k.
    d = a.shape[1]
    c = ((1 - np.exp(1j * (S @ k)))[:, None, None] * factors(a)).reshape(-1, d)
    h = np.zeros((len(c) + d,)*2, dtype=complex)
    h[d:, :d] = c
    h[:d, d:] = c.conj().T
    levels, v = np.linalg.eigh(h)
    u = (v * np.exp(-1j * levels)) @ v.conj().T
    evolution = np.eye(len(u), dtype=complex)
    out = []
    for _ in range(2 * CAP + 1):
        out.append(np.trace(evolution[:d, :d]).real / d)
        evolution = evolution @ u
    probs = np.zeros(CAP + 1)
    probs[1:CAP] = (1 - R) * R**np.arange(CAP - 1)
    probs[CAP] = R**(CAP - 1)
    assert abs(sum(probs) - 1) < 1e-14
    x = probs @ out[:CAP + 1]
    y = np.convolve(probs, probs) @ out
    return x, y, score(x, y)


def check_physical_block(a):
    # A full 4^3 torus. Compute the signed sum of pair exchanges on a vector.
    d = a.shape[1]
    cells = list(product(range(4), repeat=3))
    number = {x: i for i, x in enumerate(cells)}
    n = len(cells) * d
    b = factors(a)
    c = np.zeros((len(S)*n, n))
    for i, x in enumerate(cells):
        for j, step in enumerate(S):
            t = number[tuple((step + x) % 4)]
            rows = slice(j*n + i*d, j*n + (i+1)*d)
            c[rows, i*d:(i+1)*d] = b[j]
            c[rows, t*d:(t+1)*d] = -b[j]
    assert np.allclose(c.sum(axis=0), 0)
    assert np.allclose(c.sum(axis=1), 0)
    dark = np.zeros(len(c))
    dark[:n], dark[n:2*n] = 1, -1
    assert abs(dark.sum()) < 1e-12 and np.linalg.norm(c.T @ dark) < 1e-12
    for k in K:
        plane = np.kron(np.exp(1j * (np.array(cells) @ k))[:, None], np.eye(d))
        assert np.max(abs(c.T @ (c @ plane) - plane @ symbol(a, k))) < 1e-12
    data = np.random.default_rng(464).normal(size=n + len(c))
    swapped = np.zeros_like(data)
    rows, cols = np.nonzero(c)
    for i, j in zip(rows, cols):
        diff = c[i, j] * (data[n+i] - data[j])
        swapped[j] += diff
        swapped[n+i] -= diff
    expected = np.r_[c.T @ data[n:], c @ data[:n]]
    assert np.max(abs(swapped - expected)) < 1e-12
    print(f"full signed exchange and dark reference verified at dimension {len(data)}")


def run():
    models = examples()
    design = np.rint(4 * np.sin(K @ S.T / 2)**2).astype(int)
    assert np.array_equal(design[:6], 2 * (RAYS[:6] @ S.T)**2)
    assert np.linalg.matrix_rank(design[:6]) == 6
    assert np.linalg.matrix_rank(design) == 7
    assert np.array_equal(design @ PARITY, [0]*6 + [-4])
    print("design ranks 6, 7   alternating response", (design @ PARITY).tolist())
    check_physical_block(models["hidden"])
    print(f"geometric continuation {R:.2f}, cap per wait {CAP}")
    print("model      ray       X             Y          variance      capped score")
    errors = []
    bound = (6 + 2*R/(1+R)) * R**CAP
    for name, a in models.items():
        assert np.linalg.eigvalsh(a).min() > 0
        assert 4 * np.linalg.eigvalsh(a)[:, -1].sum() < pi**2
        for i, k in enumerate(K):
            x, y, var = bell(a, k)
            xc, yc, vc = capped(a, k)
            assert abs(x - xc) <= 2*R**CAP + 1e-13
            assert abs(y - yc) <= 4*R**CAP + 1e-13
            assert abs(var - vc) <= bound + 1e-13
            errors.append(abs(var - vc))
            split = (name == "hidden" and i == 6) or (name == "split" and i in (0,3,4,6))
            assert bool(var > 1e-12) == split
            if split:
                assert vc > bound
            if i in (0, 6):
                print(f"{name:8s}   {i+1}   {x: .9f}  {y: .9f}   {var:.9f}   {vc: .9f}")
    print(f"all 21 cells verified, largest score bias {max(errors):.3e}, bound {bound:.3e}")
    g = 5/36 * (np.eye(3) + np.ones((3, 3)))
    for q in RAYS:
        assert np.allclose(acoustic(models["hidden"], q), (q @ g @ q) * np.eye(2))
    print("metric G = (5/36) (I + 11^T)")
    print("hidden, p=(pi/2)(1,1,1), tau=1, side=4m^2")
    print(" m     trace error      error bound")
    p = K[6]
    a = models["hidden"]
    target = cos(sqrt(p @ g @ p))
    for m in (2, 4, 8, 16, 32, 64):
        assert np.allclose(p/m, 2*pi*np.full(3, m)/(4*m*m))
        omega = np.sqrt(np.linalg.eigvalsh(symbol(a, p/m)))
        error = abs(np.cos(m*omega).mean() - target)
        bound = np.dot(np.linalg.eigvalsh(a)[:, -1], (S @ p)**4)/(24*m*m)
        assert error < bound
        print(f"{m:2d}     {error:.7f}       {bound:.7f}")
    slow, fast = np.sqrt(np.linalg.eigvalsh(acoustic(models["split"], E[0])))
    rect = (slow-fast) * (2*slow) * (2*fast) * (fast-slow)
    assert rect < 0
    print(f"split along first label, speeds {slow:.8f}, {fast:.8f}, rectangle {rect:.9f}")


if __name__ == "__main__":
    run()
