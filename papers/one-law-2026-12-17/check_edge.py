"""Checks for AREA_WITH_ECHOES.md. Run: python check_edge.py (needs numpy)."""
import itertools
import numpy as np


def report(name, ok, detail):
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}", flush=True)
    assert ok, name


# A small noncommuting stand-in: six permutations. K = {1, swap} are the "turns"; the rest change "speed".
G = list(itertools.permutations(range(3))); num = {g: i for i, g in enumerate(G)}; one = num[(0, 1, 2)]
mul = np.array([[num[tuple(a[b[i]] for i in range(3))] for b in G] for a in G])
inv = [next(j for j in range(6) if mul[i][j] == one) for i in range(6)]
K = [one, num[(1, 0, 2)]]
chi = [sum(g[i] == i for i in range(3)) for g in G]           # a loop value: 3 when the loop closes
weight = lambda w: [1.0 if g in K else w for g in range(6)]   # an echo sees only "at rest" or "moving"
ent = lambda p: float(-(p[p > 1e-14] * np.log(p[p > 1e-14])).sum())


def schmidt(M): return ent(np.linalg.svd(M / np.linalg.norm(M), compute_uv=False) ** 2)


# 1. Relabelling turns only cannot connect all closed arrangements: speeds are facts.
arr = {(a, b) for a in range(6) for b in range(6)}; orbits = 0      # relays of three observers, loops closed, observer 0 as base
while arr:
    s = [arr.pop()]; orbits += 1
    while s:
        a, b = s.pop()                                        # a = h1 h0^-1, b = h2 h0^-1
        for k0, k1, k2 in itertools.product(K, repeat=3):
            q = (mul[mul[k1][a]][inv[k0]], mul[mul[k2][b]][inv[k0]])
            if q in arr: arr.remove(q); s.append(q)
report("the old proof breaks", orbits > 1, f"relabelling turns leaves {orbits} separate classes of closed webs, where the old proof needs 1")


# 2. Closed loops with echo weights: shared entropy is exactly the entropy of the edge.
def closed(R, C, V, w, edge):
    W = weight(w); rid, cid, rows, pe = {}, {}, [], {}
    for h in itertools.product(range(6), repeat=V - 1):
        h = (one,) + h; rel = lambda i, j: mul[h[i]][inv[h[j]]]
        amp = np.sqrt(np.prod([W[rel(i, j)] for i, j in R + C])); e = tuple(rel(i, edge[0]) for i in edge[1:])
        rows.append((rid.setdefault(tuple(rel(*l) for l in R), len(rid)), cid.setdefault(tuple(rel(*l) for l in C), len(cid)), amp)); pe[e] = pe.get(e, 0) + amp ** 2
    M = np.zeros((len(rid), len(cid)))
    for a, b, x in rows: M[a, b] = x
    p = np.array(list(pe.values())); p /= p.sum(); sp = {}
    for (e, _), q in zip(pe.items(), p): key = tuple(min(mul[k][x] for k in K) for x in e); sp[key] = sp.get(key, 0) + q
    return schmidt(M), ent(p), (len(edge) - 1) * np.log(2) + ent(np.array(list(sp.values())))


R, C = [(0, 1), (0, 2), (0, 3), (1, 2), (2, 3)], [(1, 4), (2, 4), (3, 4)]
res = [(w,) + closed(R, C, 5, w, (1, 2, 3)) for w in (1.0, .3, .02)]
report("shared information sits on the edge", all(abs(s - h) < 1e-9 and abs(s - t) < 1e-9 for _, s, h, t in res) and abs(res[0][1] - 2 * np.log(6)) < 1e-9,
       "; ".join(f"weight of motion {w}: shared {s:.4f}, turns + speeds of edge {t:.4f}" for w, s, h, t in res) + "; old rule 2 log 6 = 3.5835 returns when motion costs nothing")


# 3. Slightly open loops: each loop that straddles the cut adds at most log(number of relay values).
def opened(beta, w):
    """R = links 01, 02, 12; C = links 13, 23. Loops 012 (inside) and 123 (straddling) have weight exp(beta chi)."""
    W = np.sqrt(weight(w)); f = np.exp(beta * np.array(chi) / 2); M = np.zeros((216, 36))
    for a, b, c in itertools.product(range(6), repeat=3):     # a: 1->0, b: 0->2, c: 1->2
        inside = f[mul[mul[inv[c]][b]][a]] * W[a] * W[b] * W[c]
        for d, e in itertools.product(range(6), repeat=2):    # d: 2->3, e: 3->1
            M[a * 36 + b * 6 + c, d * 6 + e] = inside * f[mul[mul[e][d]][c]] * W[d] * W[e]
    return schmidt(M)


