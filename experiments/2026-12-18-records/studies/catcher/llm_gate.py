"""Gate before any test on a language model: does it learn the world from its context better than plain counting?

One pass over a long run of signs, odds for the next sign at every place, no branches.
llm_gate.py <model.gguf> <signs> <threads> <prefix 0|1> <kind:seed> [<kind:seed> ...]
"""
import os, sys, time
os.environ["GGML_VK_VISIBLE_DEVICES"] = "none"
import numpy as np
from worlds import round_world, flat_world, speak

PREFIX = "Below is a long sequence of symbols, each A, B or C, produced by a hidden random process.\n"


def model_odds(llm, toks, abc, chunk=64):
    out, mass = [], []
    llm._ctx.kv_cache_seq_rm(-1, 0, -1)
    llm.n_tokens = 0
    V = llm.n_vocab()
    for i in range(0, len(toks), chunk):
        b = toks[i:i + chunk]
        llm._batch.set_batch(batch=b, n_past=llm.n_tokens, logits_all=True)
        llm._ctx.decode(llm._batch)
        L = np.ctypeslib.as_array(llm._ctx.get_logits(), shape=(len(b) * V,)).reshape(len(b), V).astype(np.float64)
        m = L.max(1, keepdims=True)
        e = np.exp(L - m)
        p = e[:, abc]
        mass.append(p.sum(1) / e.sum(1))
        out.append(p / p.sum(1, keepdims=True))
        llm.n_tokens += len(b)
    return np.concatenate(out), np.concatenate(mass)


def best_odds(w, signs):
    v, best = w["start"].copy(), []
    for s in signs:
        p = np.einsum("sij,j->si", w["T"], v) @ w["end"]
        best.append(p / p.sum())
        v = w["T"][s] @ v
        v /= v @ w["end"]
    return np.array(best)


def counting(signs, k):
    seen, out = {}, []
    for t in range(len(signs)):
        ctx = tuple(signs[max(0, t - k):t])
        c = seen.setdefault(ctx, np.ones(3) * 0.5)
        out.append(c / c.sum())
        c[signs[t]] += 1
    return np.array(out)


if __name__ == "__main__":
    import llama_cpp
    path, n, threads, prefix = sys.argv[1], int(sys.argv[2]), int(sys.argv[3]), sys.argv[4] == "1"
    llm = llama_cpp.Llama(model_path=path, n_ctx=2 * n + 64, n_batch=64, n_threads=threads, n_threads_batch=threads,
                          n_gpu_layers=0, verbose=False)
    abc = [llm.tokenize(t.encode(), add_bos=False, special=False) for t in (" A", " B", " C")]
    assert all(len(t) == 1 for t in abc)
    abc = [t[0] for t in abc]
    head = llm.tokenize(PREFIX.encode(), add_bos=False, special=False) if prefix else []
    for job in sys.argv[5:]:
        kind, seed = job.split(":")
        rng = np.random.default_rng([int(seed), 9])
        w = (round_world if kind == "round" else flat_world)(rng)
        signs = speak(w, 1, n, rng)[0][0]
        t0 = time.time()
        P, mass = model_odds(llm, head + [abc[s] for s in signs], abc)
        off = len(head)                                           # odds at place off+i are for sign i+1
        P, mass = P[off:off + n - 1], mass[off:off + n - 1]
        nxt = signs[1:]
        best = best_odds(w, signs)[1:]
        cnt = [counting(signs, k)[1:] for k in (0, 1, 2, 3)]
        nll = lambda p: -np.log(p[np.arange(len(nxt)), nxt]).mean()
        kl = (best * np.log(best / P)).sum(1)
        q = np.array_split(kl, 4)
        print(f"{kind}:{seed} prefix {int(prefix)} | best {nll(best):.3f} | model {nll(P):.3f} | counting 0-3 "
              + " ".join(f"{nll(c):.3f}" for c in cnt)
              + f" | model against best by quarter " + " ".join(f"{x.mean():.3f}" for x in q)
              + " | counting after 2 against best by quarter " + " ".join(f"{x.mean():.3f}" for x in np.array_split((best * np.log(best / cnt[2])).sum(1), 4))
              + f" | odds on A-C {mass.mean():.3f} | {time.time() - t0:.0f}s", flush=True)
