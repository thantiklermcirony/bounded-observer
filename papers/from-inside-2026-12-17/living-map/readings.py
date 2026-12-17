"""Many ways to read one web. Do they find more together than each alone? And is the symmetry real?

free      the springs alone, no direction chosen beforehand
globe     wrapped on a sphere. The law stands at the pole. How far a piece is from the law, in steps, pulls it down from the pole; each step gets as much sky as it has pieces
kinship   what a piece says pulls twice as hard as what its proof uses; and whoever is used together, or uses the same, pulls too
steps     steps along the links
levels    how alike two pieces are in their distance from the law
words     how far two statements speak of the same things
"""
import sys, glob, os, pickle, itertools
import numpy as np
from settle import *
from find_missing_lib import hops, auc

LAW = "InsideKernel.Reconstruction.Law"


def relax(Wt, D=10, steps=1500, seed=0, start=None, tol=3e-8):
    """Springs of any strength, all dots push. Goes on until nothing moves, and never uphill. Returns the places.
    (Until 17 December this took 260 steps in 6 directions without looking at the tension. It did not settle: see how_sure.py.)"""
    n = len(Wt); k = 1.0 / n; J = np.ones((n, n)) / n; inv = np.linalg.inv(lap(Wt) + J) - J; i, j = np.where(np.triu(Wt)); w = Wt[i, j]
    x = np.random.default_rng(seed).normal(size=(n, D)) if start is None else start; x = x - x.mean(0)
    tension = lambda s: .5 * (w * s[i, j]).sum() - .25 * k * np.log(s).sum()  # the diagonal of s is 1
    s = dist2(x); e = tension(s); eta = .5
    for it in range(steps):
        W = k / s; np.fill_diagonal(W, 0); way = inv @ (W.sum(1)[:, None] * x - W @ x) - x
        while True:
            y = x + eta * way; sy = dist2(y); ey = tension(sy)
            if ey <= e or eta < 1e-6: break
            eta *= .5
        done = e - ey < tol * abs(e); x, s, e = y, sy, ey; eta = min(1.9, eta * 1.2)
        if done and it > 50: break
    return x - x.mean(0)

def globe(Wt, H0=None, steps=300, seed=0, D=3, hold=.4):
    n = len(Wt); k = 1.0 / n; J = np.ones((n, n)) / n; inv = np.linalg.inv(lap(Wt) + J) - J; i, j = np.where(np.triu(Wt)); w = Wt[i, j]
    u = np.random.default_rng(seed).normal(size=(n, D)); u /= np.linalg.norm(u, axis=1)[:, None]; pole = np.eye(D)[-1]
    if H0 is not None:  # the polar angle that belongs to each step: shells of equal sky for equal numbers
        c = np.bincount(H0); cum = np.concatenate([[0], np.cumsum(c)]) / n; mid = (cum[:-1] + cum[1:]) / 2; aim = np.arccos(1 - 2 * mid)[H0]; aim[H0 == 0] = 0
    for it in range(steps):
        R = np.sqrt((n - 1) / 2 / (w * ((u[i] - u[j]) ** 2).sum(1)).sum()); x = R * u
        W = k / dist2(x); np.fill_diagonal(W, 0); y = inv @ (W.sum(1)[:, None] * x - W @ x)
        u = u + .5 * (y / R - u); u /= np.linalg.norm(u, axis=1)[:, None] + 1e-12
        if H0 is not None:
            th = np.arccos(np.clip(u @ pole, -1, 1)); side = u - np.cos(th)[:, None] * pole; side /= np.linalg.norm(side, axis=1)[:, None] + 1e-12
            th = th + hold * (aim - th); u = np.cos(th)[:, None] * pole + np.sin(th)[:, None] * side
    return u


def cosine(U):
    """U: who (row) has what (column); rare things count more."""
    idf = np.log(len(U) / (1 + U.sum(0))); V = U * np.maximum(idf, 0); m = np.linalg.norm(V, axis=1); m[m == 0] = 1; V = V / m[:, None]; return V @ V.T


class Web:
    def __init__(self, G, said, names):
        comp, und = body(G, names); self.nodes = comp[0]; self.A = table(comp[0], und); n = len(self.A); ix = self.ix = {a: i for i, a in enumerate(self.nodes)}
        self.U = np.zeros((n, n)); self.T = np.zeros((n, n))
        for a in self.nodes:
            for z in G[a]:
                if z in ix: self.U[ix[a], ix[z]] = 1
            for z in said[a]:
                if z in ix: self.T[ix[a], ix[z]] = 1
        self.H = hops(self.A); self.h0 = self.H[ix[LAW]]

    def read(self, seed=0):
        A, U, T = self.A, self.U, self.T; same = cosine(U) + cosine(U.T); np.fill_diagonal(same, 0); same[same < .25] = 0
        kin = A + (T + T.T > 0) + .5 * same
        u = globe(A, self.h0, seed=seed)
        self.places = dict(free=relax(A, seed=seed), globe=u, kinship=relax(kin, seed=seed))
        d = {a: np.sqrt(dist2(x)) for a, x in self.places.items()}
        d["steps"] = self.H.astype(float); d["levels"] = np.abs(self.h0[:, None] - self.h0[None]).astype(float); d["words"] = 1 - cosine(T)
        return d


def ranks(v):
    o = np.argsort(np.argsort(v + 1e-9 * np.random.default_rng(0).random(len(v)))); return o / len(v)


