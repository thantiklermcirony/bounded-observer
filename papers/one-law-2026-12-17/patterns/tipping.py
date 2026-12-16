"""Is tipping the place where the one law changes its sign?

The law is x' = 1 - k x^2. Read upside down, y = 1/x, it is y' = k - y^2, the textbook equation near a tipping point.
So k, the distance to the edge, is also the sign of the law, and four readings in a row,
    N = (a-c)(b-d) / ((a-b)(c-d)),
should lie above 4 before the edge, be 4 on it, and lie below 4 beyond it. That holds exactly for the textbook equation.
Real systems only look like it close to the edge. This script asks how close is close enough, and how much noise it bears.

WRITTEN DOWN BEFORE THE FIRST RUN, 16 December 2026 (chance we gave each in brackets)
  T1  In all four models N is above 4 at every stress up to 10% before the edge, and below 4 up to 10% beyond it. [90%]
  T2  Three stresses, 20%, 15% and 10% before the edge, foretell the edge within 3% in all four models. [70%]
  T3  Beyond the edge four readings foretell when the fall is over, within 20%, in all four models. [50%]
  T4  If every reading is off by 1% of the push, one set of four picks the wrong side of 4 more than one time in five,
      10% before the edge. So one set of four is of little use in practice. [80%]
  T5  Twelve readings, fitted together, pick the right side at least 19 times in 20 under the same noise. [60%]
Everything here is a model. Run: python tipping.py (numpy, scipy). A file name after it saves the first table for the page.
"""
import json, sys
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import brentq, least_squares

rng = np.random.default_rng(20261216)

# Four textbook models. Each: the rate of change f(y, s) under stress s, where to look for the rest state, which way it falls
MODELS = {
    "fishing":  dict(f=lambda y, s: y * (1 - y) - s, box=(1e-3, 2.0), top=True, about="growth to a limit, with a fixed catch"),
    "grazing":  dict(f=lambda y, s: y * (1 - y / 10) - s * y ** 2 / (y ** 2 + 1), box=(0.05, 12.0), top=True, about="after May 1977, plants under grazing"),
    "lake":     dict(f=lambda y, s: s - y + y ** 8 / (y ** 8 + 1), box=(1e-3, 2.5), top=False, about="after Carpenter, Ludwig and Brock 1999, phosphorus in a lake"),
    "ocean":    dict(f=lambda y, s: s - y * (1 + 6.2 * (1 - y) ** 2), box=(1e-3, 1.6), top=False, about="after Stommel 1961, salt in an ocean current"),
}


def rests(m, s, n=6001):
    """All places where the model stands still under stress s, with the slope there."""
    y = np.linspace(*m["box"], n); v = m["f"](y, s); out = []
    for i in np.flatnonzero(np.sign(v[:-1]) * np.sign(v[1:]) < 0):
        r = brentq(m["f"], y[i], y[i + 1], args=(s,), xtol=1e-14); h = 1e-6 * max(1, abs(r))
        out.append((r, (m["f"](r + h, s) - m["f"](r - h, s)) / (2 * h)))
    return out


def good(m, s):
    """The rest state that is about to be lost: the highest one if the fall is downwards, the lowest if upwards."""
    r = [q for q in rests(m, s) if q[1] < 0]
    if not r: return None
    return max(r) if m["top"] else min(r)


def edge(m, lo, hi):
    """The stress at which that rest state disappears: follow it in small steps, then halve the last step until it is found.
    (In the very first run this took an ordinary shift of the rest state for the fall, and gave wrong edges for two models.)"""
    s, last, step = lo, good(m, lo)[0], (hi - lo) / 400
    while step > 1e-10:
        g = good(m, s + step)
        if g is not None and abs(g[0] - last) < 0.15 * abs(last): s, last = s + step, g[0]
        else: step /= 2
    return s, last


def run(m, s, y0, t):
    """The model from y0 on. Nothing can be less than nothing, so it stops at zero (the fishing model would run on below)."""
    gone = lambda u, y: y[0] - 1e-9
    gone.terminal = True
    sol = solve_ivp(lambda u, y: m["f"](y, s), (0, t[-1]), [y0], t_eval=t, rtol=1e-9, atol=1e-11, method="LSODA", events=gone)
    return np.concatenate([sol.y[0], np.zeros(len(t) - len(sol.t))])


def four(v): a, b, c, d = v; return (a - c) * (b - d) / ((a - b) * (c - d))


