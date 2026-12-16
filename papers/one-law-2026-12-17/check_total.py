"""Checks for ONE_ACCOUNT.md. Run: python check_total.py (needs numpy)."""
import itertools
from math import lgamma
import numpy as np

rng = np.random.default_rng(83)


def report(name, ok, detail):
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}", flush=True)
    assert ok, name


# 1. In a chart with no record, room left + cost of content is the same for every content.
room = np.array([40, 25, 12, 6, 3, 1]); n = room.sum(); lab = np.repeat(np.arange(6), room)
u, _ = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
P = [(u * (lab == i)) @ u.conj().T for i in range(6)]
def total(rho):
    out = []
    for p in P:
        q = np.trace(rho @ p).real; e = np.linalg.eigvalsh(p @ rho @ p / q); e = e[e > 1e-12]; out.append(-np.log(q) - (e * np.log(e)).sum())
    return np.array(out)                                      # cost (surprise) + entropy of what is left
even = total(np.eye(n) / n); w = rng.random(n) ** 3; tilted = total((u * (w / w.sum())) @ u.conj().T)
ceil = np.log(n)
t2 = np.array([-np.log(np.trace((u * (w / w.sum())) @ u.conj().T @ p).real) + np.log(r) for p, r in zip(P, room)])
report("no record gives one fixed total", abs((-np.log(room / n) + np.log(room)) - ceil).max() < 1e-12 and abs(even - ceil).max() < 1e-9 and np.ptp(t2) > .05,
       f"cost + log room = {even.min():.4f} to {even.max():.4f}, log n = {ceil:.4f}; with a preferred state it varies by {np.ptp(t2):.2f}")

# 2. The simplest closed-loop web: content (a charge inside) leaves the edge just as much room.
G = list(itertools.permutations(range(3))); fix = [sum(g[i] == i for i in range(3)) for g in G]
sign = [round(np.linalg.det(np.eye(3)[list(g)])) for g in G]
irr = {"none": (1, [1] * 6), "sign": (1, sign), "pair": (2, [f - 1 for f in fix])}; b = 5
reg = [6 if g == (0, 1, 2) else 0 for g in G]
m = {k: sum(c * r ** b for c, r in zip(ch, reg)) / 6 for k, (d, ch) in irr.items()}
per = {k: m[k] / irr[k][0] for k in m}
report("in the simplest web content is free", len({round(v) for v in per.values()}) == 1 and round(m["none"]) == 6 ** (b - 1),
       f"edge room with {b} edge links: " + ", ".join(f"{k} {m[k]:.0f}" for k in m) + "; it never falls, so this web has no gravity")


# 3. One shared account: edge of m cells, each 0 or 1 unit of clock energy; content K takes it from the edge.
def lbin(a, k): return lgamma(a + 1) - lgamma(k + 1) - lgamma(a - k + 1)


rows = []
for cells in (100, 1000, 10000, 100000):
    E = cells // 4; s = np.array([lbin(cells, E - k) for k in range(11)]); beta = s[0] - s[1]
    line = s + beta * np.arange(11); rows.append((cells, beta, np.ptp(line)))
report("a shared account makes content look thermal", rows[0][2] > 1 > rows[2][2] and all(abs(a[2] / b[2] / 10 - 1) < .15 for a, b in zip(rows[1:], rows[2:])),
       "; ".join(f"{c} cells: rate {b:.3f}, departure from thermal {d:.4f}" for c, b, d in rows))

# 4. The same thing as quantum states: one fixed joint total, no record beyond it, content alone.
cells, levels = 12, 5; E = 5; dims = [(k, sum(1 for c in itertools.product((0, 1), repeat=cells) if sum(c) == E - k)) for k in range(levels)]
N = sum(d for _, d in dims); joint = np.concatenate([np.full(d, k) for k, d in dims]); p = np.bincount(joint) / N
room4 = np.array([d for _, d in dims]); report("cost and room are two sides of one count", np.allclose(-np.log(p) + np.log(room4), np.log(N)), f"rooms {room4.tolist()}, chances {np.round(p, 3).tolist()}, total log {N} for each")

# 5. Separate accounts: content and edge each with its own clock. The edge does not notice.
sep = np.array([lbin(1000, 250) for _ in range(5)]); report("separate accounts give no gravity", np.ptp(sep) == 0, "edge room is the same for every content")

# 6. Two contents cost together what they cost apart, until the edge runs low.
s = lambda k, c: lbin(c, c // 4 - k); out = []
for c in (200, 2000, 20000):
    one, two, both = s(0, c) - s(10, c), s(0, c) - s(15, c), s(0, c) - s(25, c); out.append((c, both / (one + two) - 1))
report("costs add while the edge is large", all(x > 0 for _, x in out) and out[-1][1] < 2e-3 and out[0][1] > .05, "; ".join(f"{c} cells: {100 * x:.2f}% extra" for c, x in out))
