"""Puts the settled web into the page. usage: build.py <map_all.tsv> <folder with released.pkl, all.pkl, found.json>"""
import sys, os, re, json, pickle
import numpy as np
from settle import read
from readings import cosine

HERE = os.path.dirname(os.path.abspath(__file__)); W = os.path.join(HERE, "..", "..", "workshop", "work")
G, kind, mod = read(sys.argv[1]); OUT = sys.argv[2]
short = lambda n: n.replace("InsideKernel.Reconstruction.", "").replace("InsideKernel.", "").replace("FromTheLaw.", "").replace("Closed.", "").replace("Reconstruction.", "")
NEW = {"FromTheLaw", "Closed"}
S = pickle.load(open(OUT + "/all.pkl", "rb")); O = pickle.load(open(OUT + "/released.pkl", "rb"))
nodes = S["nodes"]; ix = {n: i for i, n in enumerate(nodes)}
assert all(n in ix for n in O["nodes"]), "the released body has to lie inside the body of today"
keepold = set(O["nodes"])

# the skeleton, as the law's page picks it
page = open(os.path.join(W, "law_page.py"), encoding="utf-8").read()
raw = pickle.load(open(os.path.join(W, "map.pkl"), "rb"))["G"]
sh = lambda n: n.replace("InsideKernel.Reconstruction.", "").replace("InsideKernel.", "")
full = {sh(n): n for n in raw}; a = page.index("EMPTY = ("); b = page.index("seen = set()", a)
box = {"full": full}; exec(page[a:b], box); todo, bones = box["todo"], set()
while todo:
    q = todo.pop()
    if q not in bones: bones.add(q); todo += [z for z in raw[q] if z != q]

x = S["x"][40] - S["x"][40].mean(0); u, s, vt = np.linalg.svd(x, full_matrices=False); x = (u * s)[:, :8]
used = [0] * len(nodes)
for n in nodes:
    for z in G[n]:
        if z in ix: used[ix[z]] += 1
i, j = np.where(np.triu(S["A"]))
said, _, _ = read(sys.argv[1], 5); n = len(nodes); U = np.zeros((n, n)); T = np.zeros((n, n))
for a in nodes:
    for z in G[a]:
        if z in ix: U[ix[a], ix[z]] = 1
    for z in said[a]:
        if z in ix: T[ix[a], ix[z]] = 1
same = cosine(U) + cosine(U.T); same[same < .4] = 0; pull = np.triu(.5 * same + ((T + T.T) > 0), 1); ki, kj = np.where(pull)  # who is kin, and how close
labels = [[t, ix[full[n]]] for t, n, *_ in json.load(open(os.path.join(W, "xray_labels.json"), encoding="utf-8")) if full[n] in ix]
found = json.load(open(OUT + "/found.json", encoding="utf-8"))
D = dict(name=[short(n) for n in nodes], file=[mod[n] for n in nodes], fact=[int(kind[n] == "theorem") for n in nodes], fresh=[int(n not in keepold) for n in nodes], bone=[int(n in bones) for n in nodes],
         used=used, e=[[int(p), int(q)] for p, q in zip(i, j)], x=[[round(float(v), 4) for v in r] for r in x], kin=[[int(p), int(q), int(round(100 * pull[p, q]))] for p, q in zip(ki, kj)], labels=labels, law=next(i for i, n in enumerate(nodes) if sh(n) == "Law"), reach=float(np.sqrt((x[:, :3] ** 2).sum(1)).max()),
         rest=dict(all=S["e"][40] / len(nodes), released=O["e"][40] / len(O["nodes"])),
         bridges=[[ix[p], ix[q]] for p, q in found["bridges"]], cands=[[ix[p], ix[q]] for p, q in found["cands"]], candsay=sys.argv[3] if len(sys.argv) > 3 else "")
t = open(os.path.join(HERE, "template.html"), encoding="utf-8").read().replace("/*DATA*/", json.dumps(D, separators=(",", ":"), ensure_ascii=False).replace("</", "<\\/"))
open(os.path.join(HERE, "living_map.html"), "w", encoding="utf-8", newline="\n").write(t)
print(len(nodes), "dots,", len(D["e"]), "links,", sum(D["fresh"]), "new,", sum(D["bone"]), "skeleton,", len(labels), "labels,", len(t) // 1024, "KB")