vals = [(b, opened(b, .3)) for b in (0., 1., 3., 12.)]
lim = closed([(0, 1), (0, 2), (1, 2)], [(1, 3), (2, 3)], 4, .3, (1, 2))[0]
report("slightly open loops keep the area bound", all(s <= np.log(6) + 1e-9 for _, s in vals) and abs(vals[-1][1] - lim) < 1e-3 and vals[0][1] < 1e-9,
       "one straddling loop, limit log 6 = 1.792: " + ", ".join(f"stiffness {b:g}: {s:.3f}" for b, s in vals) + f"; closed-loop value {lim:.3f}")


# 4. Speeds along one line, real numbers, 3D blocks: edge information per edge observer settles to a constant.
def cov(L, pad, T):
    S = L + 2 * pad; pts = list(itertools.product(range(S), repeat=3)); no = {p: i for i, p in enumerate(pts)}; Q = np.zeros((S ** 3,) * 2)
    for p in pts:
        for a in range(3):
            q = p[:a] + (p[a] + 1,) + p[a + 1:]
            if q in no: i, j = no[p], no[q]; Q[i, i] += T; Q[j, j] += T; Q[i, j] -= T; Q[j, i] -= T
    ins = [p for p in pts if all(pad <= x < pad + L for x in p)]; edge = [no[p] for p in ins if any(x in (pad, pad + L - 1) for x in p)]
    return Q, edge, [no[p] for p in ins if no[p] not in set(edge)]


def edge_info(L, T=10., cell=.01):
    Q, edge, _ = cov(L, 2, T); keep = [i for i in range(len(Q)) if i != edge[0]]   # speeds relative to one edge observer
    rest = [i for i in keep if i not in set(edge)]; e = edge[1:]
    P = Q[np.ix_(e, e)] - Q[np.ix_(e, rest)] @ np.linalg.solve(Q[np.ix_(rest, rest)], Q[np.ix_(rest, e)])
    return .5 * (len(e) * np.log(2 * np.pi * np.e / cell ** 2) - np.linalg.slogdet(P)[1]), len(edge), L ** 3


rows = [edge_info(L) for L in (2, 3, 4, 5, 6)]; per = [s / (b - 1) for s, b, _ in rows]; vol = [s / v for s, _, v in rows]
grew, byedge, byvol = rows[-1][0] / rows[1][0], (rows[-1][1] - 1) / (rows[1][1] - 1), rows[-1][2] / rows[1][2]
report("speeds obey an area rule", np.ptp(per) / per[-1] < .05 and abs(grew / byedge - 1) < .02 and byvol / grew > 1.3, f"from width 3 to 6 information grows {grew:.2f} times; edge count {byedge:.2f}, volume {byvol:.2f}; information per edge observer {np.round(per, 3).tolist()}; per observer inside {np.round(vol, 3).tolist()}, widths 2 to 6")

# 5. What breaks it: weights that tie the deep inside directly to the far outside.
Lk = []
for L in (3, 4, 5):
    Q, edge, deep = cov(L, 2, 10.); far = [i for i in range(len(Q)) if i not in set(edge) | set(deep)]
    def cond(Q):
        d, f = deep, far; D, F = Q[np.ix_(d, d)], Q[np.ix_(f, f)]; X = Q[np.ix_(d, f)]
        return .5 * (np.linalg.slogdet(D)[1] - np.linalg.slogdet(D - X @ np.linalg.solve(F, X.T))[1])
    a = cond(Q); Q2 = Q.copy()
    for i, j in zip(deep, far): Q2[i, i] += 10; Q2[j, j] += 10; Q2[i, j] -= 10; Q2[j, i] -= 10
    Lk.append((len(deep), a, cond(Q2)))
report("long-range weights break it", all(abs(a) < 1e-9 for _, a, _ in Lk) and Lk[-1][2] / Lk[0][2] > 10, "information shared past the edge: " + "; ".join(f"{d} deep observers: {a:.0e} local, {b:.2f} long-range" for d, a, b in Lk))


# 6. Real links: information per link is finite with a clock, endless without one.
def link(T, top, cell=1e-3):
    e = (np.arange(400000) + .5) / 400000 * top; lw = T * (e / np.tanh(e) - np.cosh(e)) + 2 * np.log(np.sinh(e)); lw -= lw.max()
    p = np.exp(lw); de = top / len(e); p /= p.sum() * de; m = p > 1e-300
    return float((p[m] * (np.log(4 * np.pi * np.sinh(e[m]) ** 2) - np.log(p[m]))).sum() * de - np.log(cell))


yes = [(T, link(T, 12), link(T, 24)) for T in (1, 10, 100)]; no = [link(0, t) for t in (6, 12, 24)]
report("clocks keep the edge finite", all(abs(a - b) < 1e-3 for _, a, b in yes) and no[2] - no[1] > 20, "speed information per link, fixed cell: " + "; ".join(f"{T} ticks {a:.2f}" for T, a, _ in yes) + f"; no clock {', '.join(f'{x:.1f}' for x in no)} for top rapidity 6, 12, 24")
