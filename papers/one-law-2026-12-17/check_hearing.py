"""Checks for WHY_SPACE.md. Run: python check_hearing.py (needs numpy)."""
import itertools
import numpy as np

rng = np.random.default_rng(9)
I, X, Z = np.eye(2), np.array([[0.0, 1], [1, 0]]), np.diag([1.0, -1])


def report(name, ok, detail):
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")
    assert ok, name


def entropy(rho):
    w = np.linalg.eigvalsh(rho); w = w[w > 1e-14]
    return float(-(w * np.log2(w)).sum())


def on(n, ops):
    out = np.eye(1)
    for k in range(n):
        out = np.kron(out, ops.get(k, I))
    return out


# 1. A quantum record of capacity n cannot hear many independent one-bit sources well.
worst, biggest = 0, 0
for n in (2, 3, 4):
    for _ in range(60):
        N = 5
        states = {}
        for s in itertools.product((0, 1), repeat=N):
            g = rng.normal(size=(n, 1)) + 1j * rng.normal(size=(n, 1))
            states[s] = g @ g.conj().T / np.linalg.norm(g) ** 2
        S = entropy(sum(states.values()) / 2 ** N)
        total = sum(S - sum(entropy(sum(v for s, v in states.items() if s[j] == b) / 2 ** (N - 1)) for b in (0, 1)) / 2
                    for j in range(N))
        worst = max(worst, total / np.log2(n))
# Saturating case: a capacity-4 record that stores two of the sources exactly.
exact = {s: np.diag(np.eye(4)[2 * s[0] + s[1]]) for s in itertools.product((0, 1), repeat=5)}
S = entropy(sum(exact.values()) / 32)
biggest = sum(S - sum(entropy(sum(v for s, v in exact.items() if s[j] == b) / 16) for b in (0, 1)) / 2 for j in range(5))
report("bounded hearing", worst <= 1 and abs(biggest - 2) < 1e-12,
       f"random records use up to {worst:.2f} of capacity; best record hears {biggest:.0f} bits with capacity 4")

# 2. Limited hearing forces far-away records to exist, even if neighbours are reshuffled every step.
N, k, ok, reach = 5000, 3, True, []
heard = {0}
for r in range(1, 8):
    heard |= {int(j) for i in heard for j in rng.choice(N, k, replace=False)}
    reach.append(len(heard)); ok &= len(heard) <= (k + 1) ** r
report("far-away records exist", ok and reach[4] < N / 2, f"reached after 1..7 relays: {reach} of {N}")


# 3. Lifetimes. Same total strength per site: a local chain against a law drawn at random.
def lifetime(H, R):
    e, v = np.linalg.eigh(H)
    M = np.abs(v.conj().T @ R @ v) ** 2 / len(e)
    w = e[:, None] - e[None, :]
    gamma = np.sqrt((M * w ** 2).sum())
    for t in np.arange(0, 6, 0.01):
        c = (M * np.cos(w * t)).sum()
        assert c >= 1 - gamma ** 2 * t ** 2 / 2 - 1e-9
        if c < 0.5:
            return t
    return np.inf


rows = []
for n in (4, 6, 8):
    R = on(n, {n // 2: Z})
    d = 2 ** n
    G = rng.normal(size=(d, d)) + 1j * rng.normal(size=(d, d)); G = (G + G.conj().T) / 2
    L = sum(on(n, {i: Z, i + 1: Z}) for i in range(n - 1)) + sum(1.05 * on(n, {i: X}) + 0.5 * on(n, {i: Z}) for i in range(n))
    scale = lambda H: H * np.sqrt(n * d / np.trace(H @ H).real)
    rows.append((n, lifetime(scale(L), R), lifetime(scale(G), R)))
report("records under a random law fade faster as the whole grows",
       rows[0][2] > rows[1][2] > rows[2][2] and rows[2][1] > 0.8 * rows[0][1],
       "; ".join(f"{n} sites: local {a:.2f}, random {b:.2f}" for n, a, b in rows))
report("random-law lifetime scales as 1/sqrt(size)", abs(rows[2][2] / rows[0][2] - np.sqrt(0.5)) < 0.06,
       f"ratio {rows[2][2] / rows[0][2]:.3f}, expected {np.sqrt(0.5):.3f}")

# 4. Counterexample: everything linked to everything, records perfect, but nothing is heard.
n = 6
H = sum(on(n, {i: Z, j: Z}) for i in range(n) for j in range(i))
stuck = max(np.abs(H @ on(n, {i: Z}) - on(n, {i: Z}) @ H).max() for i in range(n))
live = min(np.abs(H @ on(n, {i: X}) - on(n, {i: X}) @ H).max() for i in range(n))
report("all-to-all law with perfect deaf records", stuck == 0 and live > 1, f"change of Z records {stuck:.0f}")

# 5. Limited hearing does not force ordinary space: a tree obeys the same limit.
ball_tree = [1 + sum(3 * 2 ** (s - 1) for s in range(1, r + 1)) for r in (2, 4, 8)]
ball_flat = [2 * r * r + 2 * r + 1 for r in (2, 4, 8)]
report("tree and flat grid both allowed", ball_tree[2] > 5 * ball_flat[2], f"within 2, 4, 8 links: tree {ball_tree}, grid {ball_flat}")
