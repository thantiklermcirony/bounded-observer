"""Is the shape of our web special, and does it hang on how the dots push?"""
import sys, glob, os
from settle import *
def tell(label, A, push="log"):
    R = ladder(A, (2, 3, 4, 6, 10, 20, 40), push=push); n = len(A); last = R[40][1]; p = wanted(R[40][0]); deg = A.sum(1)
    size = R[40][0].var(0).sum()  # so that pushes of different strength can be compared: tension per dot over the spread of a dot
    print("%-22s %5d dots %5d links | tension left, 2 to 6 free: %s | shares %s | directions for 99%% of the spread: %d" % (label, n, A.sum() / 2, " ".join("%.4f" % ((R[D][1] - last) / n / size) for D in (2, 3, 4, 6)), np.round(p[:6], 3), (np.cumsum(p) < .99).sum() + 1), flush=True)
G, kind, mod = read(sys.argv[1]); names = [n for n in G if mod[n] not in ("FromTheLaw", "Closed")]; comp, und = body(G, names); A = table(comp[0], und); rng = np.random.default_rng(5)
for push in ("log", "1/r", "-r"): tell("ours, push " + push, A, push)
tell("ours, scrambled", biggest(rewire(A, rng)))
tree = np.zeros_like(A); ends = [0]
for v in range(1, len(A)):  # a random tree with as many dots
    u_ = rng.integers(v); tree[u_, v] = tree[v, u_] = 1
tell("a random tree", tree)
for f in sorted(glob.glob(sys.argv[2] + "/lib_*.tsv")):
    G, kind, mod = read(f); comp, und = body(G, list(G)); B = table(comp[0], und); label = os.path.basename(f)[4:-4]
    if len(B) > 1200:  # a connected part of the same size: the files that come first
        files = sorted({mod[n] for n in comp[0]}); rng.shuffle(files); take = []
        for q in files:
            take += [n for n in comp[0] if mod[n] == q]
            st = set(take); c2, _ = body({n: {z for z in G[n] if z in st} for n in take}, take)
            if len(c2[0]) > 1000: break
        B = table(c2[0], und)
    tell("Mathlib, " + label, B if len(B) < 2500 else B[:0])
