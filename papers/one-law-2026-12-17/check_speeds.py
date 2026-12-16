"""Checks for WHY_SPEEDS_AGREE.md. Run: python check_speeds.py (needs numpy).

A loop is h = R P: a turn R (angle th, axis at cosine u to the boost) after a boost P of rapidity eta.
Even measure: sin^2(th/2) dth du sinh^2(eta) deta, which is infinite because eta has no top.
"""
import numpy as np

rng = np.random.default_rng(59)
S = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)


def report(name, ok, detail):
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}", flush=True)
    assert ok, name


def mat(th, n, eta, b):
    return (np.cos(th / 2) * np.eye(2) - 1j * np.sin(th / 2) * np.einsum("a,aij->ij", n, S)) @ (np.cosh(eta / 2) * np.eye(2) + np.sinh(eta / 2) * np.einsum("a,aij->ij", b, S))


def unit(): v = rng.normal(size=3); return v / np.linalg.norm(v)


def logF(th, u, e):                                           # exact agreement, scaled to avoid overflow
    r = np.exp(-e); c2 = (1 + r) ** 2 / (2 * (1 + r * r)); s2 = (1 - r) ** 2 / (2 * (1 + r * r))
    return np.log(np.cos(th / 2) ** 2 * c2 + np.sin(th / 2) ** 2 * u ** 2 * s2)


def clock(e):                                                 # log match chance per tick, averaged over directions
    e = np.maximum(e, 1e-4); return e / np.tanh(e) - np.cosh(e)


# 1. Agreement = how near a loop comes to its ceiling. Turns and boosts count alike when small.
err = 0; small = 0
for _ in range(500):
    th, e, n, b = rng.uniform(0, np.pi), rng.uniform(0, 4), unit(), unit(); h = mat(th, n, e, b); t = np.trace
    F = abs(t(h)) ** 2 / (2 * t(h.conj().T @ h).real); err = max(err, abs(F - np.exp(logF(th, n @ b, e))))
    q = .01; F2 = np.exp(logF(q * th, n @ b, q * e)); small = max(small, abs((1 - F2) / (q * q * (th * th + e * e) / 4) - 1))
report("agreement treats turns and boosts alike", err < 1e-12 and small < 5e-3, f"formula exact to {err:.0e}; for small loops 1 - agreement = (turn^2 + boost^2)/4 within {small:.1e}")


def grid(M, T, top, N=(90, 40, 1500)):
    """Averages after M matched records and T matched ticks, with rapidity up to top."""
    sc = 12 / np.sqrt(M + T + 1); tt, te = min(np.pi * 2, 1.2 * sc * 2), top
    th = (np.arange(N[0]) + .5) / N[0] * tt; u = (np.arange(N[1]) + .5) / N[1]
    e = np.concatenate([(np.arange(N[2]) + .5) / N[2] * min(sc, te), min(sc, te) + (np.arange(N[2]) + .5) / N[2] * max(te - sc, 0)])
    de = np.concatenate([np.full(N[2], min(sc, te) / N[2]), np.full(N[2], max(te - sc, 0) / N[2])])
    A, B, C = np.meshgrid(th, u, e, indexing="ij"); l = logF(A, B, C)
    with np.errstate(divide="ignore"):
        w = M * l + T * clock(np.minimum(C, 50)) + 2 * np.log(np.sin(A / 2)) + 2 * np.log(np.sinh(np.minimum(C, 300))) + np.log(de)
    w = np.exp(w - w.max()); w /= w.sum()
    return (w * A ** 2).sum(), (w * C ** 2).sum(), (w * np.exp(l)).sum()


# 2. Records alone, with no top speed: trust never passes one half.
rows = []
for M in (0, 1, 3, 10, 100):
    x = rng.random(400000); Z = [((x / 2) ** k).mean() for k in (0,)]
    num = (np.arange(200000) + .5) / 200000; rows.append((M, (num ** (M + 1)).mean() / (num ** M).mean() / 2, (M + 1) / (2 * M + 4)))
direct = [grid(M, 0, 60)[2] for M in (0, 1, 3, 10)]
report("records alone cannot tame speeds", all(abs(a - b) < 1e-4 for _, a, b in rows) and all(abs(d - r[2]) < 2e-3 for d, r in zip(direct, rows)),
       "trust after " + ", ".join(f"{M}: {a:.3f}" for M, a, _ in rows) + "; limit 1/2. Turns alone would give " + ", ".join(f"{(2 * M + 1) / (2 * M + 4):.3f}" for M, *_ in rows))


