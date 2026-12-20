"""How well did the language model learn the world from its context?  Practice files only."""
import sys
import numpy as np
from worlds import round_world, flat_world, speak, true_notes

for kind in ("round", "flat"):
    z = np.load(sys.argv[1] + f"/{kind}-101.npz")
    F, signs = z["F"], z["signs"]
    rng = np.random.default_rng([101, 9])
    w = (round_world if kind == "round" else flat_world)(rng)
    assert (speak(w, 1, len(signs), rng)[0][0] == signs).all()
    first = len(signs) - len(F)
    model = F[:, 1:4]                                               # its odds for the next sign at each cut
    best = []
    v = w["start"].copy()
    for t, s in enumerate(signs):
        if t >= first:
            p = np.einsum("sij,j->si", w["T"], v) @ w["end"]
            best.append(p / p.sum())
        v = w["T"][s] @ v; v /= v @ w["end"]
    best = np.array(best)
    nxt = signs[first:]
    nll = lambda p: -np.log(p[np.arange(len(nxt)), nxt] + 1e-12).mean()
    counts = []                                                     # plain counting of what followed the last k signs
    for k in (0, 1, 2, 3):
        q = []
        for t in range(first, len(signs)):
            c = np.ones(3) * 0.5
            ctx = tuple(signs[t - k:t])
            for u in range(k, t):
                if tuple(signs[u - k:u]) == ctx:
                    c[signs[u]] += 1
            q.append(c / c.sum())
        counts.append(nll(np.array(q)))
    kl = (best * np.log(best / model)).sum(1)
    print(f"{kind}: nats a sign, best possible {nll(best):.3f} | the model {nll(model):.3f} | counting after the last 0, 1, 2, 3 signs "
          + " ".join(f"{c:.3f}" for c in counts) + f" | the model's odds against the best, first half {kl[:len(kl)//2].mean():.3f}, second half {kl[len(kl)//2:].mean():.3f}")
