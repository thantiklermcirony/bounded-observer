"""The second run.  catcher.py is as it was; the judge asks for more before it says round.
run2.py practice | grow <job> | judge | score"""
import json, os, pickle, sys
import numpy as np
from worlds import *
from catcher import catch
from run import HERE, OUT, draw, round_random, flat_random

OUT2 = os.path.join(HERE, "locked-nets-2")
MAKES = [round_world] * 5 + [round_random] * 5 + [flat_world] * 5 + [flat_random] * 5
ORDER = np.random.default_rng(1812).permutation(20)
EMPTY = 300


def judge(net):
    """round: a room whose faintest way to differ is really used (above 0.04), whose notes lie on one cone (within 0.12),
    one plus and the others minus, which every sign keeps (within 0.20)."""
    seen = []
    for r in (3, 4, 5):
        o = catch(net, np.random.default_rng(9), n=6000, room=r)
        if o["spread"][r - 2] <= 0.04:
            break
        seen.append((o["kept"], o["round"], o["sign"] == "+" + "-" * (r - 1)))
    if not seen:
        return "too little kept", None
    for k, b, s in seen:
        if k < 0.20 and b < 0.12 and s:
            return "round", k
    k = min(x[0] for x in seen)
    return ("not round" if k > 0.30 else "undecided"), k


def load(path):
    d = pickle.load(open(path, "rb"))
    net = Net(np.random.default_rng(0), d["H"]); net.p = d["p"]
    return net


if __name__ == "__main__":
    what = sys.argv[1]
    if what == "practice":                                          # the networks of the first run, and empty ones
        for i in range(18):
            key = pickle.load(open(os.path.join(OUT, f"net-{i:02d}.key"), "rb"))
            print(key["make"], judge(load(os.path.join(OUT, f"net-{i:02d}.pkl"))), flush=True)
        says = [judge(Net(np.random.default_rng(3000 + s)))[0] for s in range(150)]
        print("150 empty:", {k: says.count(k) for k in set(says)})
    elif what == "grow":
        os.makedirs(OUT2, exist_ok=True)
        j = int(sys.argv[2])
        rng = np.random.default_rng(800 + j)
        w = draw(MAKES[j], rng)
        net = train(Net(rng), w, rng, steps=9000)
        short, base = shortfall(net, w, rng, n=20000)
        name = os.path.join(OUT2, f"net-{ORDER[j]:02d}")
        pickle.dump(dict(p=net.p, H=net.H), open(name + ".pkl", "wb"))
        pickle.dump(dict(job=j, world=w, make=MAKES[j].__name__, short=float(short), base=float(base)), open(name + ".key", "wb"))
        print(j, "done", flush=True)
    elif what == "judge":
        res = {str(i): judge(load(os.path.join(OUT2, f"net-{i:02d}.pkl"))) for i in range(20)}
        for i, r in res.items():
            print(i, r[0], None if r[1] is None else round(r[1], 3), flush=True)
        says = [judge(Net(np.random.default_rng(10000 + s)))[0] for s in range(EMPTY)]
        res["empty"] = {k: says.count(k) for k in sorted(set(says))}
        print("empty:", res["empty"])
        json.dump(res, open(os.path.join(HERE, "verdicts-2.json"), "w"), indent=1)
    else:
        res = json.load(open(os.path.join(HERE, "verdicts-2.json")))
        right = 0
        for i in range(20):
            key = pickle.load(open(os.path.join(OUT2, f"net-{i:02d}.key"), "rb"))
            truth = "round" if key["world"]["kind"] == "round" else "not round"
            ok = res[str(i)][0] == truth
            right += ok
            k = res[str(i)][1]
            print(f"net {i:2d} {key['make']:13s} kept {'  -  ' if k is None else format(k, '.3f')} says {res[str(i)][0]:15s} {'right' if ok else 'WRONG'}  loss over best {key['short']:.1e} of {key['base']:.3f}")
        print("trained, right:", right, "of 20 | empty:", res["empty"])
