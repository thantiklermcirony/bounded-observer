"""Did the new theorems close the gap that the sphere showed? And which pairs do all readings put close now?
usage: close_gap.py <map before> <folder before> <map after> <folder after>"""
import sys, os, json, pickle, shutil
import numpy as np
from settle import *
from readings import Web
from find_missing_lib import hops

M0, F0, M1, F1 = sys.argv[1:5]; os.makedirs(F1, exist_ok=True); short = lambda n: n.replace("InsideKernel.Reconstruction.", "").replace("InsideKernel.", "")
ADDED = {"Arrow", "Pairs", "Mirrors", "LightEdge", "Nested", "Moment", "MyLine", "Almost", "Meetings", "Larger", "AnyShape", "OneMore", "NoTick", "OwnTime", "SeeingAlike", "AllRound", "TwoBodies", "FromAfar"}


def whole(path):
    G, kind, mod = read(path); said, _, _ = read(path, 5); w = Web(G, said, list(G)); return G, kind, mod, w, w.read()


def rank_of(D, i, j):
    v = D[np.triu_indices(len(D), 1)]; return float((v < D[i, j]).mean())


A = whole(M0); B = whole(M1)
for label, (G, kind, mod, w, R) in (("before", A), ("after", B)):
    full = {short(n): n for n in w.nodes}; print("\n%s: %d pieces in the body, %d links, farthest from the law %d steps" % (label, len(w.nodes), w.A.sum() / 2, w.h0.max()))
    for p, q in (("Bets.Mirror.inward_iff_two_pi", "every_road"), ("Bets.Mirror.inward_iff_two_pi", "outside_view_iff"), ("every_road", "outside_view_iff"), ("Bets.Mirror.inward_iff_two_pi", "gravity_from_steps"), ("Bets.Mirror.inward_iff_two_pi", "FromTheLaw.gravity_in_a_lawful_web"), ("Bets.Ray", "FromTheLaw.gravity_in_a_lawful_web"), ("every_road", "FromTheLaw.gravity_in_a_lawful_web"), ("every_road", "the_way_back"), ("no_full_self_portrait", "every_road"), ("Nested.once_round_leaves_a_sign", "Balls.only_one_clock_for_a_ball"), ("Nested.once_round_leaves_a_sign", "clock_bounds_the_news"), ("Moment.what_one_note_hears", "HeldAll.rest"), ("Moment.what_one_note_hears", "Larger.in_almost_every_larger_web"), ("HeldAll.rest", "AnyShape.how_far_you_are"), ("HeldAll.rest", "NoTick.what_lies_between"), ("moving_clocks_go_slow", "NoTick.what_lies_between"), ("moving_clocks_go_slow", "OwnTime.all_of_it_is_felt")):
        if p in full and q in full:
            i, j = w.ix[full[p]], w.ix[full[q]]; print("  %s and %s: %d steps apart; share of all pairs that lie closer: " % (p, q, w.H[i, j]) + "  ".join("%s %.3f" % (r, rank_of(R[r], i, j)) for r in ("free", "globe", "kinship")))
G, kind, mod, w, R = B; nodes = w.nodes; n = len(nodes)
print("\nnew pieces:", {f: sum(mod[a] == f for a in nodes) for f in ADDED}, " outside the body:", [short(a) for a in G if mod[a] in ADDED and a not in w.ix])

# pairs that all readings put close, though no proof joins them
fact = np.array([kind[a] == "theorem" for a in nodes]); files = np.array([mod[a] for a in nodes]); up = np.triu(np.ones((n, n), bool), 1)
ok = up & fact[:, None] & fact[None] & (files[:, None] != files[None]) & (w.H >= 4); I, J = np.where(ok); score = np.zeros(len(I))
for r in ("free", "globe", "kinship"):
    D = R[r]; t = np.median(D, axis=1); v = D[I, J] / np.sqrt(t[I] * t[J]); score = np.maximum(score, np.argsort(np.argsort(v)) / len(v))  # as far as the reading that likes it least
seen, cands = set(), []
print("\nclose in every reading, in different files, at least four steps apart (%d pairs looked at):" % len(I))
for k in np.argsort(score):
    a, b = I[k], J[k]
    if a in seen or b in seen: continue
    seen |= {a, b}; cands.append([nodes[a], nodes[b]]); print("  %.4f  steps %d  %s [%s]  --  %s [%s]" % (score[k], w.H[a, b], short(nodes[a]), files[a], short(nodes[b]), files[b]))
    if len(cands) == 12: break

L = ladder(w.A, (3, 10, 40)); x = L[40][0]; D = np.sqrt(dist2(x)); i, j = np.where(np.triu(w.A)); long = np.argsort(-D[i, j])[:12]
pickle.dump(dict(nodes=nodes, A=w.A, x={40: x}, e={40: L[40][1]}), open(F1 + "/all.pkl", "wb")); shutil.copy(F0 + "/released.pkl", F1 + "/released.pkl")
json.dump(dict(bridges=[[nodes[i[k]], nodes[j[k]]] for k in long], cands=cands), open(F1 + "/found.json", "w", encoding="utf-8"), ensure_ascii=False)
