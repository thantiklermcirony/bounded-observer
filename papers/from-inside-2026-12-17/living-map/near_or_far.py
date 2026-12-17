"""Do the theorems that count most join near or far parts? And where did tonight's work pull the web?
A theorem is judged by the web without it and without all that rests on it: how far apart lay the pieces that it joined?"""
import sys, json, pickle, itertools
import numpy as np
from settle import *
G, kind, mod = read(sys.argv[1]); OUT = sys.argv[2]; NEW = {"FromTheLaw", "Closed"}
sh = lambda n: n.replace("InsideKernel.Reconstruction.", "").replace("InsideKernel.", "")
old = [n for n in G if mod[n] not in NEW]; full = {sh(n): n for n in G}; rng = np.random.default_rng(11)
up = {n: set() for n in G}
for n in G:
    for z in G[n]: up[z].add(n)
def above(n):
    got, go = set(), [n]
    while go:
        q = go.pop()
        if q not in got: got.add(q); go += up[q]
    return got
def far_rank(name):
    gone = above(name); rest = [n for n in old if n not in gone]; comp, und = body(G, rest); A = table(comp[0], und); ix = {n: i for i, n in enumerate(comp[0])}
    use = [ix[z] for z in G[name] if z in ix]
    if len(use) < 2 or len(A) < 600: return None
    x = settle(A, 4, steps=160, tol=1e-6, seed=2)[0]; D = np.sqrt(dist2(x)); deg = A.sum(1)
    near = (A + A @ A) > 0; P = [p for p in itertools.combinations(use, 2) if not near[p]]
    if not P: return None
    order = np.argsort(deg + rng.random(len(A))); rank = np.empty(len(A), int); rank[order] = np.arange(len(A))
    like = lambda i: order[np.clip(rank[i] + rng.integers(-15, 16, 200), 0, len(A) - 1)]
    return float(np.mean([np.mean(D[like(i), like(j)] < D[i, j]) for i, j in P])), len(P)
big = ["the_whole", "every_trajectory", "the_way_back", "the_cut", "the_clock", "the_part", "every_road", "one_law_everywhere", "gravity_from_steps", "Bets.Mirror.inward_iff_two_pi", "Bets.empty_gives_nothing", "time_is_between", "one_law_iff_quantum", "one_cone_for_all", "Bets.two_rulers_agree_iff", "clocks_read_one_table", "no_whole_of_the_law_finds_out", "outside_view_iff", "flat_is_never_shown", "sharing_adds_iff_edge", "edge_is_no_wall", "Bets.the_edge_pays", "law_by_counting", "endless_room_is_never_shown"]
def run(label, names):
    v = []
    for n in names:
        r = far_rank(n)
        if r: v.append(r[0]); print("   %.2f  %s (%d pairs)" % (r[0], sh(n), r[1]), flush=True)
    print("%s: %d judged, median place %.2f (0 = among the closest, 0.5 = chance, 1 = among the farthest)" % (label, len(v), np.median(v)), flush=True)
run("the theorems of the skeleton", [full[b] for b in big if b in full])
facts = [n for n in old if kind[n] == "theorem" and len(G[n]) > 2 and sh(n) not in big]
run("others, drawn by lot", list(rng.choice(facts, 40, replace=False))[:40])
O, S = pickle.load(open(OUT + "/released.pkl", "rb")), pickle.load(open(OUT + "/all.pkl", "rb"))
for label, Z in (("released", O), ("with tonight's", S)):
    n = len(Z["A"]); inv = np.linalg.inv(lap(Z["A"]) + np.ones((n, n)) / n); q = np.diag(inv); R = q[:, None] + q[None] - 2 * inv; ix = {sh(a): i for i, a in enumerate(Z["nodes"])}; D = np.sqrt(dist2(Z["x"][40])); med = np.median(D[np.triu_indices(n, 1)])
    i, j = np.where(np.triu(Z["A"])); fac = np.sort(D[i, j])
    print(label, "law to gravity %.2f, law to why-2pi %.2f, gravity to why-2pi %.2f of the usual distance" % tuple(D[ix[a], ix[b]] / med for a, b in (("Law", "gravity_from_steps"), ("Law", "Bets.Mirror.inward_iff_two_pi"), ("gravity_from_steps", "Bets.Mirror.inward_iff_two_pi"))), "| nearest the middle:", ", ".join(sh(Z["nodes"][a]) for a in np.argsort((Z["x"][40] ** 2).sum(1))[:6]))
