"""Checks for GEOMETRY_FROM_INSIDE.md. Run: python check_overlap.py (needs numpy, scipy)."""
import numpy as np
from scipy.linalg import expm

rng = np.random.default_rng(5)
I = np.eye(2)
PAULI = [np.array([[0, 1], [1, 0]], complex), np.array([[0, -1j], [1j, 0]]), np.diag([1, -1]).astype(complex)]
X, Y, Z = PAULI
comm = lambda a, b: a @ b - b @ a


def report(name, ok, detail):
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")
    assert ok, name


def on(n, ops):
    out = np.eye(1)
    for k in range(n):
        out = np.kron(out, ops.get(k, I))
    return out


def rand_unitary(d):
    q, r = np.linalg.qr(rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)))
    return q * (np.diag(r) / abs(np.diag(r)))


# 1. A symmetry of the state moves the chart: the state cannot say which division is the real one.
d = 8
V = rand_unitary(d)
p = np.sort(rng.random(d)); p /= p.sum()
worst, moved = 0, np.inf
for probs in (p, np.eye(d)[0]):                              # a generic mixed state and a pure state
    rho = V @ np.diag(probs) @ V.conj().T
    T = V @ np.diag(np.exp(2j * np.pi * rng.random(d))) @ V.conj().T
    worst = max(worst, np.abs(T @ rho @ T.conj().T - rho).max())
    B = [on(3, {0: s}) / np.sqrt(d) for s in [I] + PAULI]
    image = T @ on(3, {0: X}) @ T.conj().T
    inside = sum(np.trace(b.conj().T @ image) * b for b in B)
    moved = min(moved, np.linalg.norm(image - inside) / np.linalg.norm(image))
report("state fixed, chart moved", worst < 1e-12 and moved > 0.1, f"state change {worst:.1e}, chart moved by {moved:.2f}")

# 2. Law plus each observer's own chart gives the overlaps, with the arrangement hidden.
n, true = 6, {(0, 1), (1, 2), (3, 4), (4, 5), (0, 3), (1, 4), (2, 5)}       # a 2 x 3 grid
H = sum(rng.normal() * on(n, {k: s}) for k in range(n) for s in PAULI)
H = H + sum(rng.normal() * on(n, {i: s, j: t}) for i, j in true for s in PAULI for t in PAULI)
S = rand_unitary(2 ** n)
H = S @ H @ S.conj().T
charts = [[S @ on(n, {k: s}) @ S.conj().T for s in PAULI] for k in range(n)]
c = np.zeros((n, n))
for i in range(n):
    flows = [comm(H, a) for a in charts[i]]
    for j in range(n):
        if i != j:
            c[i, j] = max(np.abs(comm(f, b)).max() for f in flows for b in charts[j])
found = {(i, j) for i in range(n) for j in range(i + 1, n) if c[i, j] > 1e-9}
report("overlaps recovered from law", found == true, f"{len(found)} links, all correct; largest false signal "
       f"{max(c[i, j] for i in range(n) for j in range(i + 1, n) if (i, j) not in true):.0e}")
D = np.where(c > 1e-9, 1, np.inf); np.fill_diagonal(D, 0)
for k in range(n):
    D = np.minimum(D, D[:, [k]] + D[[k], :])
grid = np.array([[abs(i // 3 - j // 3) + abs(i % 3 - j % 3) for j in range(n)] for i in range(n)])
report("distances recovered", np.array_equal(D, grid), "shortest relays match the hidden grid")

# 3. A law drawn at random has no such geometry: every chart overlaps every other at once.
G = rng.normal(size=(64, 64)) + 1j * rng.normal(size=(64, 64)); G = G + G.conj().T
every = all(max(np.abs(comm(comm(G, a), b)).max() for a in charts[i] for b in charts[j]) > 1e-3
            for i in range(n) for j in range(n) if i != j)
report("generic law has no geometry", every, "all 15 pairs linked")

# 4. One law, different states, different overlaps. Sites: switch, A, B, C.
P0, P1 = (I + Z) / 2, (I - Z) / 2
H4 = on(4, {0: P0, 1: X, 2: X}) + on(4, {0: P1, 1: X, 3: X}) + 0.5 * on(4, {0: X})


def link(psi, j):
    q = comm(comm(H4, on(4, {1: Z})), on(4, {j: Z})) @ psi
    return float((q.conj() @ q).real)


up, plus = np.array([1, 0]), np.array([1, 1]) / np.sqrt(2)
psi = np.zeros(16, complex); psi[0] = 1
later = expm(-1j * np.pi * H4) @ psi
L0, L1 = (link(psi, 2), link(psi, 3)), (link(later, 2), link(later, 3))
report("overlap depends on state and changes", L0[1] < 1e-12 < L0[0] and L1[1] > 0.1,
       f"A-B, A-C links: start {L0[0]:.2f}, {L0[1]:.2f}; later {L1[0]:.2f}, {L1[1]:.2f}")

# 5. Two masses, each in two places: quantum overlap entangles them, a classical record of it cannot.
hbar, GN = 1.054571817e-34, 6.67430e-11
m, dist, dx, t = 1e-14, 450e-6, 250e-6, 2.5
pos1, pos2 = (-dx / 2, dx / 2), (dist - dx / 2, dist + dx / 2)
phase = np.array([[GN * m * m * t / (hbar * (b - a)) for b in pos2] for a in pos1])
amp = np.exp(1j * phase) / 2
conc = 2 * abs(np.linalg.det(amp))
rel = phase[0, 0] + phase[1, 1] - phase[0, 1] - phase[1, 0]
report("superposed overlap entangles", abs(conc - abs(np.sin(rel / 2))) < 1e-12 and conc > 0.1,
       f"relative phase {abs(rel):.3f} rad, concurrence {conc:.3f}")
mixed = np.zeros((4, 4), complex)
for a in range(2):                                           # branch of mass 1 copied into a classical record
    v = np.kron(np.eye(2)[a], amp[a]); mixed += np.outer(v, v.conj())
pt = mixed.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)
report("classical record does not", np.linalg.eigvalsh(pt).min() > -1e-12, "partial transpose stays positive")
