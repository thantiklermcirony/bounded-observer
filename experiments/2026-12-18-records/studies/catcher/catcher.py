"""The catcher.  It is handed a guesser that it knows nothing about, and asks what shape of note the guesser keeps.

It may only do three things: let the guesser speak, let it hear, and read its odds for what comes next.
It never looks at the numbers inside, and it uses no distance between them, because such a distance means nothing:
turn or stretch the inside and the guesser says the same.  Everything below is the same for any such turning.

  1. How large is the room?     The number of independent ways in which pasts differ in what they foretell.
  2. Is the room round?         One cone (one plus, the others minus) on which every note lies, and which every sign
                                keeps.  That is the room of a quantum bit.
"""
import itertools
import numpy as np

S = 3
WORDS = [()] + [w for k in (1, 2, 3) for w in itertools.product(range(S), repeat=k)]


def foretell(g, h, words):
    """Odds that the guesser, in the state h, gives to each word."""
    memo = {(): (h, np.ones(len(h)))}
    need = sorted({w[:k] for w in words for k in range(len(w) + 1)}, key=len)
    odds = {}
    for w in need:
        if w:
            hp, pp = memo[w[:-1]]
            if w[:-1] not in odds:
                odds[w[:-1]] = g.guess(hp)
            h2, _ = g.step(hp, np.full(len(hp), w[-1]))
            memo[w] = (h2, pp * odds[w[:-1]][:, w[-1]])
    return np.array([memo[w][1] for w in words]).T.astype(float)


def let_it_speak(g, n, rng, shortest=12, longest=24):
    h = np.zeros((n, g.H), np.float32)
    stop = rng.integers(shortest, longest + 1, n)
    done = np.zeros_like(h)
    for t in range(longest + 1):
        done[stop == t] = h[stop == t]
        s = (rng.random(n)[:, None] > np.cumsum(g.guess(h), 1)).sum(1).clip(0, S - 1)
        h, _ = g.step(h, s)
    return done


def catch(g, rng, n=3000, room=None, room_cut=0.02):
    h = let_it_speak(g, n, rng)
    shifted = [tuple([s]) + w for s in range(S) for w in WORDS]
    allw = sorted(set(WORDS) | set(shifted), key=lambda w: (len(w), w))
    at = {w: i for i, w in enumerate(allw)}
    F = foretell(g, h, allw)
    H = F[:, [at[w] for w in WORDS]]
    scale = 1 / np.sqrt(H.mean(0))                                  # common words do not drown the rare ones
    Hc = H * scale
    sv = np.linalg.svd(Hc - Hc.mean(0), compute_uv=False) / np.sqrt(n)
    out = dict(spread=sv[:7])
    r = 1 + int((sv > room_cut).sum())                              # one for the sum of all odds, one for each way to differ
    r = room or r
    out["room"] = r
    if r < 3 or r > 12:
        out.update(round=np.nan, kept=np.nan, sign="", angles=[])
        return out
    # notes: one, and then the ways to differ, each made to spread by one
    U, s_, Vt = np.linalg.svd(Hc - Hc.mean(0), full_matrices=False)
    D = Vt[:r - 1].T / (s_[:r - 1] / np.sqrt(n))
    mean = Hc.mean(0)
    note = lambda M: np.column_stack([M[:, 0] / scale[0] * scale[0], (M - M[:, :1] * mean) @ D])
    v = note(Hc)
    T = []
    for s in range(S):
        Hs = F[:, [at[(s,) + w] for w in WORDS]] * scale
        T.append(np.linalg.lstsq(v, note(Hs), rcond=None)[0].T)
    T = np.array(T)
    # one cone through all notes
    iu = np.triu_indices(r)
    mono = v[:, iu[0]] * v[:, iu[1]]
    coef = np.linalg.lstsq(mono[:, 1:], -np.ones(n), rcond=None)[0]
    q = np.zeros((r, r)); q[iu] = np.concatenate([[1], coef]); Q = (q + q.T) / 2
    out["round"] = np.sqrt(np.mean((mono[:, 1:] @ coef + 1) ** 2))
    ev = np.linalg.eigvalsh(Q)
    out["sign"] = "+" * int((ev > 0).sum()) + "-" * int((ev < 0).sum())
    slip = []
    for t in T:                                                     # does each sign keep the cone?
        M = t.T @ Q @ t
        c = (M * Q).sum() / (Q * Q).sum()
        slip.append(np.linalg.norm(M - c * Q) / np.linalg.norm(M))
    out["kept"] = max(slip)
    out["angles"] = []
    for t in T:                                                     # a sign that only turns shows by how far
        e = np.linalg.eigvals(t)
        big = np.abs(e).max()
        z = [x for x in e if abs(x.imag) > 0.05 * big and abs(x) > 0.9 * big]
        if z:
            out["angles"].append(float(np.degrees(abs(np.angle(z[0])))))
    out["notes"], out["states"] = v, h
    return out
