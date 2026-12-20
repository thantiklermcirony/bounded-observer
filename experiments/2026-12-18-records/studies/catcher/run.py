"""run.py grow <job>      trains one network of the locked set (jobs 0 to 17, and 18 and 19: two networks on one world)
run.py judge            the catcher on all 18, blind: it reads only the networks
run.py score            opens the key"""
import json, os, pickle, sys
import numpy as np
from worlds import *
from catcher import catch, WORDS, foretell, S

HERE = os.path.dirname(os.path.abspath(__file__))
OUT = os.path.join(HERE, "locked-nets")


class Perfect:
    def __init__(self, w):
        self.w, self.H = w, 4

    def note(self, h):
        v = h.astype(float).copy()
        v[np.abs(h).sum(1) == 0] = self.w["start"]
        return v

    def guess(self, h):
        p = np.clip(np.einsum("sij,nj->nsi", self.w["T"], self.note(h)) @ self.w["end"], 1e-15, None)
        return p / p.sum(1, keepdims=True)

    def step(self, h, s):
        v = np.einsum("nij,nj->ni", self.w["T"][s], self.note(h))
        return v / ((v @ self.w["end"])[:, None] + 1e-300), None


def settle(T, end):
    """The start that stays as it is when nobody listens."""
    e, V = np.linalg.eig(T.sum(0))
    v = V[:, np.argmin(abs(e - 1))].real
    return v / (v @ end)


def round_random(rng):
    K = rng.normal(size=(3, 2, 2)) + 1j * rng.normal(size=(3, 2, 2))
    e, V = np.linalg.eigh(np.einsum("sji,sjk->ik", K.conj(), K))
    K = K @ ((V / np.sqrt(e)) @ V.conj().T)
    T = np.array([[[0.5 * np.trace(PAULI[i] @ k @ PAULI[j] @ k.conj().T).real for j in range(4)] for i in range(4)] for k in K])
    end = np.array([1.0, 0, 0, 0])
    return dict(kind="round", T=T, start=settle(T, end), end=end, angle=np.nan)


def flat_random(rng):
    A = rng.dirichlet(np.full(12, 0.25), 4).T.reshape(3, 4, 4)
    end = np.ones(4)
    return dict(kind="flat", T=A, start=settle(A, end), end=end, angle=np.nan)


def draw(make, rng):
    while True:
        w = make(rng)
        if catch(Perfect(w), np.random.default_rng(0), n=800, room=4)["spread"][2] >= 0.05:
            return w


MAKES = [round_world] * 4 + [round_random] * 3 + [flat_world] * 4 + [flat_random] * 3 + [None] * 4
ORDER = np.random.default_rng(1218).permutation(18)             # the names say nothing


if __name__ == "__main__":
    os.makedirs(OUT, exist_ok=True)
    if sys.argv[1] == "grow":
        j = int(sys.argv[2])
        if j < 18:
            rng = np.random.default_rng(500 + j)
            make = MAKES[j]
            w = draw(make, rng) if make else None
            net = Net(rng)
            name = f"net-{ORDER[j]:02d}"
        else:
            w = draw(round_world, np.random.default_rng(700))
            rng = np.random.default_rng(700 + j)
            net = Net(rng)
            name = f"twin-{j - 18}"
        short = base = np.nan
        if w:
            train(net, w, rng, steps=9000)
            short, base = shortfall(net, w, rng, n=20000)
        pickle.dump(dict(p=net.p, H=net.H), open(os.path.join(OUT, name + ".pkl"), "wb"))
        pickle.dump(dict(job=j, world=w, make=MAKES[j].__name__ if j < 18 and MAKES[j] else ("twin" if j >= 18 else "untrained"),
                         short=float(short), base=float(base)), open(os.path.join(OUT, name + ".key"), "wb"))
        print(j, "done", flush=True)
    elif sys.argv[1] == "judge":
        res = {}
        for i in range(18):
            d = pickle.load(open(os.path.join(OUT, f"net-{i:02d}.pkl"), "rb"))
            net = Net(np.random.default_rng(0), d["H"]); net.p = d["p"]
            ks = [float(catch(net, np.random.default_rng(9), room=r)["kept"]) for r in (3, 4, 5)]
            k = min(ks)
            res[i] = dict(k=k, all=ks, says="round" if k < 0.15 else "not round" if k > 0.30 else "undecided")
            print(i, [round(x, 3) for x in ks], res[i]["says"], flush=True)
        json.dump(res, open(os.path.join(HERE, "verdicts.json"), "w"), indent=1)
    else:
        res = json.load(open(os.path.join(HERE, "verdicts.json")))
        right = 0
        for i in range(18):
            key = pickle.load(open(os.path.join(OUT, f"net-{i:02d}.key"), "rb"))
            truth = "round" if key["world"] and key["world"]["kind"] == "round" else "not round"
            ok = res[str(i)]["says"] == truth
            right += ok
            print(f"net {i:2d} {key['make']:13s} k {res[str(i)]['k']:.3f} says {res[str(i)]['says']:10s} {'right' if ok else 'WRONG'}  loss over best {key['short']:.1e} of {key['base']:.3f}")
        print("right:", right, "of 18")
