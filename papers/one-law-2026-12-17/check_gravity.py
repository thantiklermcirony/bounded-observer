"""Checks for WHY_GRAVITY.md. Run: python check_gravity.py (needs numpy). Units: hbar = c = k = 1."""
import numpy as np

rng = np.random.default_rng(3)


def report(name, ok, detail):
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}")
    assert ok, name


def entropy(r):
    w = np.linalg.eigvalsh(r); w = w[w > 1e-13]
    return float(-(w * np.log(w)).sum())


# 1. Holding a record P leaves room W(P): capacity falls by exactly the surprise of P.
n, m = 12, 3
q, _ = np.linalg.qr(rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n)))
P = q[:, :m] @ q[:, :m].conj().T
left = entropy(P / m); surprise = -np.log(np.trace(P).real / n)
best = 0
for _ in range(200):
    g = P @ (rng.normal(size=(n, n)) + 1j * rng.normal(size=(n, n))); r = g @ g.conj().T
    best = max(best, entropy(r / np.trace(r).real))
report("content costs capacity", abs(left - (np.log(n) - surprise)) < 1e-12 and best <= left + 1e-12,
       f"capacity log {n} falls to log {m}; loss {np.log(n) - left:.4f} = surprise {surprise:.4f}")

# 2. Fewer charts can then be met within r relays.
eps = 0.2; reach = [[int((1 + np.log(c) / eps) ** r) for r in (1, 2, 3, 4)] for c in (n, m)]
report("content cuts what can be met", all(b < a for a, b in zip(*reach)), f"upper limits after 1..4 relays: {reach[0]} without, {reach[1]} with")

# 3. A chart with no record, split into content of cost K and the rest: content is thermal exactly
#    when the room left to the rest falls as exp(-K).
K = np.array([0, 1, 1, 2, 3]); rest = 2 ** (6 - K); tot = rest.sum()
p = rest / tot
thermal = 2.0 ** -K / (2.0 ** -K).sum()
report("thermal content means shrinking edge", np.abs(p - thermal).max() < 1e-15, f"edge sizes {rest.tolist()} give chances {np.round(p, 3).tolist()}")

# 4. Geometry: at fixed volume, the edge of a small ball falls short by (4 pi/15) l^4 (R/2).
rows = []
for a in (10.0, 30.0, 100.0):
    lo, hi = 0.0, 1.0
    for _ in range(200):
        x = (lo + hi) / 2
        lo, hi = (x, hi) if 2 * np.pi * a ** 3 * (x - np.sin(x) * np.cos(x)) < 4 * np.pi / 3 else (lo, x)
    dA = 4 * np.pi * (a ** 2 * np.sin(lo) ** 2 - 1)
    rows.append(dA / (-(4 * np.pi / 15) * 0.5 * 6 / a ** 2))
report("missing edge measures curvature", abs(rows[2] - 1) < 1e-3 and abs(rows[2] - 1) < abs(rows[0] - 1), f"ratio to formula, curvature shrinking: {np.round(rows, 5).tolist()}")

# 5. Content: 2 pi times the integral of (l^2 - r^2)/(2 l) over the ball is 2 pi (4 pi/15) l^4.
N = 200000; r = (np.arange(N) + 0.5) / N
I = (4 * np.pi * r ** 2 * (1 - r ** 2) / 2).mean()
report("cost of content in a small ball", abs(I - 4 * np.pi / 15) < 1e-9, f"{I:.6f} = 4 pi/15; so G00/(4G) = 2 pi T00, that is G00 = 8 pi G T00")


# 6. de Sitter: a mass M shrinks the horizon by 2 pi l M, so its weight is exp(-2 pi l M).
def horizon(M, l=1.0):                                     # G = 1; outer root of 1 - 2M/r - r^2/l^2
    z = np.roots([-1 / l ** 2, 0, 1, -2 * M]); return max(z[abs(z.imag) < 1e-6].real)


ratio = [np.pi * (1 - horizon(M) ** 2) / (2 * np.pi * M) for M in (1e-2, 1e-3, 1e-4)]
report("de Sitter horizon pays for a mass", abs(ratio[2] - 1) < 1e-3 and abs(ratio[2] - 1) < abs(ratio[0] - 1), f"entropy lost / (2 pi l M) = {np.round(ratio, 5).tolist()}")

# 7. No record may weigh less than one: a largest mass exists. First-order estimate against the exact value.
linear, exact = 0.5, 1 / (3 * np.sqrt(3))
ok = np.isreal(horizon(exact * 0.999)) and np.sum(np.abs(np.roots([-1, 0, 1, -2 * exact * 1.001]).imag) > 1e-6) == 2
report("largest content", ok and linear / exact < 3, f"first-order limit {linear:.3f} l/G, exact limit {exact:.3f} l/G: right order, not exact")

# 8. Size of the largest chart for the measured expansion (H0 = 67.4 km/s/Mpc, dark energy share 0.685).
H = 67.4e3 / 3.0857e22 * np.sqrt(0.685); G, hb, c = 6.6743e-11, 1.054572e-34, 2.997925e8
S = np.pi * c ** 5 / (G * hb * H ** 2)
report("capacity of our horizon", 1e122 < S < 1e123, f"log n = {S:.1e} if dark energy is constant")
