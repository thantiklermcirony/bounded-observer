"""Numerical checks for COMPLETION.md. These supplement the proofs; they do not replace them.

Run: python check_completion.py   (needs numpy and scipy)
"""
import numpy as np
from scipy.linalg import expm, logm

rng = np.random.default_rng(20261215)
I2 = np.eye(2)
X = np.array([[0, 1], [1, 0]], complex)
Y = np.array([[0, -1j], [1j, 0]])
Z = np.diag([1, -1]).astype(complex)


def report(name, ok, detail):
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")
    assert ok, name


def kron(*ms):
    out = np.eye(1)
    for m in ms:
        out = np.kron(out, m)
    return out


def rand_herm(d):
    a = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))
    h = (a + a.conj().T) / 2
    return h - np.trace(h) / d * np.eye(d)


def basis(d):
    """Orthonormal Hermitian basis, identity first."""
    b = [np.eye(d, dtype=complex) / np.sqrt(d)]
    for j in range(d):
        for k in range(j + 1, d):
            m = np.zeros((d, d), complex); m[j, k] = m[k, j] = 1 / np.sqrt(2); b.append(m)
            m = np.zeros((d, d), complex); m[j, k] = -1j / np.sqrt(2); m[k, j] = 1j / np.sqrt(2); b.append(m)
    for l in range(1, d):
        v = np.array([1.0] * l + [-l] + [0.0] * (d - l - 1))
        b.append(np.diag(v / np.linalg.norm(v)).astype(complex))
    return b


def superop(f, d):
    b = basis(d)
    return np.array([[np.trace(p.conj().T @ f(q)).real for q in b] for p in b])


def gksl(h, jumps):
    def f(r):
        out = -1j * (h @ r - r @ h)
        for k in jumps:
            g = k.conj().T @ k
            out = out + k @ r @ k.conj().T - (g @ r + r @ g) / 2
        return out
    return f


# Theorem 1: rotation-covariant three-spin models, exchange ratio r free.
def exchange(a, b):
    out = 0
    for s in (X, Y, Z):
        ops = [I2, I2, I2]; ops[a] = s / 2; ops[b] = s / 2
        out = out + kron(*ops)
    return out


spin = [sum(kron(*[s / 2 if j == k else I2 for j in range(3)]) for k in range(3)) for s in (X, Y, Z)]
ratios, worst, cov = [], 0, 0
for r in (0.0, 0.25, 0.5, 1.0):
    H = exchange(0, 1) + r * exchange(1, 2)
    cov = max(cov, max(np.abs(H @ s - s @ H).max() for s in spin))
    e = np.linalg.eigvalsh(H)
    D = np.sqrt(1 - r + r * r)
    expect = np.sort([-(1 + r) / 4 - D / 2] * 2 + [-(1 + r) / 4 + D / 2] * 2 + [(1 + r) / 4] * 4)
    worst = max(worst, np.abs(e - expect).max())
    ratios.append(2 * D / (1 + r + D))
report("T1 covariance and spectrum", worst < 1e-12 and cov < 1e-12, f"error {max(worst, cov):.1e}")
report("T1 gap ratio is not constant", np.ptp(ratios) > 0.1, np.round(ratios, 4).tolist())

# Theorem 2a: one-time channel data recover H when (largest gap) * tau < pi.
err = 0
for d in (2, 3, 4):
    H = rand_herm(d)
    tau = 0.9 * np.pi / np.ptp(np.linalg.eigvalsh(H))
    U = expm(-1j * H * tau)
    L = logm(superop(lambda r: U @ r @ U.conj().T, d)) / tau
    err = max(err, np.abs(L - superop(gksl(H, []), d)).max())
report("T2 closed: generator recovered from one channel", err < 1e-8, f"error {err:.1e}")

