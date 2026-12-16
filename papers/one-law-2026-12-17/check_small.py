"""Checks for WHY_CURVATURE_IS_SMALL.md. Run: python check_small.py (needs numpy)."""
import numpy as np

rng = np.random.default_rng(71)
lp, G, c = 1.616e-35, 6.674e-11, 2.998e8


def report(name, ok, detail):
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}", flush=True)
    assert ok, name


def evolve(H, t):
    w, v = np.linalg.eigh(H); return (v * np.exp(-1j * w * t)) @ v.conj().T


def proj(n, k):
    q, _ = np.linalg.qr(rng.normal(size=(n, k)) + 1j * rng.normal(size=(n, k))); return q @ q.conj().T


# 1. A constant added to all energies changes no chance between records and no echo.
n = 8; A = rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)); H = (A + A.conj().T) / 2; worst = 0
for _ in range(200):
    P, Q, R = proj(n, 2), proj(n, 3), proj(n, 1); t, s, shift = rng.uniform(0, 3, 3) * (1, 1, 1e3)
    def chance(K):
        U, V = evolve(K, t), evolve(K, s); X = R @ V @ Q @ U @ P; return np.trace(X @ X.conj().T).real / np.trace(P).real
    worst = max(worst, abs(chance(H) - chance(H + shift * np.eye(n))))
psi = proj(n, 1); both = lambda K: abs(np.trace(psi @ (evolve(K, .05) + evolve(K, .15)))) ** 2 / 4
gap = abs(both(H) - both(H + 20 * np.eye(n)))
report("a constant energy is not a fact", worst < 1e-9 and gap > 1e-3, f"200 chances change by at most {worst:.0e}; it shows only when trips of different extent are compared ({gap:.2f})")


# 2. Curvature times size squared = 15 times the fraction of capacity in use (small balls).
def sphere_ball(a, V):
    """Area of a ball of volume V in a 3-sphere of radius a."""
    lo, hi = 0., np.pi * a / 2
    for _ in range(200):
        m = (lo + hi) / 2; x = m / a
        if 2 * np.pi * a ** 3 * (x - np.sin(x) * np.cos(x)) < V: lo = m
        else: hi = m
    return 4 * np.pi * (a * np.sin(lo / a)) ** 2


rows = []
for a in (5., 10., 20.):
    lost = 1 - sphere_ball(a, 4 * np.pi / 3) / (4 * np.pi); rows.append((3 / a ** 2) / (15 * lost))      # G00 = 3/a^2, r = 1
report("curvature is the fraction of capacity in use", abs(rows[-1] - 1) < 3e-3 and abs(rows[2] - 1) < abs(rows[0] - 1), f"G00 r^2 / (15 x fraction lost) = {', '.join(f'{r:.4f}' for r in rows)} as the ball gets smaller against the curvature")

# 3. How little of their room real things use.
things = {"1 m of stuff as dense as the Earth is on the whole": (5514, 1.), "the Earth": (5514, 6.371e6), "the Sun": (1408, 6.957e8), "an atomic nucleus": (2.3e17, 5e-15), "a neutron star": (5e17, 1.2e4)}
frac = {k: 8 * np.pi * G * d / c ** 2 * r ** 2 / 15 for k, (d, r) in things.items()}
report("contents use little of their room", max(frac.values()) < .2 and frac["the Earth"] < 1e-9, "; ".join(f"{k} {v:.0e}" for k, v in frac.items()))

# 4. Holding content bounds a positive cosmological constant, without fixing it.
held, lam = 1.2e103, 1.1e-52 * lp ** 2; top = 3 * np.pi / held
report("what we hold bounds Lambda", lam < top and 3 * np.pi / lam > 1e122, f"bound {top:.0e}, observed {lam:.0e} in Planck units: true by a factor of {top / lam:.0e}. Full capacity {3 * np.pi / lam:.1e}")

# 5. The bound is one-sided: negative curvature leaves any amount of edge.
r = np.linspace(.01, 10, 1000); pos, neg = 4 * np.pi * np.sin(np.minimum(r, np.pi)) ** 2, 4 * np.pi * np.sinh(r) ** 2
report("no bound for negative curvature", pos.max() <= 4 * np.pi + 1e-9 and neg.max() > 1e8, f"largest edge at unit curvature: {pos.max() / (4 * np.pi):.2f} x 4 pi if positive, {neg.max() / (4 * np.pi):.0e} x and growing if negative")

# 6. Empty space can still carry tides, which use no room at this order.
S = np.array([[[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex); E = np.diag([.1, -.1, 0.])
echo = []
for d in np.eye(3):
    b = E @ d; x = np.linalg.norm(b); P = np.eye(2) if x == 0 else np.cosh(x) * np.eye(2) + np.sinh(x) / x * np.einsum("a,aij->ij", b, S); echo.append(np.trace(P).real - 2)
report("empty space can still have tides", abs(np.trace(E)) < 1e-15 and max(echo) > 5e-3, f"a gravitational wave: contents 0, echo above rest {max(echo):.3f}")

# 7. Spread of the cosmological constant: two counting rules.
L = 1.4e26; ours, everp = 4 * lp / L ** 3, 1 / L ** 2
report("steady or wandering dark energy", ours / everp < 1e-59, f"relative wander {ours / everp:.0e} if every size has its own frame; of order 1 if volume is counted point by point")
