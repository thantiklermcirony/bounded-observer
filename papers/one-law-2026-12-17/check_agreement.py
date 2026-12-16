"""Checks for WHY_LOOPS_AGREE.md. Run: python check_agreement.py (needs numpy)."""
import numpy as np

rng = np.random.default_rng(23)


def report(name, ok, detail):
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")
    assert ok, name


def turns(n):
    """Evenly spread random turns of a two-level record, as unit quaternions."""
    q = rng.normal(size=(n, 4)); return q / np.linalg.norm(q, axis=1)[:, None]


angle = lambda c: 2 * np.arccos(np.clip(abs(c), 0, 1))          # turn felt by records, 0 to pi

# 1. Boundedness alone: among many routes, some pair must nearly agree.
best = []
for n in (10, 100, 1000):
    runs = []
    for _ in range(20):
        q = turns(n); c = abs(q @ q.T); np.fill_diagonal(c, 0); runs.append(angle(c.max()))
    best.append(np.mean(runs))
report("some loops must nearly close", best[0] > best[1] > best[2] and best[2] < 0.05, f"closest return among 10, 100, 1000 scrambled routes: {np.round(best, 3).tolist()} radians")

# 2. Chance alone fails: in a scrambled web the next loop agrees only with chance (a - sin a)/pi.
a = 0.1; th = angle(turns(2_000_000)[:, 0]); seen = (th < a).mean(); law = (a - np.sin(a)) / np.pi
report("chance patches do not last", abs(seen - law) < 1.5e-5 and law < 1e-4, f"chance the next loop closes within {a}: {law:.1e}; ten in a row: {law ** 10:.0e}")

# 3. A frame made of M records that finds itself again is sharp: mean square turn tends to 6/M.
x = np.linspace(0, np.pi, 400001); out = []
for M in (1, 10, 100, 1000, 10000):
    w = np.sin(x / 2) ** 2 * np.cos(x / 2) ** (2 * M); out.append(M * (w * x ** 2).sum() / w.sum())
report("many records make agreement sharp", abs(out[-1] - 6) < 0.01 and all(np.diff(out) > 0), f"M times mean square turn for M = 1 to 10000: {np.round(out, 3).tolist()}")


# 4. Two ways for small errors to add, on an L x L sheet (small turns add as numbers).
def edge_variance(k, scales):
    L = 2 ** k; Q = np.zeros((L * L, L * L)); idx = np.arange(L * L).reshape(L, L)
    for s in scales(k):
        b = 2 ** s
        for i in range(0, L, b):
            for j in range(0, L, b):
                v = np.zeros(L * L); v[idx[i:i + b, j:j + b].ravel()] = 1; Q += b * b * np.outer(v, v)
    one = np.ones(L * L); return float(one @ np.linalg.solve(Q, one))


only = [edge_variance(k, lambda k: [0]) for k in (0, 1, 2, 3, 4)]
every = [edge_variance(k, lambda k: range(k + 1)) for k in (0, 1, 2, 3, 4)]
bound = [4.0 ** -k for k in range(5)]
report("agreement at every size, not only the smallest", np.allclose(only, [4 ** k for k in range(5)]) and all(e <= b + 1e-12 for e, b in zip(every, bound)),
       f"squared error of loops of width 1 to 16: smallest only {np.round(only).astype(int).tolist()}, every size {np.round(every, 4).tolist()}")

# 5. Size of the effect: M = area / (4 log 2) Planck areas, so turn ~ sqrt(6/M) and shift = turn x length.
lp = 1.616255e-35; rows = []
for L in (1e-34, 1e-15, 1.0, 1e3):
    M = L ** 2 / (4 * np.log(2) * lp ** 2); rows.append((L, np.sqrt(6 / M), np.sqrt(6 / M) * L / lp))
report("size of the effect", np.ptp([r[2] for r in rows]) < 1e-9 and rows[2][1] < 1e-33, "; ".join(f"{L:.0e} m: {t:.0e} rad" for L, t, _ in rows) + f"; shift always {rows[0][2]:.1f} Planck lengths")
