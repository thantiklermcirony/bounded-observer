"""Checks for WHO_IS_NEXT_TO_WHOM.md. Run: python check_neighbours.py (needs numpy)."""
from math import comb
import numpy as np

rng = np.random.default_rng(77)


def report(name, ok, detail):
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}", flush=True)
    assert ok, name


th = (np.arange(20000) + .5) / 20000 * np.pi; haar = (1 - np.cos(th)) / len(th); X = 1 + 2 * np.cos(th)

# 1. Checking reveals but does not improve: averaged over both results, expected agreement is unchanged.
worst, seen = 0, []
for prior in (haar, haar * (1 + .4 * X) ** 2, haar * np.exp(-3 * th)):
    w = prior / prior.sum(); before = (w * X).sum() / 3; m = (1 + X) / 4
    yes, no = (w * m).sum(), (w * (1 - m)).sum()
    after = yes * (w * m * X).sum() / yes / 3 + no * (w * (1 - m) * X).sum() / no / 3
    worst = max(worst, abs(after - before)); seen.append((before, (w * m * X).sum() / yes / 3, (w * (1 - m) * X).sum() / no / 3))
report("checking does not improve agreement on average", worst < 1e-12,
       f"scrambled loop: {abs(seen[0][0]):.2f} before; {seen[0][1]:.3f} if matched, {seen[0][2]:.3f} if not; average unchanged")

# 2. For someone holding M matches and no mismatch, the next match has chance (2M+1)/(2M+4).
err, vals = 0, []
for M in (0, 1, 3, 10, 100):
    w = haar * ((1 + X) / 4) ** M; nxt = (w * (1 + X) / 4).sum() / w.sum(); vals.append(nxt)
    err = max(err, abs(nxt - (2 * M + 1) / (2 * M + 4)))
report("held matches justify trust in the same loop", err < 1e-6, f"after 0, 1, 3, 10, 100 matches: {np.round(vals, 3).tolist()}")


# 3. Counting room does not favour flat loops: share of all loop-consistent records found at nearly flat loops.
def share(N, a=.1, tol=.3):
    room = np.zeros_like(th)
    for k in range(N + 1):
        ph = (k - N / 2) * th; room += float(comb(N, k) / 2 ** N) * (abs(np.angle(np.exp(1j * ph))) < tol)
    return (haar * room)[th < a].sum() / (haar * room).sum()


sh = [share(N) for N in (2, 10, 50, 200)]; cat = [comb(N, N // 2) / (N // 2 + 1) / 2 ** N for N in (2, 10, 50, 200)]
report("counting room does not select flat space", max(sh) < .01, f"share held by loops turning less than 0.1: {', '.join(f'{s:.1e}' for s in sh)} for N=2, 10, 50, 200")


# 4. No grid given: in a fully scrambled pool, choose as neighbours those who agree.
def mul(a, b):
    a0, a1, a2, a3 = np.moveaxis(a, -1, 0); b0, b1, b2, b3 = np.moveaxis(b, -1, 0)
    return np.stack([a0 * b0 - a1 * b1 - a2 * b2 - a3 * b3, a0 * b1 + a1 * b0 + a2 * b3 - a3 * b2,
                     a0 * b2 - a1 * b3 + a2 * b0 + a3 * b1, a0 * b3 + a1 * b2 - a2 * b1 + a3 * b0], -1)


con = lambda a: a * np.array([1, -1, -1, -1]); unit = lambda q: q / np.linalg.norm(q, axis=-1)[..., None]
ang = lambda q: 2 * np.arccos(np.clip(abs(q[..., 0]), 0, 1)); fresh = lambda n: unit(rng.normal(size=(n, 4)))
L, tol = 12, .5; frame, link, tries = {}, {}, []
for x in range(L):
    for y in range(L):
        old = [p for p in ((x - 1, y), (x, y - 1)) if p in frame]
        if not old: frame[x, y] = np.array([1., 0, 0, 0]); continue
        n = 0
        while True:                                          # candidates arrive with unrelated random relays
            R = [fresh(2000) for _ in old]; F = [mul(np.broadcast_to(frame[p], (2000, 4)), r) for p, r in zip(old, R)]
            good = np.ones(2000, bool) if len(old) == 1 else ang(mul(con(F[0]), F[1])) < tol
            if good.any(): i = int(good.argmax()); n += i + 1; break
            n += 2000
        tries.append((len(old), n)); frame[x, y] = F[0][i]
        for p, r in zip(old, R): link[p, (x, y)] = r[i]
loops = [ang(mul(mul(link[(x, y), (x + 1, y)], link[(x + 1, y), (x + 1, y + 1)]), con(mul(link[(x, y), (x, y + 1)], link[(x, y + 1), (x + 1, y + 1)])))) for x in range(L - 1) for y in range(L - 1)]
mean = np.mean([n for d, n in tries if d == 2]); need = np.pi / (tol - np.sin(tol))
off = [ang(mul(mul(frame[p], r), con(frame[q]))) for (p, q), r in link.items()]      # each link against the patch frame
report("a patch can always be extended", max(off) < tol and max(loops) < 2 * tol and abs(mean / need - 1) < .35, f"{L * L} observers, all {len(off)} links match the patch within {tol}, all {len(loops)} loops within {2 * tol}; about {mean:.0f} strangers tried per place (expected {need:.0f})")


# 5. Strangers do not spoil it: routes through scrambled observers carry no direction on average.
def quality(k, n=60000):
    """Agreement reported between two patch members, averaged over k routes through strangers and one good route."""
    s = (4 * fresh(n * k)[:, 0] ** 2 - 1).reshape(n, k).mean(1) / 3 if k else np.zeros(n); return s.mean(), s.std()


s = [quality(k) for k in (1, 10, 100)]
report("strangers are noise, not disagreement", max(abs(m) for m, _ in s) < .006 and abs(s[0][1] / s[2][1] - 10) < .5, f"mean agreement through 1, 10, 100 strangers: {np.round([m for m, _ in s], 3).tolist()}; scatter {np.round([d for _, d in s], 3).tolist()}")

# 6. The price: any other arrangement can be found just as well.
same = []
for target in (0.0, 1.0, 2.0):                               # ask for loops that all turn by a chosen amount
    hit = abs(ang(fresh(4_000_000)) - target) < .05; same.append(hit.mean())
report("the pool holds every geometry", min(same) > 0 and same[2] > same[1] > same[0], f"chance a stranger gives a loop turning by 0, 1, 2: {', '.join(f'{v:.1e}' for v in same)}")
