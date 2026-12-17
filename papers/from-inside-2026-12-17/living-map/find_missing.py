"""Can the settled shape point to theorems that are not there?

Test 1: hide theorems that we have, let the rest settle, and see if the pieces that a hidden theorem joins lie close together.
Test 2: settle the released library only, and see if tonight's theorems, which it has never seen, join pieces that lay close.
A score of 0.5 is chance, 1 is perfect. Pairs are compared with pairs of equally popular pieces. Only joins that nothing else made are counted.
Simple rivals: how many steps apart on the web, and the time of a round trip of a blind wanderer.
"""
import sys, json, pickle, itertools
import numpy as np
from settle import read, body, table, lap, settle, ladder, dist2

G, kind, mod = read(sys.argv[1]); OUT = sys.argv[2]
NEW = {"FromTheLaw", "Closed"}
old = [n for n in G if mod[n] not in NEW]
short = lambda n: n.replace("InsideKernel.Reconstruction.", "").replace("InsideKernel.", "")


def hops(A):
    n = len(A); H = np.full((n, n), 99); N = [np.where(A[i])[0] for i in range(n)]
    for s in range(n):
        H[s, s] = 0; front = [s]; d = 0
        while front:
            d += 1; nxt = []
            for a in front:
                for b in N[a]:
                    if H[s, b] == 99: H[s, b] = d; nxt.append(b)
            front = nxt
    return H


def rulers(A, x3, xf):
    n = len(A); inv = np.linalg.inv(lap(A) + np.ones((n, n)) / n); q = np.diag(inv)
    return {"settled, free": np.sqrt(dist2(xf)), "settled, 3 only": np.sqrt(dist2(x3)), "round trip": q[:, None] + q[None] - 2 * inv, "steps apart": hops(A).astype(float)}


def auc(pos, neg):
    allv = np.concatenate([pos, neg]); o = np.argsort(allv, kind="stable"); r = np.empty(len(allv)); r[o] = np.arange(1, len(allv) + 1)
    for v in np.unique(allv):  # ties share their rank
        m = allv == v
        if m.sum() > 1: r[m] = r[m].mean()
    return 1 - (r[:len(pos)].sum() - len(pos) * (len(pos) + 1) / 2) / (len(pos) * len(neg))


def score(A, nodes, joins, R, rng, tell):
    """joins: for each hidden theorem, the pieces that it uses."""
    ix = {n: i for i, n in enumerate(nodes)}; n = len(nodes); deg = A.sum(1).astype(int)
    near = (A + A @ A) > 0  # linked already, or joined already by one piece
    order = np.argsort(deg + rng.random(n)); rank = np.empty(n, int); rank[order] = np.arange(n)
    like = lambda i: order[np.clip(rank[i] + rng.integers(-15, 16), 0, n - 1)]
    groups = []
    for use in joins:
        k = [ix[u] for u in use if u in ix]
        P = [(i, j) for i, j in itertools.combinations(k, 2) if not near[i, j]]
        if P: groups.append(P)
    for what, keep in (("all joins", lambda i, j: True), ("joins across files", lambda i, j: mod[nodes[i]] != mod[nodes[j]])):
        g = [[p for p in P if keep(*p)] for P in groups]; g = [P for P in g if P]
        pos = [p for P in g for p in P]
        neg = []
        for i, j in pos:
            c = 0
            while c < 20:
                a, b = like(i), like(j)
                if a != b and not near[a, b] and keep(a, b): neg.append((a, b)); c += 1
        res = {}
        for name, D in R.items():
            res[name] = auc(np.array([D[p] for p in pos]), np.array([D[p] for p in neg]))
        # one vote per theorem, so that one theorem with many pieces does not decide
        D = R["settled, free"]; neg_v = np.array([D[p] for p in neg]).reshape(len(pos), 20); at = 0; votes = []
        for P in g:
            block = neg_v[at:at + len(P)].mean(0); at += len(P); votes.append(np.mean([D[p] for p in P]) < np.median(block))
        print("  %s, %s: %d theorems, %d pairs | " % (tell, what, len(g), len(pos)) + ", ".join("%s %.2f" % z for z in res.items()) + " | closer than chance in %d of %d theorems" % (sum(votes), len(votes)), flush=True)


rng = np.random.default_rng(3)
S = pickle.load(open(OUT + "/released.pkl", "rb"))
print("Test 2: tonight's theorems, seen from the released library")
score(S["A"], S["nodes"], [G[n] for n in G if mod[n] in NEW], rulers(S["A"], S["x"][3], S["x"][40]), rng, "tonight's")

print("Test 1: a tenth of the theorems hidden, three times")
facts = [n for n in S["nodes"] if kind[n] == "theorem" and len(G[n]) > 1]
for k in range(3):
    hide = set(rng.choice(facts, size=len(facts) // 10, replace=False))
    comp, und = body(G, [n for n in old if n not in hide]); A = table(comp[0], und); L = ladder(A, (3, 10, 30))
    score(A, comp[0], [G[n] for n in hide], rulers(A, L[3][0], L[30][0]), rng, "hidden %d" % (k + 1))

# where might something be missing? the whole web of today
S = pickle.load(open(OUT + "/all.pkl", "rb")); nodes, A, x = S["nodes"], S["A"], S["x"][40]; n = len(nodes)
D = np.sqrt(dist2(x)); H = hops(A); i, j = np.where(np.triu(A)); long = np.argsort(-D[i, j])
print("\nMost stretched links (the thin bridges):")
for k in long[:14]: print("  %.2f  %s  --  %s" % (D[i[k], j[k]], short(nodes[i[k]]), short(nodes[j[k]])))
used = np.zeros(n); ix = {a: b for b, a in enumerate(nodes)}
for a in nodes:
    for u in G[a]:
        if u in ix: used[ix[u]] += 1
fact = np.array([kind[a] == "theorem" for a in nodes]); files = np.array([mod[a] for a in nodes])
typical = np.median(D, axis=1)
cand = [(D[a, b] / np.sqrt(typical[a] * typical[b]), a, b) for a in range(n) for b in range(a + 1, n) if fact[a] and fact[b] and files[a] != files[b] and H[a, b] >= 4]
cand.sort()
print("\nClose at rest, in different files, and at least four steps apart (candidates, one for each dot):")
seen = set(); shown = 0; cands = []
for r, a, b in cand:
    if a in seen or b in seen: continue
    seen |= {a, b}; shown += 1; cands.append([nodes[a], nodes[b]])
    print("  %.2f  steps %d  %s [%s]  --  %s [%s]" % (r, H[a, b], short(nodes[a]), files[a], short(nodes[b]), files[b]))
    if shown == 24: break
mid = np.argsort((x ** 2).sum(1))[:8]; print("\nNearest the middle:", ", ".join(short(nodes[a]) for a in mid))
json.dump(dict(bridges=[[nodes[i[k]], nodes[j[k]]] for k in long[:12]], cands=cands[:12]), open(OUT + "/found.json", "w", encoding="utf-8"), ensure_ascii=False)