# 3. No finite record does better: its agreement with extreme boosts levels off above zero.
def spin(n, e): d = np.arange(n) - (n - 1) / 2; a = np.exp(d * e - d.max() * e); return a.sum() ** 2 / (n * (a ** 2).sum())
tail = [(n, spin(n, 60.)) for n in (2, 4, 16, 64)]
report("every finite record has a blind side", all(abs(v - 1 / n) < 1e-9 for n, v in tail), "agreement with an endless boost: " + ", ".join(f"{v:.4f} at capacity {n}" for n, v in tail))

# 4. A top speed helps, but the records needed grow with it.
need = []
for top in (5, 10, 20):
    M = next(m for m in range(1, 400) if grid(m, 0, top, (60, 20, 600))[2] > .75); need.append((top, M, 2 * top / np.log(2)))
report("a top speed would work, at a price", need[0][1] < need[1][1] < need[2][1] and abs((need[2][1] - need[1][1]) / (20 / np.log(2)) - 1) < .25, "; ".join(f"top rapidity {a}: {b} records for trust 3/4 (estimate 2 top/ln 2 = {c:.0f})" for a, b, c in need))

# 5. Clocks: match chance per tick falls without limit, so any clock removes the problem.
e = np.linspace(.01, 3, 60); c = (np.arange(20000) + .5) / 10000 - 1
mc = np.array([(np.log(np.cosh(x) + np.sinh(x) * c) - (np.cosh(x) + np.sinh(x) * c) + 1).mean() for x in e])
z = [grid(0, 1, top)[1] for top in (8, 16, 40)]
report("clocks tame speeds", np.abs(mc - clock(e)).max() < 1e-3 and np.ptp(z) < 1e-2 * z[0], f"one tick: mean square rapidity {z[0]:.3f}, {z[1]:.3f}, {z[2]:.3f} whatever the top speed (8, 16, 40)")

# 6. With clocks, turns and speeds both shrink as records are added.
out = [(M, T) + grid(M, T, 40) for M, T in ((100, 10), (1000, 10), (1000, 1000), (10000, 10))]
ok = all(abs(a * M / 6 - 1) < .12 and abs(b / (3 / (M / 2 + T / 3)) - 1) < .12 and f > .9 for M, T, a, b, f in out)
report("turns and tides shrink together", ok, "; ".join(f"{M} records, {T} ticks: turn^2 {a:.2e}, speed^2 {b:.2e}, trust {f:.4f}" for M, T, a, b, f in out))

# 7. The size of real tides. A 1 m loop at the Earth's surface is far from matched to within its own spread.
lp, G_, c_, ME, RE = 1.616e-35, 6.674e-11, 2.998e8, 5.972e24, 6.371e6
curvature = G_ * ME / (c_ ** 2 * RE ** 3)                     # 1/m^2; tide over a loop of size L is about curvature * L^2
tide, spread = curvature * 1.0, 4 * lp; records = 1 / (4 * np.log(2) * lp ** 2)
cross = (4 * lp / curvature) ** (1 / 3)
report("matching cannot explain why tides are small", tide / spread > 1e10 and records * tide ** 2 / 4 > 1e20 and 1e-5 < cross < 1e-3,
       f"1 m loop: tide {tide:.0e}, spread {spread:.0e}; log chance of being found matched -{records * tide ** 2 / 4:.0e}; the two are equal near {cross * 1e3:.1f} mm")

# 8. What matching does explain: if a loop has some other value, the records home in on that value.
h0 = np.array([.02, -.01, .03, .015, .01, -.02]); M = 20000; s = np.sqrt(2 / M); L = 1 / np.sqrt(2)
gen = np.einsum("a,aij->ij", (h0[3:] - 1j * h0[:3]) / 2, S); w, v = np.linalg.eig(gen); H0 = v @ np.diag(np.exp(w)) @ np.linalg.inv(v)
pts = []
for _ in range(20000):
    x = h0 + s * 3 * rng.uniform(-1, 1, 6); g = np.einsum("a,aij->ij", (x[3:] - 1j * x[:3]) / 2, S); z = np.sqrt(-np.linalg.det(g) + 0j)
    h = np.cosh(z) * np.eye(2) + np.sinh(z) / z * g; d = np.linalg.inv(H0) @ h
    F = abs(np.trace(d)) ** 2 / (2 * np.trace(d.conj().T @ d).real); pts.append((F ** M, x))
wt = np.array([p for p, _ in pts]); X = np.array([x for _, x in pts]); mean = (wt[:, None] * X).sum(0) / wt.sum(); sd = np.sqrt((wt[:, None] * (X - mean) ** 2).sum(0) / wt.sum())
report("records make a value sharp, whatever it is", np.abs(mean - h0).max() < .15 * np.abs(h0).max() and np.abs(sd / s - 1).max() < .15, f"true value recovered to {np.abs(mean - h0).max():.0e}, spread {sd.mean():.4f} against sqrt(2/M) = {s:.4f}")