def fit_N(t, v):
    """Fit the law itself, y = (p + q e) / (1 + w e) with e = exp(-r t), or its turning twin, and give N for a step of `gap`.
    Both are one formula in L = r^2: three numbers for the lens and one for the speed."""
    t0, tm = t[0], t[-1] - t[0]; u = (t - t0) / tm; lo, hi = v.min(), v.max(); z = (v - lo) / (hi - lo)

    def C(L): return np.cosh(np.sqrt(L) * u) if L >= 0 else np.cos(np.sqrt(-L) * u)

    def S(L):
        if abs(L) < 1e-12: return u
        return np.sinh(np.sqrt(L) * u) / np.sqrt(L) if L > 0 else np.sin(np.sqrt(-L) * u) / np.sqrt(-L)

    def miss(p):
        L, a, b, c = p; den = C(L) + c * S(L)
        den = np.where(np.abs(den) < 1e-6, 1e-6, den)
        return (a * C(L) + b * S(L)) / den - z

    best = None
    for L0 in (9.0, 2.0, 0.2, -0.2, -2.0, -5.0):
        r = least_squares(miss, [L0, z[0], z[-1], 0.3], max_nfev=400)
        if best is None or r.cost < best.cost: best = r
    return best.x[0] / tm ** 2     # this is r^2 / 4 in the model's own time: the k of the law


STRESS0 = {"fishing": (0.05, 0.6), "grazing": (1.8, 3.4), "lake": (0.2, 0.9), "ocean": (0.6, 1.6)}


def k_of(N, gap):
    """The k of the law from N, since N = 4 cosh^2(sqrt(k) gap) before the edge and 4 cos^2(sqrt(-k) gap) beyond it."""
    r = np.sqrt(max(N, 0)) / 2
    return (np.arccosh(r) / gap) ** 2 if r >= 1 else -(np.arccos(r) / gap) ** 2


def over_at(v, gap):
    """Beyond the edge: four readings fix the law, and the law says when it runs off. Time counted from the first reading."""
    w = np.sqrt(-k_of(four(v), gap)); z = np.tan(w * gap * (np.arange(4) - 1.5))
    # the lens y = (p z + q) / (u z + 1), through the first three readings, has its infinity at z = -1/u
    M = np.array([[z[i], 1, -v[i] * z[i]] for i in range(3)]); p, q, u = np.linalg.solve(M, v[:3])
    end = np.arctan(-1 / u) / w
    while end < 1.5 * gap: end += np.pi / w
    return end + 1.5 * gap


