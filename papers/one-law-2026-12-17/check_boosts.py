"""Checks for BOOSTS_COME_HOME.md. Run: python check_boosts.py (needs numpy)."""
import itertools
import numpy as np

rng = np.random.default_rng(31)
S = np.array([[[1, 0], [0, 1]], [[0, 1], [1, 0]], [[0, -1j], [1j, 0]], [[1, 0], [0, -1]]], complex)
eta = np.diag([1., -1, -1, -1])


def report(name, ok, detail):
    print(f"{'PASS' if ok else 'FAIL'}  {name}: {detail}", flush=True)
    assert ok, name


def power(h, p):
    w, v = np.linalg.eigh(h); return (v * w ** p) @ v.conj().T


def observer(r):
    """A unit u with det 1 from a rapidity vector r."""
    s = np.linalg.norm(r); n = r / s if s else r
    return np.cosh(s) * S[0] + np.sinh(s) * np.einsum("a,aij->ij", n, S[1:])


def boost(u, v):
    """The pure boost taking observer u to observer v: B u B^dagger = v."""
    a, b = power(u, .5), power(u, -.5); return a @ power(b @ v @ b, .5) @ b


def relay(u, v):
    """The same step as each observer describes its own record."""
    return power(v, -.5) @ boost(u, v) @ power(u, .5)


def loop(us):
    L = np.eye(2)
    for u, v in zip(us, us[1:] + us[:1]): L = relay(u, v) @ L
    return L


def lorentz():
    a = rng.normal(size=(2, 2)) + 1j * rng.normal(size=(2, 2)); return a / np.sqrt(np.linalg.det(a) + 0j)


rap = lambda u, v: np.arccosh(max(1, np.trace(np.linalg.inv(u) @ v).real / 2))
vec = lambda X: np.array([np.trace(X @ s).real / 2 for s in S])
herm = lambda x: np.einsum("a,aij->ij", x, S)

# 1. Any round trip through moving observers comes home as a pure turn.
err = 0; top = 0
for _ in range(300):
    us = [observer(rng.normal(size=3)) for _ in range(rng.integers(3, 7))]; L = loop(us)
    err = max(err, np.abs(L @ L.conj().T - np.eye(2)).max()); top = max(top, abs(np.trace(L)))
single = np.trace(boost(observer(np.zeros(3)), observer(np.array([1., 0, 0])))).real
report("boosts come home as turns", err < 1e-8 and top <= 2 + 1e-9, f"300 round trips: largest value {top:.4f}, never above 2; the open step alone would give {single:.3f}")


# 2. The turn equals the area enclosed in hyperbolic space.
def area(a, b, c):
    x, y, z = rap(b, c), rap(c, a), rap(a, b); ang = []
    for p, q, r in ((x, y, z), (y, z, x), (z, x, y)):
        ang.append(np.arccos(np.clip((np.cosh(q) * np.cosh(r) - np.cosh(p)) / (np.sinh(q) * np.sinh(r)), -1, 1)))
    return np.pi - sum(ang)


worst = 0
for _ in range(200):
    t = [observer(.8 * rng.normal(size=3)) for _ in range(3)]
    worst = max(worst, abs(2 * np.arccos(np.clip(np.trace(loop(t)).real / 2, -1, 1)) - area(*t)))
v, w = np.array([1e-2, 0, 0]), np.array([0, 1e-2, 0])
small = 2 * np.arccos(np.trace(loop([observer(np.zeros(3)), observer(v), observer(w)])).real / 2)
report("the turn is hyperbolic area", worst < 1e-6 and abs(small / (.5e-4) - 1) < 1e-3, f"largest mismatch {worst:.0e}; for small speeds v, w at right angles the turn is {small / 1e-4:.4f} v w")

# 3. Rules 1 and 2 hold for the whole web, and every moving observer finds the same loop values.
pts = [observer(.9 * rng.normal(size=3)) for _ in range(7)]
trips = [loop([pts[0], pts[i], pts[j]]) for i in range(1, 7) for j in range(1, 7) if i != j]
M = np.array([[np.trace(a.conj().T @ b) for b in trips] for a in trips])
g = lorentz(); moved = [g @ p @ g.conj().T for p in pts]
shift = max(abs(np.trace(loop([pts[0], pts[i], pts[j]]) @ loop([pts[0], pts[k], pts[j]])) - np.trace(loop([moved[0], moved[i], moved[j]]) @ loop([moved[0], moved[k], moved[j]]))) for i, j, k in itertools.permutations(range(1, 5), 3))
report("the rules hold with exact relativity", np.linalg.eigvalsh(M).min() > -1e-9 and shift < 1e-6, f"least chance {abs(np.linalg.eigvalsh(M).min()):.0e}; loop values change by {shift:.0e} when everyone is boosted")


