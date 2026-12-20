"""The catcher on perfect guessers (the worlds themselves), where the right answer is known.  Practice, nothing counts."""
import numpy as np
from worlds import *
from catcher import catch


class Perfect:
    """Guesses as well as can be.  Its inside is the true note, turned and stretched at random, so that no number in it
    can be read as it stands."""

    def __init__(self, w, rng):
        self.A = rng.normal(size=(4, 4)); self.B = np.linalg.inv(self.A)
        self.w, self.H = w, 4

    def note(self, h):                                              # nought stands for the start
        v = h @ self.B.T
        v[np.abs(h).sum(1) == 0] = self.w["start"]
        return v

    def guess(self, h):
        p = np.clip(np.einsum("sij,nj->nsi", self.w["T"], self.note(h)) @ self.w["end"], 1e-15, None)
        return p / p.sum(1, keepdims=True)

    def step(self, h, s):
        v = np.einsum("nij,nj->ni", self.w["T"][s], self.note(h))
        v /= (v @ self.w["end"])[:, None] + 1e-300
        return v @ self.A.T, None


for seed in range(300, 312):
    for make in (round_world, flat_world):
        rng = np.random.default_rng([seed, 1 if make is round_world else 2])
        w = make(rng)
        o = catch(Perfect(w, rng), rng, n=1500)
        print(f"{seed} {w['kind']:5s} room {o['room']} spread {np.round(o['spread'][:5], 4)} round {o['round']:.3f} {o['sign']:5s} kept {o['kept']:.3f} angles {np.round(o['angles'], 1)} true {np.degrees(w['angle']):.1f}")
