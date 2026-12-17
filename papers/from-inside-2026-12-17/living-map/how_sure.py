"""How much do the pictures depend on the tangle one starts from? The same web, settled from several starts.
usage: how_sure.py <map before> <map after>"""
import sys, time
import numpy as np
from settle import *
from readings import Web, relax, globe, cosine

short = lambda n: n.replace("InsideKernel.Reconstruction.", "").replace("InsideKernel.", "")
PAIRS = (("Bets.Mirror.inward_iff_two_pi", "every_road"), ("Bets.Mirror.inward_iff_two_pi", "FromTheLaw.gravity_in_a_lawful_web"), ("Bets.Ray", "FromTheLaw.gravity_in_a_lawful_web"), ("every_road", "the_way_back"))
SEEDS = range(4)


def old_way(Wt, D=6, steps=260, seed=0):
    """What readings.py did until 17 December: a fixed number of steps, whatever the tension says."""
    n = len(Wt); k = 1.0 / n; J = np.ones((n, n)) / n; inv = np.linalg.inv(lap(Wt) + J) - J; x = np.random.default_rng(seed).normal(size=(n, D))
    for it in range(steps):
        W = k / dist2(x); np.fill_diagonal(W, 0); y = inv @ (W.sum(1)[:, None] * x - W @ x); x = x + (1.2 if it > 10 else .6) * (y - x)
    return x


for label, path in (("before", sys.argv[1]), ("after", sys.argv[2])):
    G, kind, mod = read(path); said, _, _ = read(path, 5); w = Web(G, said, list(G)); n = len(w.nodes); full = {short(a): a for a in w.nodes}; up = np.triu_indices(n, 1); same = cosine(w.U) + cosine(w.U.T); np.fill_diagonal(same, 0); same[same < .25] = 0; kin = w.A + (w.T + w.T.T > 0) + .5 * same
    print("\n%s: %d pieces, %d links" % (label, n, w.A.sum() / 2), flush=True); D = {r: [] for r in ("free, old", "free", "kinship", "globe")}
    for s in SEEDS:
        D["free, old"].append(dist2(old_way(w.A, seed=s)) ** .5); D["free"].append(dist2(relax(w.A, seed=s)) ** .5); D["kinship"].append(dist2(relax(kin, seed=s)) ** .5); D["globe"].append(dist2(globe(w.A, w.h0, seed=s)) ** .5)
    for r, L in D.items():
        c = [np.corrcoef(L[a][up], L[b][up])[0, 1] for a in range(len(L)) for b in range(a)]
        print("  %-12s two starts agree: %.3f on average, %.3f at worst" % (r, np.mean(c), min(c)))
        for p, q in PAIRS:
            i, j = w.ix[full[p]], w.ix[full[q]]; v = [(M[up] < M[i, j]).mean() for M in L]
            print("      %-34s %-38s share of pairs closer: %.2f to %.2f, middle %.2f" % (p.split(".")[-1], q.split(".")[-1], min(v), max(v), np.median(v)))