"""Made-up yeast in the layout of the real files, to try out the judge before the real files are opened.

A day: a sample goes into fresh food, waits, grows slowly while few, faster while many, and slows at a ceiling. All numbers
are round guesses, drawn afresh for each made-up laboratory, and so are the dilutions and the number of days. Four kinds:
  honest   only the number of cells passes from one day to the next
  marked   a crowded, hungry day leaves a mark: the cells wait longer the next morning, so two things pass
  salted   only a salt day leaves a mark: the day after it the cells grow more slowly
  noisy    honest, but readings, pipettes and days are twice as unsteady, and every dilution has its own steady warmth
Run: python yeast_madeup.py <how many laboratories of each kind> [--show]        (numpy, scipy)
"""
import sys
import numpy as np
from yeast_test import judge, X0

CELLS = 7.2e6     # cells in a well at density 1: about 3.6e4 in a microlitre, 200 microlitres


def lab(rng, kind):
    g = dict(K=rng.uniform(1.5, 4), slow=rng.uniform(0.27, 0.34), fast=rng.uniform(0.38, 0.46), lag=rng.uniform(2, 4), nc=rng.uniform(0.002, 0.006), mark=rng.uniform(1.0, 2.0) if kind == "marked" else 0)

    def grow(x, yesterday, warm=0.0):
        x = np.maximum(x, 1e-12); lag = g["lag"] + g["mark"] * yesterday / g["K"]; T = 23 - lag; a, b = g["slow"] * (1 + warm), g["fast"] * (1 + warm)
        t1 = np.clip(np.log(g["nc"] / x) / a, 0, None); left = np.clip(T - t1, 0, None); st = np.maximum(x, g["nc"]); e = np.exp(b * left)
        return np.where(t1 >= T, x * np.exp(a * T), g["K"] * st * e / (g["K"] + st * (e - 1)))
    return g, grow


def edge(grow):
    x = np.geomspace(1e-6, 0.05, 20000); n = grow(x, 0.0)
    for _ in range(60): n = grow(x, n)            # a marked yeast at rest has yesterday = today
    return float(np.max(n / x))


def data(rng, g, grow, dils, kind, days=6, rest_reps=60):
    k = 2 if kind == "noisy" else 1; pipette, growth, read, floor, warm = 0.05 * k, 0.03 * k, 0.02 * k, 0.004 * k, 0.005 * k
    look = lambda n: n * np.exp(read * rng.standard_normal(n.shape)) + floor * rng.standard_normal(n.shape)
    bump = lambda n, sd: n * np.exp(sd * rng.standard_normal(np.shape(n)))
    sample = lambda n, s: rng.poisson(np.minimum(bump(n / s, pipette) * CELLS, 1e9)) / CELLS          # whole cells only
    alive = lambda n, few: np.where(few > 0, n, 0.0)

    def day(n, s, w=0.0): few = sample(n, s); return alive(bump(grow(few, n, w), growth), few)
    bif = {}; plate = {s: 0.004 * rng.standard_normal() if kind == "noisy" else 0.0 for s in dils}
    for s in dils:
        few = rng.poisson(bump(np.tile(X0, (8, 1)), pipette) * CELLS) / CELLS; n = alive(bump(grow(few, np.zeros((8, 11)), plate[s] + warm * rng.standard_normal()), growth), few); bif[s] = {1: look(n)}
        for d in range(2, days + 1): n = day(n, s, plate[s] + warm * rng.standard_normal()); bif[s][d] = look(n)
    E = edge(grow); every, salt = {}, {}

    def settle(s, shape, rounds=25):
        n = np.full(shape, g["K"] * 0.9)
        for _ in range(rounds): n = day(n, s)
        return n
    for s in [v for v in dils if v < 0.97 * E]:
        n = settle(s, (rest_reps, 1)); out = []
        for d in range(5): out.append(look(n)); n = day(n, s)
        every[s] = np.concatenate(out, 1)
    n = np.concatenate([settle(s, (8, 1)) for s in (250, 500, 750, 825)], 1); f = np.array([250, 500, 750, 825.])
    for d in range(8):
        salt[d] = look(n); n = day(n, f, -0.25 if d == 2 else -0.06 if d == 3 and kind == "salted" else 0.0)
    return bif, every, {}, salt


if __name__ == "__main__":
    many = int(next((a for a in sys.argv[1:] if a.isdigit()), 20))
    for q, kind in enumerate(("honest", "marked", "salted", "noisy")):
        rng = np.random.default_rng(2026 + q); tally, off, win, late, pulls, shown, done = {i: [] for i in range(1, 8)}, [], [], [], [], False, 0
        while done < many:
            g, grow = lab(rng, kind); E = edge(grow)
            if not 950 < E < 2400: continue                      # the description names dilutions up to 825 that still recover
            far = rng.choice([0.45, 0.6, 0.72, 0.8], 2, replace=False); near = rng.uniform(0.84, 0.97, 2); out = rng.uniform(1.04, 1.5, 2)
            dils = sorted({int(round(v, -1)) for v in (250, 500, 750, *(far * E), *(near * E), *(out * E))}); days = int(rng.integers(5, 9))
            lines = []; V, X = judge(*data(rng, g, grow, dils, kind, days), say=lines.append); done += 1
            for i in V: tally[i].append(V[i])
            if "edge" in X: off.append(100 * (X["edge"] / E - 1))
            if "window" in X: win.append(X["window"])
            if "late" in X: late.append(X["late"])
            if "pull" in X: pulls.append(X["pull"])
            if "--show" in sys.argv and not shown: print("\n".join(lines) + f"\n(true edge {E:.0f}, {days} days)\n"); shown = True
        print(f"{kind}, {many} laboratories. Share that pass: " + ", ".join(f"{i}: {100 * np.mean(tally[i]):.0f}%" + (f" of {len(tally[i])}" if len(tally[i]) < many else "") for i in tally if tally[i]))
        p = np.array(pulls); print("       " + (f"edge from the safe side off by {np.percentile(off, 10):+.0f}% to {np.percentile(off, 90):+.0f}%, middle {np.median(off):+.1f}%; " if off else "") + (f"window formula over truth, middle {np.median(win):.2f} ({np.percentile(win, 10):.2f} to {np.percentile(win, 90):.2f}); " if win else "") + (f"falls foretold {np.median(late):+.2f} days off ({np.percentile(late, 10):+.2f} to {np.percentile(late, 90):+.2f}); " if late else "") + f"pull of the dilution, middle {np.median(p[:, 0]):+.3f}, error {np.median(p[:, 1]):.3f}, beyond 3 errors in {100 * np.mean(np.abs(p[:, 0]) > 3 * p[:, 1]):.0f}%", flush=True)