def trial(web, reads, joins, mod, rng):
    """Pairs that a hidden theorem joins, against pairs as popular. Returns the values of every reading for both."""
    A, nodes, ix = web.A, web.nodes, web.ix; n = len(A); near = (A + A @ A) > 0; deg = A.sum(1); order = np.argsort(deg + rng.random(n)); rank = np.empty(n, int); rank[order] = np.arange(n)
    like = lambda i: order[np.clip(rank[i] + rng.integers(-15, 16), 0, n - 1)]; pos, neg, across = [], [], []
    for use in joins:
        for i, j in itertools.combinations([ix[z] for z in use if z in ix], 2):
            if near[i, j]: continue
            x = mod[nodes[i]] != mod[nodes[j]]; c = 0; pos.append((i, j)); across.append(x)
            while c < 20:
                a, b = like(i), like(j)
                if a != b and not near[a, b] and (mod[nodes[a]] != mod[nodes[b]]) == x: neg.append((a, b)); c += 1
    P, Q = tuple(np.array(pos).T), tuple(np.array(neg).T)
    return {r: (D[P], D[Q]) for r, D in reads.items()}, np.array(across)


def report(label, parts):
    names = list(parts[0][0])
    for what in ("all", "across files"):
        out = {}; pool = {r: [[], []] for r in names}; m = 0
        for vals, ac in parts:
            kp = np.ones(len(ac), bool) if what == "all" else ac; kn = np.repeat(kp, 20); m += kp.sum(); L = kp.sum()
            for r in names:
                z = ranks(np.concatenate([vals[r][0][kp], vals[r][1][kn]])); pool[r][0].append(z[:L]); pool[r][1].append(z[L:])
        pool = {r: (np.concatenate(p), np.concatenate(q)) for r, (p, q) in pool.items()}
        for r in names: out[r] = auc(*pool[r])
        for c in (("free", "steps"), ("free", "globe", "kinship"), ("free", "globe", "kinship", "steps", "words"), tuple(names)):
            out["+".join(c) if len(c) < 6 else "ALL"] = auc(sum(pool[r][0] for r in c), sum(pool[r][1] for r in c))
        print("%s, %s (%d pairs): " % (label, what, m) + "  ".join("%s %.3f" % z for z in out.items()), flush=True)


def mirror_score(x, rng):
    """How well a shape fits itself if it is mirrored, turned by half a round, or turned inside out. 0 is perfect, 1 is as bad as places drawn anew."""
    x = x[:, :3] - x[:, :3].mean(0); q = (x * x).sum(1)
    def fit(y): return np.sqrt(np.maximum(q[:, None] + (y * y).sum(1)[None] - 2 * x @ y.T, 0).min(0)).mean()
    base = np.mean([fit(x @ np.linalg.qr(rng.normal(size=(3, 3)))[0]) for _ in range(40)]); us = rng.normal(size=(150, 3)); us /= np.linalg.norm(us, axis=1)[:, None]
    f = {"mirror": lambda u: fit(x - 2 * (x @ u)[:, None] * u), "half round": lambda u: fit(2 * (x @ u)[:, None] * u - x)}; out = {}
    for name, g in f.items():
        best = min(((g(u), tuple(u)) for u in us)); v, u = best[0], np.array(best[1])
        for s in (.2, .1, .05, .02):
            for _ in range(25):
                w = u + s * rng.normal(size=3); w /= np.linalg.norm(w); c = g(w)
                if c < v: v, u = c, w
        out[name] = v / base
    out["inside out"] = fit(-x) / base
    return out


if __name__ == "__main__":
    path, OUT = sys.argv[1], sys.argv[2]; G, kind, mod = read(path); said, _, _ = read(path, 5); rng = np.random.default_rng(21); NEW = {"FromTheLaw", "Closed"}; old = [n for n in G if mod[n] not in NEW]
    web = Web(G, said, old); R = web.read()
    print("released: %d pieces; steps from the law:" % len(web.A), np.bincount(web.h0).tolist(), flush=True)
    report("tonight's", [trial(web, R, [G[n] for n in G if mod[n] in NEW], mod, rng)])
    facts = [n for n in web.nodes if kind[n] == "theorem" and len(G[n]) > 1]; parts = []
    for k in range(6):
        hide = set(rng.choice(facts, size=len(facts) // 10, replace=False)); w = Web(G, said, [n for n in old if n not in hide]); parts.append(trial(w, w.read(seed=k), [G[n] for n in hide], mod, rng))
    report("hidden, six times a tenth", parts)
    print("\nSymmetry: 0 perfect, 1 none"); s = lambda l, x: print("  %-24s" % l, "  ".join("%s %.2f" % z for z in mirror_score(x, rng).items()), flush=True)
    for a, x in web.places.items(): s("ours, " + a, np.linalg.svd(x - x.mean(0), full_matrices=False)[0][:, :3] * np.linalg.svd(x - x.mean(0), compute_uv=False)[:3])
    pc = lambda B: (lambda x: (lambda u, t, v: u[:, :3] * t[:3])(*np.linalg.svd(x, full_matrices=False)))(relax(B))
    s("ours, scrambled, free", pc(biggest(rewire(web.A, rng))))
    for t in range(2):
        tree = np.zeros_like(web.A)
        for v in range(1, len(tree)): q = rng.integers(v); tree[q, v] = tree[v, q] = 1
        s("a random tree, free", pc(tree))
    for f in sorted(glob.glob(OUT + "/lib_*.tsv")):
        g, kk, mm = read(f); comp, und = body(g, list(g)); files = sorted({mm[n] for n in comp[0]}); rng.shuffle(files); take = []
        for q in files:
            take += [n for n in comp[0] if mm[n] == q]; st = set(take); c2, _ = body({n: {z for z in g[n] if z in st} for n in take}, take)
            if len(c2[0]) > 1000: break
        s("Mathlib %s, free" % os.path.basename(f)[4:-4], pc(table(c2[0], und)))
