"""Checks for IS_SPACE_STABLE.md. Run: python check_stability.py (needs numpy; takes a minute or two)."""
import numpy as np

rng = np.random.default_rng(41)


def report(name, ok, detail):
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}", flush=True)
    assert ok, name


# 1. One loop checked by M records: agreement above a coin toss is exactly M/(M+2).
x = (np.arange(200000) + 0.5) / 200000 * np.pi / 2; err = 0       # midpoints
for M in (0, 1, 2, 5, 40):
    w = np.sin(x) ** 2 * np.cos(x) ** (2 * M)
    err = max(err, abs((4 * (w * np.cos(x) ** 2).sum() / w.sum() - 1) / 3 - M / (M + 2)))
report("agreement from M records", err < 1e-6, "a = M/(M+2)")


# 2. Feedback: N records on an edge, of which a share set by the agreement is usable.
def settle(N, start, power=1):
    M = start
    for _ in range(20000):
        M = N * (M / (M + 2)) ** power
    return M


lin = [settle(N, 1e-3) for N in (1, 1.9, 3, 10)]
two = settle(9, 1e-3, 2), settle(9, 9, 2)
report("self-supporting agreement", max(lin[:2]) < 1e-6 and abs(lin[2] - 1) < 1e-6 and abs(lin[3] - 8) < 1e-6 and two[0] < 1e-6 and abs(two[1] - 4) < 1e-6,
       f"from a trace of agreement, N=1, 1.9, 3, 10 settle at M={np.round(lin, 3).tolist()}; if pairs are needed, N=9 settles at {two[0]:.0f} or {two[1]:.0f}")

roll = np.roll


def parity(L):
    return np.indices((L,) * 4).sum(0) % 2


# 3. Two-valued relays in four dimensions: two conditions with a sharp melting point.
def z2(L, beta, hot, sweeps):
    U = rng.choice([-1, 1], size=(4,) + (L,) * 4) if hot else np.ones((4,) + (L,) * 4, int); par = parity(L); out = []
    for s in range(sweeps):
        for m in range(4):
            for p in (0, 1):
                st = np.zeros((L,) * 4)
                for n in range(4):
                    if n != m:
                        st += U[n] * roll(U[m], -1, n) * roll(U[n], -1, m)
                        st += roll(U[n], 1, n) * roll(U[m], 1, n) * roll(roll(U[n], 1, n), -1, m)
                new = np.where(rng.random((L,) * 4) < 1 / (1 + np.exp(-2 * beta * st)), 1, -1)
                U[m] = np.where(par == p, new, U[m])
        if s >= sweeps // 2:
            out.append(np.mean([U[a] * roll(U[b], -1, a) * roll(U[a], -1, b) * U[b] for a in range(4) for b in range(a)]))
    return np.mean(out)


t = {b: (z2(6, b, True, 120), z2(6, b, False, 120)) for b in (0.38, 0.44, 0.50)}
gap = {b: v[1] - v[0] for b, v in t.items()}
report("two-valued relays melt sharply", abs(gap[0.38]) < .05 and abs(gap[0.50]) < .05 and gap[0.44] > .15,
       "; ".join(f"strength {b}: from scrambled {v[0]:.2f}, from smooth {v[1]:.2f}" for b, v in t.items()))


# 4. Real turns (two-level records) in four dimensions. Turns are unit quaternions on the last axis.
def mul(a, b):
    a0, a1, a2, a3 = np.moveaxis(a, -1, 0); b0, b1, b2, b3 = np.moveaxis(b, -1, 0)
    return np.stack([a0 * b0 - a1 * b1 - a2 * b2 - a3 * b3, a0 * b1 + a1 * b0 + a2 * b3 - a3 * b2,
                     a0 * b2 - a1 * b3 + a2 * b0 + a3 * b1, a0 * b3 + a1 * b2 - a2 * b1 + a3 * b0], -1)


con = lambda a: a * np.array([1, -1, -1, -1])


def rand(shape):
    q = rng.normal(size=shape + (4,)); return q / np.linalg.norm(q, axis=-1)[..., None]


