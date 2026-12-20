"""The third run: transformers.  catcher.py and the judge of run2.py, both as they were.
run3.py practice <folder> <first empty seed> <how many empty> | grow <job> | judge <part> | score"""
import glob, json, os, pickle, sys, time
import numpy as np
import torch
from tnet import Model, TNet, fresh, train, shortfall, HERE
from run2 import judge
from run import draw, round_random, flat_random
from worlds import round_world, flat_world

OUT3 = os.path.join(HERE, "locked-nets-3")
MAKES = [round_world] * 3 + [round_random] * 3 + [flat_world] * 3 + [flat_random] * 3
ORDER = np.random.default_rng(1813).permutation(12)
EMPTY = 100                                                         # empty seeds 20000 to 20099, in four parts
STEPS = 8000


def load(path):
    m = Model()
    m.load_state_dict(torch.load(path))
    return TNet(m)


if __name__ == "__main__":
    what = sys.argv[1]
    if what == "practice":
        for p in sorted(glob.glob(os.path.join(HERE, sys.argv[2], "*.pt"))):
            key = pickle.load(open(p[:-3] + ".key", "rb"))
            t0 = time.time()
            print(os.path.basename(p), key["make"], f"over best {key['short']:.1e} of {key['base']:.3f}",
                  judge(load(p)), f"{time.time() - t0:.0f}s", flush=True)
        a, n = int(sys.argv[3]), int(sys.argv[4])
        says = [judge(TNet(fresh(a + s)))[0] for s in range(n)]
        print(n, "empty:", {k: says.count(k) for k in sorted(set(says))}, flush=True)
    elif what == "grow":
        os.makedirs(OUT3, exist_ok=True)
        j = int(sys.argv[2])
        rng = np.random.default_rng(1200 + j)
        w = draw(MAKES[j], rng)
        m = train(fresh(1200 + j), w, rng, STEPS)
        short, base = shortfall(m, w, rng)
        name = os.path.join(OUT3, f"net-{ORDER[j]:02d}")
        torch.save(m.state_dict(), name + ".pt")
        pickle.dump(dict(job=j, world=w, make=MAKES[j].__name__, short=short, base=base), open(name + ".key", "wb"))
        print(j, "done", flush=True)
    elif what == "judge":                                           # part 0: the twelve trained; parts 1 to 4: 25 empty each
        part = int(sys.argv[2])
        if part == 0:
            res = {str(i): judge(load(os.path.join(OUT3, f"net-{i:02d}.pt"))) for i in range(12)}
            for i, r in res.items():
                print(i, r[0], None if r[1] is None else round(r[1], 3), flush=True)
        else:
            says = [judge(TNet(fresh(20000 + 25 * (part - 1) + s)))[0] for s in range(25)]
            res = {"empty": {k: says.count(k) for k in sorted(set(says))}}
            print("empty part", part, res["empty"], flush=True)
        json.dump(res, open(os.path.join(HERE, f"verdicts-3-{part}.json"), "w"), indent=1)
    else:
        res = json.load(open(os.path.join(HERE, "verdicts-3-0.json")))
        empty = {}
        for part in (1, 2, 3, 4):
            for k, v in json.load(open(os.path.join(HERE, f"verdicts-3-{part}.json")))["empty"].items():
                empty[k] = empty.get(k, 0) + v
        right = 0
        for i in range(12):
            key = pickle.load(open(os.path.join(OUT3, f"net-{i:02d}.key"), "rb"))
            truth = "round" if key["world"]["kind"] == "round" else "not round"
            ok = res[str(i)][0] == truth
            right += ok
            k = res[str(i)][1]
            print(f"net {i:2d} {key['make']:13s} kept {'  -  ' if k is None else format(k, '.3f')} says {res[str(i)][0]:15s} "
                  f"{'right' if ok else 'WRONG'}  over best {key['short']:.1e} of {key['base']:.3f}")
        print("trained, right:", right, "of 12 | empty:", empty)
