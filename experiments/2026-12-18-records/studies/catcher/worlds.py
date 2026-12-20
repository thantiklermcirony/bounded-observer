"""Two kinds of world that speak in three signs, and a small network that learns to guess the next sign.

ROUND: the hidden note is one quantum bit.  Sign 0 turns it.  Signs 1 and 2 are the two answers to one soft question.
FLAT : the hidden note is one of four places.  Sign 0 moves it on by one.  Signs 1 and 2 are the two answers to one
       soft question.
Both have a room of four numbers, and both are built in the same way, so that nothing but the shape of the room differs.

The network (a GRU) is told nothing of this.  It sees signs and guesses the next one.
"""
import numpy as np

PAULI = np.array([[[1, 0], [0, 1]], [[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)


def unit(v):
    return v / np.linalg.norm(v)


def root(E):
    w, V = np.linalg.eigh(E)
    return (V * np.sqrt(np.clip(w, 0, None))) @ V.conj().T


def round_world(rng):
    """Signs as linear maps T[s] on (1, x, y, z) of the quantum bit; start at no knowledge."""
    c = rng.uniform(0.35, 0.5)                      # how often it turns
    eps = rng.uniform(0.8, 0.92)                    # how sharp the question is
    angle = rng.uniform(np.radians(50), np.radians(130))
    axis = unit(rng.normal(size=3))
    while True:                                     # the question leans away from the axis, and is not square to it
        m = unit(rng.normal(size=3))
        if 0.35 < abs(m @ axis) < 0.75:
            break
    sig = lambda v: np.einsum("i,ijk->jk", v, PAULI[1:])
    U = np.cos(angle / 2) * PAULI[0] - 1j * np.sin(angle / 2) * sig(axis)
    E = (PAULI[0] + eps * sig(m)) / 2
    K = [np.sqrt(c) * U, np.sqrt(1 - c) * root(E), np.sqrt(1 - c) * root(PAULI[0] - E)]
    T = np.array([[[0.5 * np.trace(PAULI[i] @ k @ PAULI[j] @ k.conj().T).real for j in range(4)] for i in range(4)] for k in K])
    return dict(kind="round", T=T, start=np.array([1.0, 0, 0, 0]), end=np.array([1.0, 0, 0, 0]), angle=angle)


def flat_world(rng):
    c = rng.uniform(0.35, 0.5)
    while True:                                     # how likely answer 1 is in each of the four places
        e = rng.permutation(np.array([0.04, 0.35, 0.65, 0.96]) + rng.uniform(-0.03, 0.03, 4))
        if np.abs(np.fft.fft(e)).min() > 0.25:      # all four places can be told apart
            break
    P = np.roll(np.eye(4), 1, axis=0)
    T = np.array([c * P, (1 - c) * np.diag(e), (1 - c) * np.diag(1 - e)])
    return dict(kind="flat", T=T, start=np.ones(4) / 4, end=np.ones(4), angle=np.pi / 2)


def speak(w, n, length, rng):
    """n runs of signs, and what the best possible guesser would have said before each sign."""
    v = np.tile(w["start"], (n, 1))
    out = np.zeros((n, length), int)
    best = np.zeros((n, length, 3))
    for t in range(length):
        nxt = np.einsum("sij,nj->nsi", w["T"], v)
        p = nxt @ w["end"]
        p = np.clip(p, 0, None)
        p /= p.sum(1, keepdims=True)
        best[:, t] = p
        s = (rng.random(n)[:, None] > np.cumsum(p, 1)).sum(1).clip(0, 2)
        out[:, t] = s
        v = nxt[np.arange(n), s] / p[np.arange(n), s][:, None]
    return out, best


def true_notes(w, signs):
    v = np.tile(w["start"], (len(signs), 1))
    for t in range(signs.shape[1]):
        v = np.einsum("nij,nj->ni", w["T"][signs[:, t]], v)
        v /= (v @ w["end"])[:, None]
    return v


sg = lambda x: 1 / (1 + np.exp(-x))


class Net:
    """A plain GRU with one linear way out.  Nothing in it knows of quantum bits or of places."""

    def __init__(self, rng, H=48):
        self.H = H
        g = lambda a, b, s: rng.normal(size=(a, b)).astype(np.float32) * s
        o = lambda n: np.linalg.qr(rng.normal(size=(n, n)))[0].astype(np.float32)
        self.p = {}
        for k in "zrh":
            self.p["W" + k] = g(3, H, 0.4)
            self.p["U" + k] = o(H)
            self.p["b" + k] = np.zeros(H, np.float32)
        self.p["V"] = g(H, 3, 0.1)
        self.p["c"] = np.zeros(3, np.float32)

    def step(self, h, s):
        p = self.p
        z = sg(p["Wz"][s] + h @ p["Uz"] + p["bz"])
        r = sg(p["Wr"][s] + h @ p["Ur"] + p["br"])
        g = np.tanh(p["Wh"][s] + (r * h) @ p["Uh"] + p["bh"])
        return (1 - z) * h + z * g, (h, s, z, r, g)

    def guess(self, h):
        y = h @ self.p["V"] + self.p["c"]
        y = np.exp(y - y.max(1, keepdims=True))
        return y / y.sum(1, keepdims=True)

    def learn(self, signs):
        """Loss and slope for guessing every sign from those before it."""
        n, L = signs.shape
        p = self.p
        h = np.zeros((n, self.H), np.float32)
        keep, hs, qs = [], [h], [self.guess(h)]
        for t in range(L - 1):
            h, k = self.step(h, signs[:, t])
            keep.append(k); hs.append(h); qs.append(self.guess(h))
        G = {k: np.zeros_like(v) for k, v in p.items()}
        loss, dh = 0.0, np.zeros_like(h)
        idx = np.arange(n)
        for t in range(L - 1, -1, -1):
            q = qs[t]
            loss -= np.log(q[idx, signs[:, t]] + 1e-12).sum()
            d = q.copy(); d[idx, signs[:, t]] -= 1
            G["V"] += hs[t].T @ d; G["c"] += d.sum(0)
            dh = dh + d @ p["V"].T
            if t == 0:
                break
            hp, s, z, r, g = keep[t - 1]
            dg = dh * z * (1 - g * g)
            dz = dh * (g - hp) * z * (1 - z)
            back = dg @ p["Uh"].T
            dr = back * hp * r * (1 - r)
            for nm, dd, inp in (("z", dz, hp), ("r", dr, hp), ("h", dg, r * hp)):
                for a in range(3):
                    G["W" + nm][a] += dd[s == a].sum(0)
                G["U" + nm] += inp.T @ dd
                G["b" + nm] += dd.sum(0)
            dh = dh * (1 - z) + back * r + dz @ p["Uz"].T + dr @ p["Ur"].T
        m = n * L
        return loss / m, {k: v / m for k, v in G.items()}


def train(net, w, rng, steps=6000, n=256, L=24, lr=4e-3):
    m = {k: np.zeros_like(v) for k, v in net.p.items()}
    q = {k: np.zeros_like(v) for k, v in net.p.items()}
    for i in range(1, steps + 1):
        signs, _ = speak(w, n, L, rng)
        _, G = net.learn(signs)
        norm = np.sqrt(sum((g * g).sum() for g in G.values()))
        sc = min(1.0, 1.0 / (norm + 1e-9))
        a = lr * min(1, i / 100) * 0.5 * (1 + np.cos(np.pi * i / steps)) + 1e-5
        for k in net.p:
            g = G[k] * sc
            m[k] = 0.9 * m[k] + 0.1 * g
            q[k] = 0.999 * q[k] + 0.001 * g * g
            net.p[k] -= (a * (m[k] / (1 - 0.9 ** i)) / (np.sqrt(q[k] / (1 - 0.999 ** i)) + 1e-8)).astype(np.float32)
    return net


def shortfall(net, w, rng, n=4000, L=24):
    """How much worse than the best possible guesser, in nats per sign; and the same for always saying the same odds."""
    signs, best = speak(w, n, L, rng)
    h = np.zeros((n, net.H), np.float32)
    kl = np.zeros(L)
    flat = best.reshape(-1, 3).mean(0)
    base = (best * np.log(best / flat + 1e-12)).sum(2)[:, 4:].mean()
    for t in range(L):
        q = net.guess(h)
        kl[t] = (best[:, t] * np.log((best[:, t] + 1e-12) / (q + 1e-12))).sum(1).mean()
        h, _ = net.step(h, signs[:, t])
    return kl[4:].mean(), base


if __name__ == "__main__":                          # the slope against a plain difference, and the worlds against their rules
    rng = np.random.default_rng(0)
    for make in (round_world, flat_world):
        w = make(rng)
        print(w["kind"], "chances add to one:", np.allclose(w["end"] @ w["T"].sum(0), w["end"]),
              "| start stays:", np.allclose(w["T"].sum(0) @ w["start"], w["start"]))
        net = Net(rng, 7)
        net.p = {k: v.astype(np.float64) for k, v in net.p.items()}
        signs, _ = speak(w, 5, 6, rng)
        _, G = net.learn(signs)
        worst = 0
        for k in net.p:
            for _ in range(4):
                i = tuple(rng.integers(0, d) for d in net.p[k].shape)
                old = net.p[k][i]
                net.p[k][i] = old + 1e-5; a = net.learn(signs)[0]
                net.p[k][i] = old - 1e-5; b = net.learn(signs)[0]
                net.p[k][i] = old
                worst = max(worst, abs((a - b) / 2e-5 - G[k][i]))
        print("  largest slip of the slope:", worst)