def start(L, hot):
    if hot: return rand((4,) + (L,) * 4)
    U = np.zeros((4,) + (L,) * 4 + (4,)); U[..., 0] = 1; return U


def sweep(U, beta):
    L = U.shape[1]; par = parity(L)
    for m in range(4):
        for p in (0, 1):
            st = 0
            for n in range(4):
                if n != m:
                    st = st + mul(mul(roll(U[n], -1, m), con(roll(U[m], -1, n))), con(U[n]))
                    d = roll(U[n], 1, n); st = st + mul(mul(con(roll(d, -1, m)), con(roll(U[m], 1, n))), d)
            sel = par == p; A = st[sel]; k = np.linalg.norm(A, axis=-1); bk = np.maximum(beta * k, 1e-6)
            a0 = np.zeros(len(k)); todo = np.arange(len(k))
            while len(todo):
                b = bk[todo]; y = 1 + np.log(rng.random(len(todo)) * (1 - np.exp(-2 * b)) + np.exp(-2 * b)) / b
                good = rng.random(len(todo)) ** 2 < 1 - y ** 2
                a0[todo[good]] = y[good]; todo = todo[~good]
            v = rng.normal(size=(len(k), 3)); v *= (np.sqrt(np.maximum(1 - a0 ** 2, 0)) / np.linalg.norm(v, axis=1))[:, None]
            U[m][sel] = mul(np.concatenate([a0[:, None], v], 1), con(A / k[:, None]))
    return U


def loop(U, r, s):
    tot = 0
    def line(m, n):
        out = U[m]
        for j in range(1, n): out = mul(out, roll(U[m], -j, m))
        return out
    for a in range(4):
        for b in range(4):
            if a != b:
                A, B = line(a, r), line(b, s)
                tot += mul(mul(A, roll(B, -r, a)), mul(con(roll(A, -s, b)), con(B)))[..., 0].mean() / 12
    return tot


def run(L, beta, hot, warm=60, n=40):
    U = start(L, hot)
    for _ in range(warm): sweep(U, beta)
    W = np.zeros(3)
    for _ in range(n):
        sweep(U, beta); W += [loop(U, 1, 1), loop(U, 1, 2), loop(U, 2, 2)]
    return W / n


rows = []
for b in (1.0, 2.0, 2.3, 2.8):
    h, c = run(6, b, True), run(6, b, False); rows.append((b, h[0], c[0], -np.log(c[2] * c[0] / c[1] ** 2) if b > 1.5 else np.nan))
report("real turns: no sharp melting", max(abs(h - c) for _, h, c, _ in rows) < .02 and all(np.diff([r[1] for r in rows]) > 0),
       "; ".join(f"strength {b}: {h:.3f}, {c:.3f}" for b, h, c, _ in rows) + " (scrambled start, smooth start)")
cr = [r[3] for r in rows[1:]]
report("larger loops still lose agreement", cr[0] > cr[1] > cr[2] > 0, f"loss per added unit of area at 2.0, 2.3, 2.8: {np.round(cr, 3).tolist()}")


# 5. Let strength feed on agreement: strength = N x (mean loop value). Then disturb the result.
def feed(U, N, steps):
    for _ in range(steps): sweep(U, N * abs(loop(U, 1, 1)))
    return U, abs(loop(U, 1, 1))


U, melt = feed(start(4, False), 3.0, 80)
U, freeze = feed(start(4, True), 6.0, 150)
hit = rng.random(U.shape[:-1]) < 0.4; U[hit] = rand((int(hit.sum()),)); hurt = abs(loop(U, 1, 1)); U, healed = feed(U, 6.0, 80)
report("smooth webs grow and heal above a threshold", melt < .1 and freeze > .75 and hurt < .3 and healed > .75,
       f"N=3 from smooth melts to {melt:.2f}; N=6 from scrambled rises to {freeze:.2f}; 40% of links scrambled: {hurt:.2f}, then heals to {healed:.2f}")
