"""The catcher on a language model that only reads a long run of signs, A, B and C, in its context.

It is told nothing.  At each cut in the run we read its odds for the next sign, for the next after each first sign,
and so on, by trying each branch and taking it back.  Then the same reading as catcher.py: the room, the one cone
through all notes, and how far each sign bends it.  Words here are up to two signs long, and with one sign in front,
three (catcher.py used three and four), so that a cut costs twelve steps of the model and not thirty-nine.

llm.py <model.gguf> <round|flat|none> <seed> <signs> <first cut> <out.npz>
"""
import itertools, os, sys, time
os.environ["GGML_VK_VISIBLE_DEVICES"] = "none"
import numpy as np
from worlds import round_world, flat_world, speak

S = 3
WORDS = [()] + [w for k in (1, 2) for w in itertools.product(range(S), repeat=k)]
SHIFTED = [(s,) + w for s in range(S) for w in WORDS]


def read_model(path, signs, first, threads=8):
    import llama_cpp
    llm = llama_cpp.Llama(model_path=path, n_ctx=2 * len(signs) + 16, n_threads=threads, n_gpu_layers=0,
                          logits_all=False, verbose=False)
    tok = [llm.tokenize(t.encode(), add_bos=False, special=False) for t in (" A", " B", " C")]
    assert all(len(t) == 1 for t in tok), tok
    tok = [t[0] for t in tok]
    out, mass = [], []

    def odds():
        z = np.ctypeslib.as_array(llm._ctx.get_logits(), shape=(llm.n_vocab(),)).astype(np.float64)
        z = np.exp(z - z.max())
        p = z[tok]
        mass.append(p.sum() / z.sum())
        return p / p.sum()

    llm.eval([tok[signs[0]]])
    for t in range(1, len(signs)):
        if t >= first:                                              # odds after this cut, and after every branch
            here = llm.n_tokens
            d = {(): odds()}
            for a in range(S):
                llm.n_tokens = here; llm.eval([tok[a]]); d[(a,)] = odds()
                for b in range(S):
                    llm.eval([tok[b]]); d[(a, b)] = odds()
                    llm.n_tokens = here + 1
            llm.n_tokens = here
            P = {}
            for w in sorted(set(WORDS) | set(SHIFTED), key=len):
                P[w] = 1.0 if not w else P[w[:-1]] * d[w[:-1]][w[-1]]
            out.append([P[w] for w in WORDS] + [P[w] for w in SHIFTED])
        llm.eval([tok[signs[t]]])
    return np.array(out), np.array(mass)


def judge(F, n_words=len(WORDS)):
    """The judge of the second run (run2.py), on a table of odds instead of a network."""
    H, Hs = F[:, :n_words], F[:, n_words:].reshape(len(F), S, n_words)
    scale = 1 / np.sqrt(H.mean(0))
    Hc = H * scale
    mean = Hc.mean(0)
    U, sv, Vt = np.linalg.svd(Hc - mean, full_matrices=False)
    spread = sv / np.sqrt(len(F))
    seen, rows = [], []
    for r in (3, 4, 5):
        if spread[r - 2] <= 0.04:
            break
        D = Vt[:r - 1].T / spread[:r - 1]
        note = lambda M: np.column_stack([M[:, 0], (M - M[:, :1] * mean) @ D])
        v = note(Hc)
        T = np.array([np.linalg.lstsq(v, note(Hs[:, s] * scale), rcond=None)[0].T for s in range(S)])
        iu = np.triu_indices(r)
        mono = v[:, iu[0]] * v[:, iu[1]]
        coef = np.linalg.lstsq(mono[:, 1:], -np.ones(len(v)), rcond=None)[0]
        q = np.zeros((r, r)); q[iu] = np.concatenate([[1], coef]); Q = (q + q.T) / 2
        rnd = np.sqrt(np.mean((mono[:, 1:] @ coef + 1) ** 2))
        ev = np.linalg.eigvalsh(Q)
        sign = "+" * int((ev > 0).sum()) + "-" * int((ev < 0).sum())
        slip = []
        for t in T:
            M = t.T @ Q @ t
            c = (M * Q).sum() / (Q * Q).sum()
            slip.append(np.linalg.norm(M - c * Q) / np.linalg.norm(M))
        k = max(slip)
        seen.append((k, rnd, sign == "+" + "-" * (r - 1)))
        rows.append(dict(room=r, kept=round(float(k), 3), round=round(float(rnd), 3), sign=sign))
    if not seen:
        return "too little kept", None, spread[:6], rows
    for k, b, s in seen:
        if k < 0.20 and b < 0.12 and s:
            return "round", k, spread[:6], rows
    k = min(x[0] for x in seen)
    return ("not round" if k > 0.30 else "undecided"), k, spread[:6], rows


if __name__ == "__main__":
    path, kind, seed, n, first, out = sys.argv[1], sys.argv[2], int(sys.argv[3]), int(sys.argv[4]), int(sys.argv[5]), sys.argv[6]
    rng = np.random.default_rng([seed, 9])
    if kind == "none":                                              # signs with no memory at all, same odds
        w = None
        signs = rng.choice(3, size=n, p=rng.dirichlet(np.ones(3) * 4))
    else:
        w = (round_world if kind == "round" else flat_world)(rng)
        signs = speak(w, 1, n, rng)[0][0]
    t0 = time.time()
    F, mass = read_model(path, signs, first)
    np.savez(out, F=F, mass=mass, signs=signs)
    says, k, spread, rows = judge(F)
    print(f"{kind} {seed}: {says} k {k} spread {np.round(spread, 4)} | odds on A, B, C: {mass.mean():.3f} | {time.time() - t0:.0f}s")
    for r in rows:
        print("   ", r)
