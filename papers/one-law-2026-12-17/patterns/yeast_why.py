"""Why the predictions in YEAST.md passed or failed. All of this was done AFTER the verdict, with the data open. So it
gives leads for the next test, not evidence.

  python yeast_why.py <folder with the unzipped data> [--quick]         numpy, scipy; yeast_test.py and yeast_madeup.py beside it

A  Equal samples, different tomorrow. How many times does a sample multiply, by dilution, and on the very first day?
B  What is a cell worth? The currency in which one curve serves every dilution, found from the data in two ways:
   a free broken line, and a formula with one constant, 1 / (1 + n/c). A cell at density 1 counts as 1
C  The edge, foretold from the safe side only (250 to 1000): counting cells, and counting what they are worth
D  Does one number cross? Four dilutions, every repeat foretold from the other seven
E  N at every dilution with its error, and where it reaches 4
F  The other experiment (indicator files), foretold from the safe side
G  Steps B and C on made-up yeast, where the truth is known

Whole days were better or worse for several dilutions at once. The data show three such groups: 250 to 1000, 1133, and 1266
to 1600. Within a group every day gets a shift of its own, and the shifts add up to nothing.
"""
import json, os, sys
import numpy as np
from scipy.optimize import least_squares, minimize, minimize_scalar
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import yeast_test as J
import yeast_madeup as M

OFF, SEEN, TOP, BIG = 0.001, 0.0423, 2.12, 1e9          # blank, smallest density counted, highest typical density: as the judge found them
KN = np.log([.03, .1, .3, 1.0, 2.0])                    # where the broken line may bend
SAFE = (250, 500, 750, 1000)
typ = lambda e: 100 * float(np.median(np.abs(e)))
group = lambda s: np.select([s <= 1000, s == 1133], [0, 1], 2)


def pairs(B, S, off=OFF):
    """One row per population and day from day 1 on: dilution, day, row, column, today, tomorrow."""
    o = []
    for s in S:
        for d in range(1, 7):
            a, b = B[s][d] - off, B[s][d + 1] - off; i, k = np.nonzero((a > SEEN) & (b > SEEN / 2)); o.append(np.column_stack([np.full(len(i), s), np.full(len(i), d), i, k, a[i, k], b[i, k]]))
    return np.vstack(o)


