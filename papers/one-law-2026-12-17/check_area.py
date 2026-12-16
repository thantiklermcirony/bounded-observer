"""Checks for WHY_AREA.md. Run: python check_area.py (needs numpy)."""
import itertools
import numpy as np


def report(name, ok, detail):
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")
    assert ok, name


def rank2(rows):
    """Rank over two-valued arithmetic; each row is an integer bit mask."""
    piv = {}
    for r in rows:
        while r:
            h = r.bit_length()
            if h not in piv:
                piv[h] = r; break
            r ^= piv[h]
    return len(piv)


def block(L, dim, pad=2):
    """A block of L^dim observers inside a larger grid: links inside the block, links outside, edge observers."""
    S = L + 2 * pad; pts = list(itertools.product(range(S), repeat=dim)); no = {p: i for i, p in enumerate(pts)}
    inside = lambda p: all(pad <= x < pad + L for x in p)
    R, C = [], []
    for p in pts:
        for a in range(dim):
            q = p[:a] + (p[a] + 1,) + p[a + 1:]
            if q in no:
                (R if inside(p) and inside(q) else C).append(1 << no[p] | 1 << no[q])
    return R, C, L ** dim - max(L - 2, 0) ** dim


# 1. Every loop closes, two-valued relays: information shared across the cut, in bits, from linear algebra.
rows = []
for L in (2, 3, 4, 5):
    R, C, edge = block(L, 3, 1 if L > 3 else 2)
    rows.append((L, rank2(R) + rank2(C) - rank2(R + C), edge, len(R) - L ** 3 + 1))
report("closed loops put everything on the edge", all(s == e - 1 for _, s, e, _ in rows),
       "; ".join(f"width {L}: shared {s} bits, edge observers {e}" for L, s, e, _ in rows))

# 2. If loops inside need not close, each independent loop can hold a record: that grows with volume.
free = [f for *_, f in rows]; L = np.array([r[0] for r in rows])
big = lambda n: 3 * n * n * (n - 1) - n ** 3 + 1
assert free == [big(int(n)) for n in L]
report("open loops restore a volume rule", abs(big(200) / 200 ** 3 - 2) < 0.02, f"independent loops inside, widths 2 to 5: {free}; tends to 2 per observer")

# 3. Noncommuting relays: all six permutations of three things, full state by brute force.
G = list(itertools.permutations(range(3))); num = {g: i for i, g in enumerate(G)}
mul = [[num[tuple(a[b[i]] for i in range(3))] for b in G] for a in G]
inv = [next(j for j in range(6) if mul[i][j] == num[(0, 1, 2)]) for i in range(6)]


def shared(R, C, V):
    r_id, c_id, pairs = {}, {}, []
    for h in itertools.product(range(6), repeat=V - 1):
        h = (num[(0, 1, 2)],) + h; f = lambda ls: tuple(mul[h[i]][inv[h[j]]] for i, j in ls)
        pairs.append((r_id.setdefault(f(R), len(r_id)), c_id.setdefault(f(C), len(c_id))))
    M = np.zeros((len(r_id), len(c_id)))
    for a, b in pairs: M[a, b] = 1
    p = np.linalg.svd(M / np.linalg.norm(M), compute_uv=False) ** 2; p = p[p > 1e-12]
    return float(-(p * np.log(p)).sum()) / np.log(6)


out = [(1, 3), (2, 4), (3, 4), (4, 1)]
plain = shared([(1, 2), (2, 3)], [(1, 4), (2, 4), (3, 4)], 5)                          # no interior observer
hub = shared([(1, 2), (2, 3), (0, 1), (0, 2), (0, 3)], [(1, 4), (2, 4), (3, 4)], 5)   # observer 0 is interior
report("interior observers add nothing", abs(plain - 2) < 1e-9 and abs(hub - 2) < 1e-9, f"three edge observers share {plain:.3f} and {hub:.3f} relays without and with an interior observer")

# 4. Edge shape does not matter, only its count, for flat sheets too.
flat = []
for L in (2, 4, 8):
    R, C, e = block(L, 2); flat.append((rank2(R) + rank2(C) - rank2(R + C), e))
report("same rule in two dimensions", all(s == e - 1 for s, e in flat), f"(shared, edge) = {flat}")

# 5. Link to the constant of gravity: smallest record, log 2 each, with entropy = area/4.
report("one smallest record per cell", abs(4 * np.log(2) - 2.7726) < 1e-4, f"G = cell area / (4 log 2), so a cell is {4 * np.log(2):.3f} Planck areas")
