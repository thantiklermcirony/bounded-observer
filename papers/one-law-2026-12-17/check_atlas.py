"""Checks for CAUSAL_ATLAS.md. Run: python check_atlas.py (needs numpy)."""
import numpy as np

rng = np.random.default_rng(5)
I = np.eye(2); X = np.array([[0.0, 1], [1, 0]]); Y = np.array([[0, -1j], [1j, 0]]); Z = np.diag([1.0, -1])


def report(name, ok, detail):
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")
    assert ok, name


def keep(rho, ks, n):
    """Reduced state of qubits ks (in increasing order) out of n."""
    T = rho.reshape([2] * 2 * n); left = n
    for q in reversed(range(n)):
        if q not in ks:
            T = np.trace(T, axis1=q, axis2=left + q); left -= 1
    return T.reshape(2 ** len(ks), -1)


def embed(op, i, j):
    """Two-qubit operator on qubits i<j of three."""
    k = ({0, 1, 2} - {i, j}).pop()
    T = np.kron(op, I).reshape([2] * 6)                       # order i, j, k
    at = {i: 0, j: 1, k: 2}; ax = [at[q] for q in range(3)]
    return T.transpose(ax + [3 + a for a in ax]).reshape(8, 8)


v = np.array([1, 0, 0, 1]) / np.sqrt(2); B = np.outer(v, v)

# 1. The merge test: bets promised by the separate charts against the most any merged chart can pay.
chain = np.linalg.eigvalsh(embed(B, 0, 1) + embed(B, 1, 2)).max()
ring = np.linalg.eigvalsh(embed(B, 0, 1) + embed(B, 1, 2) + embed(B, 0, 2)).max()
report("merge test rejects monogamy violations", abs(chain - 1.5) < 1e-12 and ring < 3 - 0.5,
       f"chain promises 2, can pay {chain:.2f}; ring promises 3, can pay {ring:.2f}")

# 2. The test is exact here: states with fidelity 3/4 on both links do merge.
e, w = np.linalg.eigh(embed(B, 0, 1) + embed(B, 1, 2)); top = w[:, e > 1.5 - 1e-9]; sig = top @ top.conj().T / top.shape[1]
iso = 0.75 * B + 0.25 * (np.eye(4) - B) / 3
report("merge test is met exactly at its limit", max(np.abs(keep(sig, k, 3) - iso).max() for k in ((0, 1), (1, 2))) < 1e-12,
       "two links of fidelity 0.75 share one merged state")

# 3. Classical charts in an open chain always merge; quantum ones need not.
bad = 0
for _ in range(200):
    p = rng.dirichlet(np.ones(8)).reshape(2, 2, 2); q = rng.dirichlet(np.ones(4)).reshape(2, 2)
    ab = p.sum(2); bc = q * (ab.sum(0) / q.sum(1))[:, None]
    j = ab[:, :, None] * bc[None] / ab.sum(0)[None, :, None]
    bad = max(bad, np.abs(j.sum(2) - ab).max(), np.abs(j.sum(0) - bc).max())
agree = np.abs(keep(B, (1,), 2) - keep(B, (0,), 2)).max()
report("open chains: classical always merge, quantum need not", bad < 1e-12 and agree < 1e-12 and chain < 2,
       "two Bell pairs agree on their shared record yet cannot merge")

# 4. Same pairs, different whole.
vals, pairs = [], []
for s in (1, -1):
    g = np.zeros(8); g[0] = 1; g[7] = s; r = np.outer(g, g) / 2
    vals.append(np.trace(r @ np.kron(X, np.kron(X, X)))); pairs.append([keep(r, k, 3) for k in ((0, 1), (1, 2), (0, 2))])
report("pairs leave the triple open", np.allclose(pairs[0], pairs[1]) and np.allclose(vals, [1, -1]), f"XXX = {vals[0]:+.0f} or {vals[1]:+.0f}")

# 5. Signalling is not transitive, and pairs can signal when singles cannot.
deph = lambda r, P: (r + P @ r @ P) / 2
a, b = (I + Z) / 2, (I - Z) / 2
UV = np.abs(deph(a, Z) - deph(b, Z)).max(); VW = np.abs(deph((I + X) / 2, X) - deph((I - X) / 2, X)).max()
UW = np.abs(deph(deph(a, Z), X) - deph(deph(b, Z), X)).max()
out = lambda p, q: np.array([p[0] * q[0] + p[1] * q[1], p[0] * q[1] + p[1] * q[0]])
u, z, o = np.array([.5, .5]), np.array([1., 0]), np.array([0., 1])
alone = max(np.abs(out(z, u) - out(o, u)).max(), np.abs(out(u, z) - out(u, o)).max())
both = np.abs(out(z, z) - out(z, o)).max()
report("pairwise signalling is not a causal order", UV > .9 and VW > .4 and UW < 1e-12 and alone < 1e-12 and both > .9,
       f"U to V {UV:.1f}, V to W {VW:.1f}, U to W {UW:.1f}; parity: singles {alone:.1f}, pair {both:.1f}")


# 6. Reversible CPTP arrows can never compose to a Moebius loop.
def bloch(f):
    s = (X.astype(complex), Y, Z.astype(complex))
    return np.array([[np.trace(p @ f(q)).real / 2 for q in s] for p in s])


def unitary():
    q, r = np.linalg.qr(rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)))
    return q * (np.diag(r) / abs(np.diag(r)))


dets = []
for _ in range(50):
    U, V, W = unitary(), unitary(), unitary()
    dets.append(np.linalg.det(bloch(lambda r: W @ V @ U @ r @ U.conj().T @ V.conj().T @ W.conj().T)))
choi = np.linalg.eigvalsh(B.reshape(2, 2, 2, 2).transpose(0, 3, 2, 1).reshape(4, 4)).min()
dt = np.linalg.det(bloch(lambda r: r.T))
report("CPTP arrows forbid Moebius loops", min(dets) > 1 - 1e-9 and abs(dt + 1) < 1e-12 and abs(choi + .5) < 1e-12,
       f"orientation +1 round every unitary loop, {dt:+.0f} for a swap of i; its Choi value {choi:.1f}")

# 7. Friend's record: opened it matches; undone it is gone, and no later chart holds both.
CN = np.array([[1, 0, 0, 0], [0, 1, 0, 0], [0, 0, 0, 1], [0, 0, 1, 0.]])
psi = CN @ np.kron([1, 1], [1, 0]) / np.sqrt(2)
match = psi[0] ** 2 + psi[3] ** 2; back = CN.T @ psi; blank = back[0] ** 2 + back[2] ** 2
plus = (np.kron([1, 1], [1, 0]) / np.sqrt(2)) @ back
report("Friend's record", abs(match - 1) < 1e-12 and abs(blank - 1) < 1e-12 and abs(plus - 1) < 1e-12, "opened: agrees always; undone: memory blank, interference returns")

# 8. Growing charts: the normalized trace agrees at every size, and weights fill in the unit interval.
M = rng.normal(size=(2, 2)); t = [np.trace(np.kron(M, np.eye(2 ** k))) / 2 ** (k + 1) for k in range(6)]
gap = [1 / 2 ** k for k in range(1, 7)]
report("growing charts share one trace", np.ptp(t) < 1e-12, f"smallest record weight falls {gap[0]} to {gap[-1]}")
