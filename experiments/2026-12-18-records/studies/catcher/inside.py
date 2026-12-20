"""Not part of the locked test.  What the caught notes are, once the key is open; and two networks on one world.

1. Are the notes that the catcher made up the true ones, turned and stretched?  (best straight fit, share explained)
2. Are they to be found inside the network by a straight fit?
3. Two networks that learned the same world hear the same pasts.  Do they agree on which pasts are far from each other,
   a) by plain Euclidean distance between their inner numbers, b) by the cone that the catcher found?
"""
import glob, os, pickle, sys
import numpy as np
from worlds import *
import catcher
from catcher import catch, foretell, WORDS
from run import OUT


def fit(x, y):
    x = np.column_stack([x, np.ones(len(x))])
    n = len(x) // 2
    b = np.linalg.lstsq(x[:n], y[:n], rcond=None)[0]
    r = y[n:] - x[n:] @ b
    return 1 - (r ** 2).sum() / ((y[n:] - y[n:].mean(0)) ** 2).sum()


def run_on(net, signs):
    h = np.zeros((len(signs), net.H), np.float32)
    for t in range(signs.shape[1]):
        h, _ = net.step(h, signs[:, t])
    return h


def cone_of(v):
    """The one cone nearest to all notes, as catcher.py finds it (which keeps it to itself)."""
    r = v.shape[1]
    iu = np.triu_indices(r)
    mono = v[:, iu[0]] * v[:, iu[1]]
    q = np.zeros((r, r)); q[iu] = np.concatenate([[1], np.linalg.lstsq(mono[:, 1:], -np.ones(len(v)), rcond=None)[0]])
    return (q + q.T) / 2


def load(name):
    d = pickle.load(open(os.path.join(OUT, name + ".pkl"), "rb"))
    net = Net(np.random.default_rng(0), d["H"]); net.p = d["p"]
    return net, pickle.load(open(os.path.join(OUT, name + ".key"), "rb"))


def notes_of(net, signs):
    """The catcher's notes and cone for given pasts instead of pasts that the network speaks itself."""
    h = run_on(net, signs)
    keep = catcher.let_it_speak
    catcher.let_it_speak = lambda *a, **k: h
    try:
        o = catch(net, np.random.default_rng(0), n=len(signs), room=4)
    finally:
        catcher.let_it_speak = keep
    return h, o


if __name__ == "__main__":
    for i in range(18):
        net, key = load(f"net-{i:02d}")
        if not key["world"]:
            continue
        signs, _ = speak(key["world"], 4000, 20, np.random.default_rng(77))
        h, o = notes_of(net, signs)
        v, true = o["notes"], true_notes(key["world"], signs)
        print(f"{key['make']:13s} notes against the true ones {fit(v[:, 1:], true):.3f} | found inside {fit(h, v[:, 1:]):.3f} | turn {np.round(o['angles'], 1)} true {np.degrees(key['world']['angle']):.1f}", flush=True)
    a, key = load("twin-0"); b, _ = load("twin-1")
    signs, _ = speak(key["world"], 4000, 20, np.random.default_rng(78))
    i, j = np.random.default_rng(5).integers(0, 4000, (2, 20000)); ok = i != j; i, j = i[ok], j[ok]
    (ha, oa), (hb, ob) = notes_of(a, signs), notes_of(b, signs)
    d = lambda h: np.linalg.norm(h[i] - h[j], axis=1)
    cone = lambda o: np.einsum("ni,ij,nj->n", o["notes"][i], cone_of(o["notes"]), o["notes"][j])
    t = true_notes(key["world"], signs); real = 1 - (t[i, 1:] * t[j, 1:]).sum(1)
    c = lambda x, y: np.corrcoef(x, y)[0, 1]
    print(f"two networks, one world. agreement on far and near: Euclid {c(d(ha), d(hb)):.3f}, cone {c(cone(oa), cone(ob)):.3f}")
    print(f"each against the truth: Euclid {c(d(ha), real):.3f} {c(d(hb), real):.3f}, cone {c(cone(oa), real):.3f} {c(cone(ob), real):.3f}")
    A = np.random.default_rng(6).normal(size=(48, 48))          # the same network, its inside merely re-labelled
    print(f"the first network with its inside turned and stretched, nothing that it says changed: Euclid agrees with itself {c(d(ha), d(ha @ A)):.3f}")