def shifts(Q):
    v = group(Q[:, 0]) * 10 + Q[:, 1]; D = []
    for g in np.unique(v // 10): q = np.unique(v[v // 10 == g]); D += [(v == x).astype(float) - (v == q[-1]) for x in q[:-1]]
    return np.column_stack(D)


def worth(n, p):
    """ln of what a population at density n is worth. p: one constant c, or the four free heights of the broken line."""
    n = np.asarray(n, float)
    if np.ndim(p) == 0: return np.log(n) - np.log1p(n / p) + np.log1p(1 / p)
    q = np.array([p[0], p[1], p[2], 0.0, p[3]]); l = np.log(n); return l + np.interp(l, KN, q) + np.where(l < KN[0], (l - KN[0]) * (q[1] - q[0]) / (KN[1] - KN[0]), 0)


def one_curve(Q, p, pieces=7):
    """ln tomorrow = curve(worth of the sample) + shift of the day."""
    z = worth(Q[:, 4], p) - np.log(Q[:, 0]); y = np.log(Q[:, 5]); C = J.Curve(z, y, pieces); B = C.basis(z); X = np.column_stack([B, shifts(Q)]); k = J.robust(X, y); C.c = k[:B.shape[1]]
    return C, y - X @ k, z


def own_curves(Q, pieces=5):
    """A curve for every dilution, and the same shifts. Returns the misses and the shift of each pair."""
    s, y, B = Q[:, 0], np.log(Q[:, 5]), []
    for v in np.unique(s): a = s == v; b = J.Curve(np.log(Q[a, 4]), y[a], pieces).basis(np.log(Q[a, 4])); Z = np.zeros((len(s), b.shape[1])); Z[a] = b; B.append(Z)
    D = shifts(Q); X = np.hstack(B + [D]); k = J.robust(X, y); return y - X @ k, D @ k[-D.shape[1]:]


def line(Q, starts=((0, 0, 0, 0), (.8, .5, .3, -.2))):
    f = lambda p: np.mean(np.minimum(np.abs(one_curve(Q, p)[1]), .25)) + 1e-3 * np.sum(np.diff([p[0], p[1], p[2], 0, p[3]]) ** 2)
    return min((minimize(f, s, method="Nelder-Mead", options=dict(maxiter=500, xatol=3e-3, fatol=1e-6)) for s in starts), key=lambda r: r.fun).x


def constant(Q): return float(np.exp(minimize_scalar(lambda l: np.mean(np.minimum(np.abs(one_curve(Q, np.exp(l))[1]), .25)), bounds=(np.log(.03), np.log(60)), method="bounded", options=dict(xatol=.02)).x))


def edge(Q, p):
    """A population lasts only if some sample earns back, in a day, s times what it was worth. The edge is the largest such s."""
    C, _, z = one_curve(Q, p); g = np.linspace(z.min(), z.max(), 3001); return float(np.exp((worth(np.exp(C.basis(g) @ C.c), p) - g).max()))


def draw(Q, rng): k = Q[:, 0] * 1e4 + Q[:, 2] * 100 + Q[:, 3]; W = np.unique(k); ix = {v: np.flatnonzero(k == v) for v in W}; return Q[np.concatenate([ix[v] for v in rng.choice(W, len(W))])]
def band(v): return [round(float(x)) for x in np.percentile(v, [10, 90])]


def two_numbers(q, free=True):
    """N of the law n' = (a n + b) / (c n + 1), fitted to the pairs of one dilution above 20% of TOP, with a shift for every day."""
    q = q[q[:, 4] > .2 * TOP]; z, y, d = q[:, 4] / TOP, np.log(q[:, 5] / TOP), q[:, 1]; u = np.unique(d); D = np.stack([(d == v).astype(float) - (d == u[-1]) for v in u[:-1]], 1) if free else np.zeros((len(d), 0)); best = None
    for p0 in ((2, .1, 1), (5, 0, 5), (1, 0, .5), (.5, .1, 0), (10, -1, 10), (3, -.5, 2)):
        r = least_squares(lambda p: np.log(np.maximum((p[0] * z + p[1]) / np.maximum(p[2] * z + 1, 1e-6), 1e-6)) + D @ p[3:] - y, np.r_[p0, np.zeros(D.shape[1])], loss="soft_l1", f_scale=.05, max_nfev=2000); best = r if best is None or r.cost < best.cost else best
    a, b, c = best.x[:3]; det = a - b * c; return (a + 1) ** 2 / det if det > 0 else np.nan


def distance(N): return np.arccosh(np.sqrt(N) / 2) ** 2 if N >= 4 else -np.arccos(np.sqrt(max(N, 0)) / 2) ** 2


def main(folder, quick):
    bif, every, _, _ = J.read(folder); S = sorted(bif); rng = np.random.default_rng(5); out = {}; tries = 6 if quick else 24; Q = pairs(bif, S); safe = Q[Q[:, 0] <= 1000]

    print("A. EQUAL SAMPLES, DIFFERENT TOMORROW. Middle of all populations whose sample was 4 to 8 in 100,000")
    out["equal"] = {}
    for s in S:
        a = np.concatenate([(bif[s][d] - OFF).ravel() for d in range(1, 7)]); b = np.concatenate([(bif[s][d + 1] - OFF).ravel() for d in range(1, 7)]); o = (a / s > 4e-5) & (a / s < 8e-5) & (a > .008)
        out["equal"][s] = (float(np.median(a[o])), float(np.median(b[o] * s / a[o])), int(o.sum())); print("   dilution %5d: came from density %.3f, multiplied by %.0f (%d populations)" % (s, *out["equal"][s]))
    print("   The very first day, samples set by hand, beside later days with equal samples (middle of the dilutions, lowest and highest)"); out["first"] = []
    for k in range(5, 9):
        x = J.X0[k]; f = [np.median(bif[s][1][:, k] - OFF) / x for s in S]; l = []
        for s in S:
            a = np.concatenate([(bif[s][d] - OFF).ravel() for d in range(2, 7)]); b = np.concatenate([(bif[s][d + 1] - OFF).ravel() for d in range(2, 7)]); o = (a / s > x / 1.25) & (a / s < x * 1.25) & (a > .008)
            if o.sum() >= 5: l.append(np.median(b[o] * s / a[o]))
        out["first"].append([float(v) for v in (x, np.median(f), min(f), max(f), np.median(l), min(l), max(l))]); print("   sample %5.1f in 100,000: first day x%.0f (%.0f to %.0f), later x%.0f (%.0f to %.0f)" % (1e5 * x, *out["first"][-1][1:]))
    out["curves"] = {}          # for the picture: middle factor of growth against the sample, in even steps of its size, by dilution, day 2 on
    for s in S:
        a = np.concatenate([(bif[s][d] - OFF).ravel() for d in range(2, 7)]); b = np.concatenate([(bif[s][d + 1] - OFF).ravel() for d in range(2, 7)]); o = a > .02; l = np.log(a[o] / s); r = np.log(b[o] * s / a[o]); cut = np.log(1e-5) + .5 * np.log(2) * np.arange(25); line_ = []
        for lo, hi in zip(cut[:-1], cut[1:]):
            w = (l >= lo) & (l < hi)
            if w.sum() >= 5: line_.append((float(np.exp(np.median(l[w]))), float(np.exp(np.median(r[w]))), int(w.sum())))
        out["curves"][s] = line_
    out["curves"]["first"] = [(float(J.X0[k]), float(np.median([np.median(bif[s][1][:, k] - OFF) / J.X0[k] for s in S]))) for k in range(9)]

    print("\nB. WHAT IS A CELL WORTH, by the density it comes from (.03 .1 .3 1 2)? AND C. THE EDGE")
    for name, q in (("all", Q), ("safe", safe)):
        p, c = line(q), constant(q); e0, e1, e2, es = one_curve(q, BIG)[1], one_curve(q, c)[1], one_curve(q, p)[1], own_curves(q)[0]; z = [(line(o, (tuple(p),)), constant(o), o) for o in (draw(q, rng) for _ in range(tries))]
        W = np.exp([[a[0], a[1], a[2], 0, a[3]] for a, _, _ in z]); r = out[name] = dict(worth=[round(float(v), 2) for v in np.exp([p[0], p[1], p[2], 0, p[3]])], worth_band=[[round(float(v), 2) for v in np.percentile(W[:, i], [10, 90])] for i in range(5)], c=round(c, 2), c_band=[round(float(v), 2) for v in np.percentile([b for _, b, _ in z], [10, 90])],
            miss=dict(counted=typ(e0), constant=typ(e1), line=typ(e2), own=typ(es)), edge=dict(counted=edge(q, BIG), constant=edge(q, c), line=edge(q, p)), edge_band=dict(counted=band([edge(o, BIG) for _, _, o in z]), constant=band([edge(o, b) for _, b, o in z]), line=band([edge(o, a) for a, _, o in z])))
        print(f"   from {'all dilutions' if name == 'all' else 'the safe side, 250 to 1000'}, {len(q)} pairs: broken line {r['worth']} (80% of draws {r['worth_band']}); one constant c = {r['c']} ({r['c_band'][0]} to {r['c_band'][1]})")
        print("      typical miss: " + ", ".join(f"{a} {v:.2f}%" for a, v in r["miss"].items()) + "\n      edge: " + ", ".join(f"{a} {v:.0f} ({r['edge_band'][a][0]} to {r['edge_band'][a][1]})" for a, v in r["edge"].items()))
        if name == "all": out["bydil"] = {int(s): (100 * float(np.median(e0[q[:, 0] == s])), 100 * float(np.median(e2[q[:, 0] == s]))) for s in S}; print("      middle miss by dilution, counting cells:", " ".join(f"{s}:{v[0]:+.1f}" for s, v in out["bydil"].items()), "| in the best currency:", " ".join(f"{s}:{v[1]:+.1f}" for s, v in out["bydil"].items()), flush=True)

    print("\nD. DOES ONE NUMBER CROSS? 250 to 1000, every repeat foretold from the other seven, day shifts taken out")
    y = np.log(safe[:, 5]) - own_curves(safe)[1]; rep = safe[:, 2]; p = np.log(np.array(out["safe"]["worth"]))[[0, 1, 2, 4]]
    lo = lambda v: typ(J.best(worth(safe[:, 4], v) - np.log(safe[:, 0]), y, rep)[1]); sep = typ(np.concatenate([J.best(np.log(safe[o, 4]), y[o], rep[o])[1] for o in (safe[:, 0] == s for s in SAFE)]))
    out["cross"] = dict(counted=lo(BIG), constant=lo(out["safe"]["c"]), line=lo(p), own=sep); print("   typical miss: " + ", ".join(f"{a} {v:.2f}%" for a, v in out["cross"].items()) + f"; over separate curves: counted {out['cross']['counted'] / sep:.3f}, best currency {out['cross']['line'] / sep:.3f}")
    print("   Rule 1 of the judge once more, exactly as it was, all eight dilutions, only with the sample counted in the new currency"); rep = Q[:, 2]; y = np.log(Q[:, 5]); sep = typ(np.concatenate([J.best(np.log(Q[o, 4] / s), y[o], rep[o])[1] for s in S for o in [Q[:, 0] == s]]))
    out["rule1"] = {a: typ(J.best(worth(Q[:, 4], v) - np.log(Q[:, 0]), y, rep)[1]) / sep for a, v in (("counted", BIG), ("constant, from all", out["all"]["c"]), ("constant, from the safe side", out["safe"]["c"]))}; print("   ratio (limit 1.15): " + ", ".join(f"{a} {v:.3f}" for a, v in out["rule1"].items()))

    print("\nE. N AT EVERY DILUTION, every day with a shift of its own"); out["N"] = {}; B = {}
    for s in S: q = Q[Q[:, 0] == s]; n = two_numbers(q); B[s] = np.array([two_numbers(draw(q, rng)) for _ in range(tries)]); out["N"][s] = (float(n), float(np.nanstd(B[s]))); print(f"   {s:5d}: N {n:6.2f} +- {np.nanstd(B[s]):.2f}; without day shifts {two_numbers(q, False):.2f}", flush=True)
    zero = lambda L, v: float(np.exp(-np.polyfit(np.log(L), v, 1)[::-1][0] / np.polyfit(np.log(L), v, 1)[0])); out["reach"] = {}
    for L in (SAFE, (1000, 1133, 1266, 1400), (1000, 1133, 1266, 1400, 1600)): z = [zero(L, [distance(rng.choice(B[s])) for s in L]) for _ in range(400)]; out["reach"][f"{L[0]}-{L[-1]}"] = (zero(L, [distance(out["N"][s][0]) for s in L]), band(z)); print("   a straight line for the distance k through %s reaches the edge at %.0f (%d to %d)" % (L, out["reach"][f"{L[0]}-{L[-1]}"][0], *out["reach"][f"{L[0]}-{L[-1]}"][1]))

    print("\nF. THE OTHER EXPERIMENT, foretold from the safe side: middle miss of tomorrow in %"); out["other"] = {}
    for a, v in (("counted", BIG), ("constant", out["safe"]["c"])):
        C, _, _ = one_curve(safe, v); out["other"][a] = {}
        for s in sorted(every): t = every[s] - OFF; n, m = t[:, :-1].ravel(), t[:, 1:].ravel(); o = (n > SEEN) & (m > SEEN / 2); out["other"][a][int(s)] = 100 * float(np.median(np.log(m[o]) - C.basis(worth(n[o], v) - np.log(s)) @ C.c))
        print(f"   {a:9s}", " ".join(f"{s}:{v:+.0f}" for s, v in out["other"][a].items()))

    print("\nG. THE SAME STEPS ON MADE-UP YEAST, edge foretold from 250 to 1000 over the true edge"); out["madeup"] = {}
    for kind, text in (("honest", "only the number of cells crosses"), ("marked", "a crowded day leaves the cells slower to wake")):
        R = []
        for z in range(3 if quick else 10):
            r = np.random.default_rng(700 + z)
            while True:
                g, grow = M.lab(r, kind); E = M.edge(grow)
                if 1450 < E < 1750: break
            q = pairs(M.data(r, g, grow, list(SAFE), kind, 7)[0], SAFE, 0.0); p = line(q); R.append((edge(q, BIG) / E, edge(q, constant(q)) / E, edge(q, p) / E, *np.exp([p[0], p[1], p[2], p[3]])))
        R = np.array(R); out["madeup"][kind] = [[float(v) for v in (np.median(R[:, i]), R[:, i].min(), R[:, i].max())] for i in range(3)]; m = np.median(R[:, 3:], 0)
        print(f"   {kind} ({text}), {len(R)} laboratories: " + "; ".join("%s %.2f (%.2f to %.2f)" % (t, *v) for v, t in zip(out["madeup"][kind], ("counting cells", "one constant", "broken line"))) + f". Worth found at .03 .1 .3 2: {np.round(m, 2)}", flush=True)
    return out


if __name__ == "__main__":
    res = main(sys.argv[1], "--quick" in sys.argv)
    if "--save" in sys.argv: json.dump(res, open(os.path.join(os.path.dirname(os.path.abspath(__file__)), "yeast_why.json"), "w", encoding="utf-8"), indent=1)
