"""A small transformer, the design of the large language models, trained from nothing on the signs of one world.

To the catcher it looks like any guesser: it can hear a sign and give odds for the next.  Its "state" is only the run
of signs it has heard (a transformer keeps no other), so the catcher still learns nothing from inside it.

tnet.py grow <tag> <make> <seed> <steps>    train one, save it with its world
tnet.py check                               a transformer against a known world: does the wrapper give the same odds?
"""
import os, pickle, sys, time
import numpy as np
import torch
from worlds import round_world, flat_world, speak

torch.set_num_threads(int(os.environ.get("THREADS", "4")))
HERE = os.path.dirname(os.path.abspath(__file__))
CTX = 34                                                            # one start mark and up to 33 signs
BOS = 3


class Model(torch.nn.Module):
    def __init__(self, d=64, layers=3, heads=4):
        super().__init__()
        self.emb = torch.nn.Embedding(4, d)
        self.pos = torch.nn.Parameter(torch.randn(CTX, d) * 0.02)
        layer = torch.nn.TransformerEncoderLayer(d, heads, 4 * d, dropout=0.0, batch_first=True, norm_first=True,
                                                 activation="gelu")
        self.body = torch.nn.TransformerEncoder(layer, layers, enable_nested_tensor=False)
        self.norm = torch.nn.LayerNorm(d)
        self.out = torch.nn.Linear(d, 3)

    def forward(self, x):
        L = x.shape[1]
        mask = torch.nn.Transformer.generate_square_subsequent_mask(L)
        z = self.body(self.emb(x) + self.pos[:L], mask=mask, is_causal=True)
        return self.out(self.norm(z))


class TNet:
    """The catcher's view: h holds how many signs were heard, then the signs.  step adds one; guess gives odds."""

    def __init__(self, model):
        self.m = model.eval()
        self.H = CTX
        self.memo = {}

    def step(self, h, s):
        h = h.copy()
        L = h[:, 0].astype(int)
        h[np.arange(len(h)), 1 + L] = s
        h[:, 0] = L + 1
        return h, None

    def guess(self, h):
        key = hash(h.tobytes())
        if key in self.memo:
            return self.memo[key]
        L = h[:, 0].astype(int)
        x = np.full((len(h), L.max() + 1), BOS, np.int64)
        x[:, 1:] = h[:, 1:L.max() + 1]
        out = []
        with torch.no_grad():
            for i in range(0, len(h), 3000):
                z = self.m(torch.from_numpy(x[i:i + 3000]))
                z = z[torch.arange(len(z)), torch.from_numpy(L[i:i + 3000])]
                out.append(torch.softmax(z.double(), 1).numpy())
        p = np.concatenate(out)
        if len(self.memo) < 400:
            self.memo[key] = p
        return p


def train(model, w, rng, steps, n=256, L=CTX - 1, lr=1.5e-3):
    opt = torch.optim.AdamW(model.parameters(), lr=lr, weight_decay=0.01, betas=(0.9, 0.98))
    sched = torch.optim.lr_scheduler.LambdaLR(opt, lambda i: min(1, (i + 1) / 300) * 0.5 * (1 + np.cos(np.pi * i / steps)) + 0.01)
    model.train()
    for i in range(steps):
        signs, _ = speak(w, n, L, rng)
        x = torch.from_numpy(np.concatenate([np.full((n, 1), BOS), signs[:, :-1]], 1))
        y = torch.from_numpy(signs)
        loss = torch.nn.functional.cross_entropy(model(x).reshape(-1, 3), y.reshape(-1))
        opt.zero_grad()
        loss.backward()
        torch.nn.utils.clip_grad_norm_(model.parameters(), 1.0)
        opt.step()
        sched.step()
    return model.eval()


def shortfall(model, w, rng, n=8000, L=28):
    """Nats a sign worse than the best possible guesser (from the fifth sign on), and the same for fixed odds."""
    signs, best = speak(w, n, L, rng)
    x = torch.from_numpy(np.concatenate([np.full((n, 1), BOS), signs[:, :-1]], 1))
    with torch.no_grad():
        q = torch.cat([torch.softmax(model(x[i:i + 2000]).double(), 2) for i in range(0, n, 2000)]).numpy()
    kl = (best * np.log((best + 1e-12) / (q + 1e-12))).sum(2)[:, 4:].mean()
    flat = best.reshape(-1, 3).mean(0)
    base = (best * np.log(best / flat + 1e-12)).sum(2)[:, 4:].mean()
    return float(kl), float(base)


def fresh(seed):
    torch.manual_seed(seed)
    return Model()


if __name__ == "__main__":
    if sys.argv[1] == "grow":
        from run import draw, round_random, flat_random
        tag, make, seed, steps = sys.argv[2], sys.argv[3], int(sys.argv[4]), int(sys.argv[5])
        make = dict(round_world=round_world, flat_world=flat_world, round_random=round_random, flat_random=flat_random)[make]
        rng = np.random.default_rng(seed)
        w = draw(make, rng)
        t0 = time.time()
        m = train(fresh(seed), w, rng, steps)
        short, base = shortfall(m, w, rng)
        path = os.path.join(HERE, tag)
        os.makedirs(os.path.dirname(path), exist_ok=True)
        torch.save(m.state_dict(), path + ".pt")
        pickle.dump(dict(world=w, make=make.__name__, seed=seed, steps=steps, short=short, base=base),
                    open(path + ".key", "wb"))
        print(f"{tag} trained in {time.time() - t0:.0f}s, over best {short:.1e} of {base:.3f}", flush=True)
    elif sys.argv[1] == "check":                                    # the wrapper against the plain model
        rng = np.random.default_rng(5)
        m = fresh(5).eval()
        g = TNet(m)
        h = np.zeros((7, g.H), np.float32)
        signs = rng.integers(0, 3, (7, 9))
        for t in range(9):
            h, _ = g.step(h, signs[:, t])
        x = torch.from_numpy(np.concatenate([np.full((7, 1), BOS), signs], 1))
        with torch.no_grad():
            plain = torch.softmax(m(x)[:, -1].double(), 1).numpy()
        ragged = h.copy(); ragged[:3, 0] = 5                        # shorter runs read only their own signs
        x5 = torch.from_numpy(np.concatenate([np.full((3, 1), BOS), signs[:3, :5]], 1))
        with torch.no_grad():
            p5 = torch.softmax(m(x5)[:, -1].double(), 1).numpy()
        print("same odds:", np.abs(g.guess(h) - plain).max(), "| ragged:", np.abs(TNet(m).guess(ragged)[:3] - p5).max())
