"""Checks for ONE_AREA.md. Run: python check_one_area.py (needs numpy)."""
import numpy as np

rng = np.random.default_rng(97)


def report(name, ok, detail):
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}", flush=True)
    assert ok, name


def dirs(n, d=3): v = rng.normal(size=(n, d)); return v / np.linalg.norm(v, axis=1)[:, None]


# 1. A regular grid: the number of links cut depends on how the surface is tilted, not only on its area.
tilt = {"flat": (0, 0, 1), "edge-on": (0, 1, 1), "corner-on": (1, 1, 1)}
grid = {k: np.abs(np.array(v)).sum() / np.linalg.norm(v) for k, v in tilt.items()}
report("a regular grid has no single area", max(grid.values()) / min(grid.values()) > 1.7, "links cut per unit area: " + ", ".join(f"{k} {v:.3f}" for k, v in grid.items()))

# 2. Links scattered alike in every place and direction: cuts = density x mean length x area / 2, for any surface.
N, box = 4_000_000, 10.; a = rng.random((N, 3)) * box; L = rng.exponential(.25, N); b = a + dirs(N) * L[:, None]; lam = N / box ** 3; mean = lam * L.mean() / 2
mid = np.full(3, box / 2); inside = lambda p, r: ((p - mid) ** 2).sum(1) < r * r
out = {}
for k, v in tilt.items():                                     # a disc of radius 3 with this tilt
    v = np.array(v) / np.linalg.norm(v); s, t = (a - mid) @ v, (b - mid) @ v; c = s * t < 0
    x = a[c] + (b[c] - a[c]) * (s[c] / (s[c] - t[c]))[:, None]; out["disc, " + k] = inside(x, 3.).sum() / (np.pi * 9 * mean)
d = b - a                                                     # a sphere, counting both crossings of a link that passes through
A, B, C = (d ** 2).sum(1), 2 * ((a - mid) * d).sum(1), ((a - mid) ** 2).sum(1) - 4.; D = B * B - 4 * A * C; m = D > 0; q = np.sqrt(D[m])
out["sphere"] = sum((((-B[m] + e * q) / (2 * A[m]) > 0) & ((-B[m] + e * q) / (2 * A[m]) < 1)).sum() for e in (1, -1)) / (16 * np.pi * mean)
cube = 0
for ax in range(3):
    for face in (3., 7.):
        s, t = a[:, ax] - face, b[:, ax] - face; c = s * t < 0; x = a[c] + d[c] * (s[c] / (s[c] - t[c]))[:, None]; o = [i for i in range(3) if i != ax]
        cube += ((x[:, o] > 3) & (x[:, o] < 7)).all(1).sum()
out["cube"] = cube / (6 * 16 * mean)
report("an even web gives one area", all(abs(v - 1) < .015 for v in out.values()), "count / (area in steps): " + ", ".join(f"{k} {v:.4f}" for k, v in out.items()))

# 3. The same in curved space (a 3-sphere), with the same constant: so it follows area when curvature changes it.
rat = []
for alpha in (.3, .8, 1.3):
    p = dirs(N, 4); u = rng.normal(size=(N, 4)); u -= (u * p).sum(1)[:, None] * p; u /= np.linalg.norm(u, axis=1)[:, None]; l = .2
    amp, ph = np.hypot(p[:, 0], u[:, 0]), np.arctan2(u[:, 0], p[:, 0]); ok = np.abs(np.cos(alpha)) < amp; z = np.arccos(np.cos(alpha) / np.where(ok, amp, 9.)); n = 0
    for s in (1, -1):
        for k in (-1, 0, 1): x = ph + s * z + 2 * np.pi * k; n += (ok & (x > 0) & (x < l)).sum()
    rat.append(n / (N / (2 * np.pi ** 2) * l * 4 * np.pi * np.sin(alpha) ** 2 / 2))
report("the same constant in curved space", all(abs(x - 1) < .015 for x in rat), "count / (area in steps) for balls of size .3, .8, 1.3: " + ", ".join(f"{x:.4f}" for x in rat))

# 4. How sharp it is: the scatter of the count falls as one over the square root of the area.
cnt = []
for side in (1., 2., 4.):
    s, t = a[:, 2] - 5, b[:, 2] - 5; c = s * t < 0; x = (a[c] + d[c] * (s[c] / (s[c] - t[c]))[:, None])[:, :2]; g = np.histogram2d(x[:, 0], x[:, 1], bins=int(round(box / side)) if side < 4 else 2, range=[[0, box]] * 2 if side < 4 else [[1, 9]] * 2)[0]
    cnt.append((side, g.std() / g.mean(), 1 / np.sqrt(g.mean())))
report("the count is sharp for large areas", all(.4 < s / p < 1.7 for _, s, p in cnt), "; ".join(f"side {a_:.0f}: scatter {s:.4f}, expected {p:.4f}" for a_, s, p in cnt))

# 5. What would break it: links that know a direction.
n = dirs(400000); n[:, 2] *= 3; n /= np.linalg.norm(n, axis=1)[:, None]; r = np.abs(n[:, 2]).mean() / np.abs(n[:, 0]).mean()
report("a favoured direction breaks it", r > 1.5, f"cuts per area differ by a factor {r:.2f} between directions")
