"""Checks for WHY_ALIKE.md. Run: python check_alike.py (needs numpy)."""
import numpy as np

rng = np.random.default_rng(101)


def report(name, ok, detail):
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}", flush=True)
    assert ok, name


# 1. If every relabelling of observers changes nothing, each pair is linked with one same chance p.
#    Hearing a bounded number k then forces p = k/(N-1), which vanishes as the web grows.
ps = [3 / (N - 1) for N in (10, 1000, 100000)]
near = [1 - (1 - p) ** 45 for p in ps]                       # chance that any link exists among a given ten observers
report("total interchange leaves no one near anyone", near[0] > .99 and near[2] < 2e-3, f"chance of any link among ten given observers, webs of 10, 1000, 100000: {np.round(near, 4).tolist()}")

# 2. No special viewpoint: hearing equals being heard, on average, however unequal the web.
N, k = 4000, 3; heard = np.zeros(N)
weight = 1 / (1 + np.arange(N)) ** .8; weight /= weight.sum()
src = np.array([rng.choice(N, k, replace=False, p=weight) for _ in range(N)]); np.add.at(heard, src.ravel(), 1)
far = np.abs(src - np.arange(N)[:, None]).astype(float)      # anything sent along links balances too
sent, got = far.sum(1), np.zeros(N); np.add.at(got, src.ravel(), far.ravel())
report("sent equals received on average", heard.mean() == k and abs(sent.mean() - got.mean()) < 1e-8 and heard.max() > 100,
       f"each hears {k}; heard by {heard.mean():.0f} on average, by {int(heard.max())} at most")


# 3. Rule 1 for moves that change observer holds exactly when all viewpoints count equally.
def cyc(p):
    worst = 0
    for _ in range(20):
        A, B = [(rng.random((30, 30)) < .15) * (rng.normal(size=(30, 30)) + 1j * rng.normal(size=(30, 30))) for _ in range(2)]
        worst = max(worst, abs((p * np.diag(A @ B)).sum() - (p * np.diag(B @ A)).sum()))
    return worst


even = np.ones(30) / 30; special = even.copy(); special[0] += .05; special /= special.sum()
report("rule 1 means no special viewpoint", cyc(even) < 1e-12 and cyc(special) > 1e-3, f"mismatch {cyc(even):.0e} with equal weight, {cyc(special):.2f} if one observer counts more")

# 4. Trust reaches unseen regions when all regions share one unknown law.
runs = 400000; law = rng.random(runs); out = []
for M in (1, 5, 20):
    ok = rng.random(runs) < law ** M                         # M matches in M different regions
    out.append((law[ok].mean(), (M + 1) / (M + 2)))
known = .25
report("one unknown law: order here is evidence of order there", max(abs(a - b) for a, b in out) < .006, "; ".join(f"after {M} regions {a:.3f} (formula {b:.3f})" for M, (a, b) in zip((1, 5, 20), out)) + f"; if known to be scrambled, always {known}")


# 5. A typical observer in a scrambled pool sees no closed loops, so no space; a grid observer sees many.
def squares(N, nb):
    tot = 0
    for x in rng.choice(N, min(N, 3000), replace=False):
        two = {}
        for y in nb[x]:
            for z in nb[y]:
                if z != x: two[z] = two.get(z, 0) + 1
        tot += sum(c * (c - 1) // 2 for c in two.values())
    return tot / min(N, 3000)


pool = []
for N in (100, 1000, 10000, 100000):
    nb = [set() for _ in range(N)]
    for _ in range(3):
        p = rng.permutation(N)
        for a, b in zip(p[::2], p[1::2]): nb[a].add(b); nb[b].add(a)
    for _ in range(3):
        p = rng.permutation(N)
        for a, b in zip(p[::2], p[1::2]): nb[a].add(b); nb[b].add(a)
    pool.append(squares(N, nb))
L = 20; no = lambda p: (p[0] % L) * L * L + (p[1] % L) * L + p[2] % L
grid = [set(no((x + d, y, z)) for d in (1, -1)) | set(no((x, y + d, z)) for d in (1, -1)) | set(no((x, y, z + d)) for d in (1, -1)) for x in range(L) for y in range(L) for z in range(L)]
g = squares(L ** 3, grid)
report("typical views in a scrambled pool are trees", pool[0] > pool[1] > pool[2] and pool[3] < .01 and g == 12, f"four-step loops per observer, six links each: pool of 100 to 100000 gives {np.round(pool, 4).tolist()}; a 3D grid gives {g:.0f}")


# 6. What it does not force: one law everywhere still allows smooth and rough regions side by side.
n = 2 ** 18; block = 2 ** 9; kind = np.repeat(rng.random(n // block) < .5, block); err = rng.random(n) < np.where(kind, .01, .5)
halves = err[:n // 2].mean(), err[n // 2:].mean(); win = err.reshape(-1, block).mean(1)
report("alike on average, not place by place", abs(halves[0] - halves[1]) < .05 and win.min() < .03 and win.max() > .4, f"two halves of the web: {halves[0]:.3f} and {halves[1]:.3f}; single regions run from {win.min():.3f} to {win.max():.3f}")
