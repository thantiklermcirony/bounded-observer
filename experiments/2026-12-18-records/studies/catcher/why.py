"""After the first locked run, which failed on an empty network: why?  Practice again, nothing here counts."""
import os, pickle
import numpy as np
from worlds import *
from catcher import catch
from run import OUT


def row(net):
    out = []
    for r in (3, 4, 5):
        o = catch(net, np.random.default_rng(9), n=2000, room=r)
        out.append((o["kept"], o["round"], o["spread"][r - 2], o["sign"]))
    return out


show = lambda t: " | ".join(f"kept {a:.3f} round {b:.3f} faintest {c:.4f} {s}" for a, b, c, s in t)
print("the judged networks, rooms of 3, 4, 5")
for i in range(18):
    d = pickle.load(open(os.path.join(OUT, f"net-{i:02d}.pkl"), "rb"))
    key = pickle.load(open(os.path.join(OUT, f"net-{i:02d}.key"), "rb"))
    net = Net(np.random.default_rng(0), d["H"]); net.p = d["p"]
    print(f"{key['make']:13s}", show(row(net)), flush=True)
print("sixty new empty networks: those with kept below 0.3 anywhere")
low = 0
F = []
for s in range(60):
    t = row(Net(np.random.default_rng(2000 + s)))
    F.append([x[2] for x in t])
    if min(x[0] for x in t) < 0.3:
        low += 1
        print(s, show(t), flush=True)
print("fooled below 0.3:", low, "of 60; faintest way to differ in a room of 4, largest of all:", np.max([f[1] for f in F]).round(4), "middle", np.median([f[1] for f in F]).round(4))