# Theorem 2b: the same for open Markov dynamics.
err = 0
for d in (2, 3):
    H = rand_herm(d)
    jumps = [0.4 * (rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d))) for _ in range(3)]
    G = superop(gksl(H, jumps), d)
    tau = 0.9 * np.pi / max(np.abs(np.linalg.eigvals(G).imag).max(), 1.0)
    err = max(err, np.abs(logm(expm(G * tau)) / tau - G).max())
report("T2 open: generator recovered from one channel", err < 1e-7, f"error {err:.1e}")

# Theorem 2c: parameter counts by rank.
for d in (2, 3):
    b = basis(d)
    closed = np.array([superop(gksl(h, []), d).ravel() for h in b[1:]])
    rows = list(closed)
    for i in range(1, d * d):
        for j in range(1, d * d):
            for c in (1, 1j):
                def f(r, i=i, j=j, c=c):
                    out = 0
                    for p, q, w in ((b[i], b[j], c), (b[j], b[i], np.conj(c))):
                        out = out + w * (p @ r @ q - (q @ p @ r + r @ q @ p) / 2)
                    return out
                rows.append(superop(f, d).ravel())
    rc, ro = np.linalg.matrix_rank(closed, tol=1e-9), np.linalg.matrix_rank(np.array(rows), tol=1e-9)
    report(f"T2 counts d={d}", rc == d * d - 1 and ro == d**4 - d**2, f"closed {rc}, open {ro}")

# Theorem 3: adaptive use for total time T cannot separate H, H' beyond T * ||H - H'||.
worst = 0
for _ in range(300):
    d, steps = 3, 6
    H = rand_herm(d); dH = rand_herm(d); dH *= 0.01 / np.linalg.norm(dH, 2)
    t = rng.uniform(0, 1, steps)
    A = B = np.eye(2 * d)[:, 0].astype(complex)
    for s in t:
        C = expm(-1j * rand_herm(2 * d))
        A = C @ np.kron(expm(-1j * H * s), I2) @ A
        B = C @ np.kron(expm(-1j * (H + dH) * s), I2) @ B
    dist = np.sqrt(max(0, 1 - abs(np.vdot(A, B)) ** 2))
    worst = max(worst, dist / (t.sum() * np.linalg.norm(dH, 2)))
report("T3 distinguishability bound", worst <= 1, f"largest distance / bound = {worst:.3f}")

# Section 5: the front-page loss conditions against the library's own formulas.
a, b = 0.6, 0.7
add = np.arctanh((a + b) / (1 + a * b)) - np.arctanh(a) - np.arctanh(b)
report("S5 collinear filters add in rapidity", abs(add) < 1e-12, f"defect {add:.1e}")
f, g = (lambda x: np.tan(np.pi * x / 2)), (lambda y: 2 / np.pi * np.arctan(y))
op = lambda x, y: g(f(x) + f(y))
assoc = op(op(a, b), 0.3) - op(a, op(b, 0.3))
report("S5 another bounded associative law", abs(assoc) < 1e-12 and abs(op(a, b) - (a + b) / (1 + a * b)) > 0.01,
       f"{op(a, b):.4f} versus tanh law {(a + b) / (1 + a * b):.4f}; order defect {op(a, b) - op(b, a):.1e}")
p0, gc = 0.3, 1.0
sm = np.array([[0, 1], [0, 0]], complex)
Hx = gc * (np.kron(sm, sm.conj().T) + np.kron(sm.conj().T, sm))
U = expm(-1j * Hx * np.pi / (2 * gc))
out = U @ np.kron(np.diag([1 - p0, p0]), np.diag([1, 0])) @ U.conj().T
red = np.einsum("ikjk->ij", out.reshape(2, 2, 2, 2))
report("S5 full-rank state reaches purity at t = pi/2g", abs(np.trace(red @ red).real - 1) < 1e-12,
       f"purity {np.trace(red @ red).real:.12f}")
P = np.diag([1, 0]); rho = np.diag([0.7, 0.3]); post = P @ rho @ P / np.trace(P @ rho)
report("S5 one selective reading gives certainty", np.allclose(post, P), "post-reading state is pure")