# 4. Turns alone fix relative speeds: four observers, six relative speeds.
def values(x):
    r = np.concatenate([[0, 0, x[0]], [0, x[1], x[2]], x[3:6]]).reshape(3, 3); p = [observer(np.zeros(3))] + [observer(a) for a in r]
    T = [loop([p[0], p[i], p[j]]) for i, j in ((1, 2), (2, 3), (3, 1))]
    return np.array([np.trace(t).real for t in T] + [np.trace(T[a] @ T[b]).real for a, b in ((0, 1), (1, 2), (2, 0))])


def solve(target, x):
    for _ in range(200):
        f = values(x) - target
        if np.abs(f).max() < 1e-13: break
        J = np.array([(values(x + 1e-6 * e) - values(x - 1e-6 * e)) / 2e-6 for e in np.eye(6)]).T
        x = x - np.linalg.lstsq(J, f, rcond=None)[0]
    return x


true = np.array([.9, .7, -.4, .8, -.5, .6]); J = np.array([(values(true + 1e-5 * e) - values(true - 1e-5 * e)) / 2e-5 for e in np.eye(6)]).T
sv = np.linalg.svd(J, compute_uv=False); back = solve(values(true), true + .05 * rng.normal(size=6))
report("relative speeds recovered from turns", sv[-1] > 1e-4 and np.abs(back - true).max() < 1e-6, f"all 6 speeds and directions fixed locally; recovered to {np.abs(back - true).max():.0e} from a nearby guess")


# 5. Bounded hearing and exact relativity: possible when each observer has its own motion.
def far(a, b):
    (x, u), (y, v) = a, b; d = y - x; out = rap(u, v)
    for w in (u, v): t = vec(w) @ eta @ d; out += np.sqrt(max(2 * t * t - d @ eta @ d, 0))
    return out


def hears(obs, k=4):
    D = np.array([[far(a, b) if a is not b else np.inf for b in obs] for a in obs]); return np.sort(np.argsort(D, 1)[:, :k], 1)


obs = [(2 * rng.normal(size=4), observer(.8 * rng.normal(size=3))) for _ in range(40)]
def move(o, g, s): return [(vec(g @ herm(x) @ g.conj().T) + s, g @ u @ g.conj().T) for x, u in o]
same = all((hears(obs) == hears(move(obs, lorentz(), rng.normal(size=4)))).all() for _ in range(5))
vol = lambda c: np.pi * (np.sinh(2 * c) - 2 * c)
report("bounded hearing can respect relativity", same, f"40 moving observers each hear their nearest 4: same web for every frame. Without own motion, places within one tick: {vol(2):.0f}, {vol(5):.0e}, {vol(10):.0e} as faster ones are included")


# 6. Curvature can boost too (tides). Carried records stay within rule 2; translated descriptions do not.
def curved(us, H):
    """Round trip in which the last link also applies the curvature H."""
    L = np.eye(2)
    for i, (u, v) in enumerate(zip(us, us[1:] + us[:1])):
        h = H if i == len(us) - 1 else np.eye(2); w = h @ u @ h.conj().T
        L = power(v, -.5) @ boost(w, v) @ h @ power(u, .5) @ L
    return L


H = power(observer(np.array([.2, 0, 0])), .5); rest = [observer(np.zeros(3))] * 3; mov = [observer(np.array(a)) for a in ([0., 0, 0], [0, .8, 0], [.5, .8, 0])]
seen_rest = np.abs(curved(rest, H) - loop(rest)).max(); seen_mov = np.abs(curved(mov, H) - loop(mov)).max()
bound = max(np.abs(L @ L.conj().T - np.eye(2)).max() for L in (curved([observer(rng.normal(size=3)) for _ in range(4)], lorentz()) for _ in range(100)))
report("tides: carried records obey the rules, but need motion to see them", bound < 1e-7 and np.trace(H).real > 2 and seen_rest < 1e-12 and seen_mov > 1e-2,
       f"translation value {np.trace(H).real:.4f} (above 2); carried loop changes by {seen_rest:.0e} for observers at rest, {seen_mov:.3f} for moving ones")