if __name__ == "__main__":
    import functools, builtins
    print = functools.partial(builtins.print, flush=True)
    print("1. N BEFORE AND BEYOND THE EDGE. Four readings of one return after a push, always the same time apart\n")
    heads = [-0.20, -0.15, -0.10, -0.05, -0.02, 0.0, 0.02, 0.05, 0.10]
    print("   model      edge at  " + "".join(f"{100 * h:+7.0f}%" for h in heads))
    keep, ok1 = {}, True
    for name, m in MODELS.items():
        sc, yc = edge(m, *STRESS0[name]); far = good(m, 0.8 * sc); gap = 0.5 / abs(far[1]); push = 0.25 * (yc - far[0]); Ns = []
        for h in heads:
            g = good(m, sc * (1 + h)) if h < 0 else None
            Ns.append(four(run(m, sc * (1 + h), (g[0] + push) if h < 0 else yc - push, gap * np.arange(4))))
        keep[name] = (sc, yc, gap, push, Ns); print(f"   {name:9s} {sc:8.4f}  " + "".join(f"{x:8.3f}" for x in Ns))
        ok1 &= all(x > 4 for x, h in zip(Ns, heads) if h < 0) and all(x < 4 for x, h in zip(Ns, heads) if h > 0)
    print("   T1", "PASSED" if ok1 else "FAILED")
    if len(sys.argv) > 1: json.dump(dict(stress=heads, N={k: list(map(float, v[4])) for k, v in keep.items()}), open(sys.argv[1], "w"))

    print("\n2. WHERE IS THE EDGE? Foretold from three stresses, 20%, 15% and 10% before it: k falls on a straight line to zero")
    ok2 = True
    for name, (sc, yc, gap, push, Ns) in keep.items():
        s = sc * (1 + np.array(heads[:3])); slope, at0 = np.polyfit(s, [k_of(x, gap) for x in Ns[:3]], 1); told = -at0 / slope
        ok2 &= abs(told / sc - 1) < 0.03; print(f"   {name:9s} foretold {told:.4f}, true {sc:.4f}, off by {100 * (told / sc - 1):+.1f}%")
    print("   T2", "PASSED" if ok2 else "FAILED")

    print("\n3. BEYOND THE EDGE: WHEN IS THE FALL OVER? Four early readings, against the moment half of the fall is done")
    ok3 = True
    for name, (sc, yc, gap, push, Ns) in keep.items():
        m, line = MODELS[name], []
        for h in (0.02, 0.05, 0.10):
            s = sc * (1 + h); t = np.linspace(0, 400 * gap, 40001); y = run(m, s, yc - push, t)
            new = y[-1]
            half = t[np.argmax((y < (yc + new) / 2) if m["top"] else (y > (yc + new) / 2))]
            told = over_at(run(m, s, yc - push, gap * np.arange(4)), gap); line.append((h, told, half, told / half - 1))
        ok3 &= abs(line[1][3]) < 0.20
        print(f"   {name:9s} " + "   ".join(f"{100 * h:.0f}% beyond: foretold {a / gap:5.1f}, true {b / gap:5.1f} steps ({100 * e:+.0f}%)" for h, a, b, e in line))
    print("   T3 (judged at 5% beyond)", "PASSED" if ok3 else "FAILED")

    print("\n4. WITH NOISE. Every reading off by 1% of the push, 10% before the edge, 400 tries. How often is N on the wrong side of 4?")
    w4, w5 = [], []
    for name, (sc, yc, gap, push, Ns) in keep.items():
        m, s = MODELS[name], 0.9 * sc; y0 = good(m, s)[0] + push; sd = 0.01 * abs(push); wrong = {}
        for k in (1, 2, 3, 4, 6):
            v = run(m, s, y0, k * gap * np.arange(4)); wrong[k] = np.mean([four(v + sd * rng.standard_normal(4)) < 4 for _ in range(400)])
        t = gap * np.arange(12); v = run(m, s, y0, t); bad = np.mean([fit_N(t, v + sd * rng.standard_normal(12)) < 0 for _ in range(400)])
        w4.append(wrong[1]); w5.append(bad)
        print(f"   {name:9s} one set of four: {100 * wrong[1]:.0f}%; with the readings 2, 3, 4, 6 times further apart: "
              + ", ".join(f"{100 * wrong[k]:.0f}%" for k in (2, 3, 4, 6)) + f" | twelve readings fitted together: {100 * bad:.0f}%")
    print("   T4", "PASSED" if min(w4) > 0.20 else "FAILED", "  T5", "PASSED" if max(w5) <= 0.05 else "FAILED")

    print("\n5. ADDED AFTERWARDS: THE RESCUE WINDOW IS A TURN. Fishing model: the catch jumps beyond the edge and is taken back later")
    print("   formula   (rm/2) t = arctan(ri/rm) + arctan(rR/rm)   so   tan(rm t/2) = (a + b)/(1 - a b), a = ri/rm, b = rR/rm: the minus law")
    for before, beyond, back in ((-0.20, 0.10, -0.20), (-0.10, 0.10, -0.15), (-0.30, 0.05, -0.05)):
        m, sc = MODELS["fishing"], 0.25; rate = lambda h: 2 * np.sqrt(abs(h) / 4)      # the return rate, and beyond the edge its mirror
        ri, rm, rR = rate(before), rate(beyond), rate(back); a, b = ri / rm, rR / rm
        told = 2 / rm * (np.arctan(a) + np.arctan(b)); law = (a + b) / (1 - a * b); lo, hi = 0.0, 200.0
        for _ in range(50):         # the truth: the last moment at which taking the catch back still saves the stock
            mid = (lo + hi) / 2; y = run(m, sc * (1 + beyond), good(m, sc * (1 + before))[0], np.array([0, mid]))[-1]
            if y > 0 and run(m, sc * (1 + back), y, np.array([0, 4000.0]))[-1] > 0.4: lo = mid
            else: hi = mid
        print(f"   from {100 * before:+.0f}% to {100 * beyond:+.0f}% and back to {100 * back:+.0f}%: formula {told:.3f}, tried out {lo:.3f}, tan(rm t/2) = {np.tan(rm * lo / 2):+.4f}, minus law {law:+.4f}")
