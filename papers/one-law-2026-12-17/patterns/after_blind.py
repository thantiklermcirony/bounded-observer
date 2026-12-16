"""What the quantum computers say after the blind test. Found by looking, not foretold: read it as a lead, not as a verdict.
Run: python after_blind.py        (numpy and scipy, about three minutes, from the saved numbers in this folder)

1  Does a run depend on the run before it, in any way at all? Each of the 20 settings gets its own slope, so no shape is assumed.
   The same sum for far-off runs shows what luck does.
2  Would a memory like Torino's have been seen on Pittsburgh? It is planted there, in Pittsburgh's own circuits and order.
3  Which cause inside a run foretells the failure number W? Each cause is fitted to the table with W hidden, then asked for W.
"""
import json, os, sys
import numpy as np
from scipy.optimize import least_squares
from scipy.stats import chi2, norm
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
import qubit_tail as tail
from blind_test import unpack
from past import Qubit, load, push, slip
from qubit_tail import B, F, H, det, predict, slope, turn

here = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(7)
sets = {m["set"]: unpack(m) for m in json.load(open(os.path.join(here, "blind_runs.json")))["machines"] if m["jobs"] > 1}
for s in ("IBM Torino", "IQM Garnet"):
    n, r, c, z = load(s); sets[s] = n, [Qubit(c[:, :, i], z[:, :, i], r) for i in range(len(n))], r
order = ("IBM Torino", "IQM Garnet", "Pittsburgh", "Brisbane, February", "Brisbane, March")

print("1. THE RUN BEFORE, WITHOUT ASSUMING ANY SHAPE (standard errors; largest change, in % of runs)")


def gain(q, lag):
    x = q.back(lag); w = 1 / q.err ** 2; sxy, sxx = np.zeros(20), np.zeros(20)
    for j in range(q.J):
        c = q.c[j]; xj = x[j] - (np.bincount(c, x[j], 20) / q.count[j])[c]
        sxy += np.bincount(c, xj * q.rest[j] * w[j], 20); sxx += np.bincount(c, xj * xj * w[j], 20)
    return (sxy ** 2 / sxx).sum(), sxy / sxx


seen = total = 0
for s in order:
    names, qs, _ = sets[s]; row, hit = [], 0
    for a, q in zip(names, qs):
        unit = np.mean([gain(q, k)[0] for k in range(6, q.K - 5)]) / 20
        sig = lambda g: min(37., norm.isf(max(chi2.sf(g / unit, 20), 1e-300) / 2)); g, b = gain(q, 1); v = sig(g); hit += v > 5
        row.append("%d: %.1f (%+.2f)" % (a, v, 100 * b.mean()))
    print("  %-19s beyond 5: %d of %d   " % (s, hit, len(qs)) + "  ".join(row)); seen += hit; total += len(qs)
print("  all: %d of %d" % (seen, total))

print("\n2. TORINO'S SWITCH, PLANTED IN PITTSBURGH'S CIRCUITS AND ORDER")
names, qs, runs = sets["Pittsburgh"]; tn, tq, _ = sets["IBM Torino"]
for name, x in ((12, -.95), (23, -.80), (42, -.80), (122, -.47), (124, -.70)):
    b = tq[tn.index(name)].handed_on((1, 2, 3), x)[0]; got = []
    for rep in range(12):
        q = qs[rep % 10]; on = sum(b[k, 2] * q.back(k + 1) for k in range(3)); left = sum(b[k, 0] * q.back(k + 1) for k in range(3))
        p = q.p[q.c] + q.contrast * (push(x)[q.c] * on + (1 - 2 * q.ideal)[q.c] * left); got.append(slip(Qubit(q.c, rng.binomial(runs, np.clip(p, 0, 1)) / runs, runs))[3])
    print("  like qubit %-3d worth %.0f to %.0f (40 was the line): seen %d of 12" % (name, min(got), max(got), sum(g > 40 for g in got)))

print("\n3. WHICH CAUSE INSIDE A RUN FORETELLS W?  (W in 0.00001)")


def pulses(strength=0., step=0., d=0., a=0., steps=8):
    "four pulses, each off by d in frequency and by a in strength"
    v = (0 * B, 0 * B, 0 * B + 1.); t = (np.arange(steps) + .5) / steps; shape = 1 - np.cos(2 * np.pi * t); shape /= shape.sum()
    spin = lambda v, x: (v[0] * np.cos(x) - v[1] * np.sin(x), v[0] * np.sin(x) + v[1] * np.cos(x), v[2])
    for n, pulse in enumerate((0 * B, -B, -F, 0 * B)):
        for k in range(steps): v = spin(turn(spin(v, d / steps / 2), (1 + strength + a) * H * shape[k] * np.exp(1j * pulse) + 1e-15), d / steps / 2)
        if n < 3: v = spin(v, step)
    return (1 + v[2]) / 2


g3 = [(1 / 6, -np.sqrt(3)), (2 / 3, 0.), (1 / 6, np.sqrt(3))]
causes = {"none of these": (lambda s, l, x: pulses(s, l), [[]]),
          "some runs slip all the way": (lambda s, l, x: (1 - x[0] / 10) * pulses(s, l) + x[0] / 10 * pulses(s, l, d=10 * x[1]), [[.05, v] for v in (-.08, -.04, .04, .08)]),
          "slow wobble of frequency": (lambda s, l, x: sum(w * pulses(s, l, d=k * x[0]) for w, k in g3), [[.02]]),
          "slow wobble of strength": (lambda s, l, x: sum(w * pulses(s, l, a=k * x[0]) for w, k in g3), [[.02]])}


def blind(p, N, model, starts):
    s = np.sqrt(p * (1 - p) / N); u = (slope(p) * s).ravel(); u /= np.linalg.norm(u); hide = lambda x: x - np.outer(u, u @ x) if x.ndim == 2 else x - u * (u @ x); best = None
    for x0 in starts:
        def miss(x):
            m = model(x[0], x[1], x[2:]); A = hide(np.stack([1 / s.ravel(), (m / s).ravel()], 1)); y = hide((p / s).ravel())
            miss.c = np.linalg.lstsq(A, y, rcond=None)[0]; return np.concatenate([A @ miss.c - y, x / .3])
        r = least_squares(miss, np.r_[0, 0, x0], x_scale=.01); c = (miss(r.x)[:20] ** 2).sum()
        if best is None or c < best[0]: best = c, det(miss.c[0] + miss.c[1] * model(r.x[0], r.x[1], r.x[2:]))
    return best


for title in ("IQM Garnet", "Pittsburgh", "Brisbane, March", "Brisbane, February", "IBM Torino"):
    names, qs, runs = sets[title]; tab = [(q.p.reshape(4, 5), runs * q.count.sum(0).mean()) for q in qs]; M = np.array([det(p) for p, _ in tab]) * 1e5
    print("  " + title); print("    %-28s" % "measured", " ".join("%5.0f" % v for v in M))
    say = lambda what, V, more="": print("    %-28s" % what, " ".join("%5.0f" % v for v in V), "  link %+.2f, unexplained %.0f%%%s" % (np.corrcoef(M, V)[0, 1], 100 * ((M - V) ** 2).sum() / (M ** 2).sum(), more))
    t = [predict(p, N) for p, N in tab]; V = np.array([v[0] for v in t]) * 1e5; r = np.corrcoef(M, V)[0, 1]
    luck = np.mean([np.corrcoef(rng.permutation(V), M)[0, 1] >= r for _ in range(50000)])
    say("tail of the pulse before", V, ", right sign %d of %d, as good by shuffling %.4f" % ((np.sign(V) == np.sign(M)).sum(), len(M), luck))
    print("    %-28s" % "   size of the tail, %", " ".join("%5.1f" % (100 * abs(v[1])) for v in t))
    if title != "IQM Garnet":
        J = qs[0].J; part = lambda q, j: (q.mean[j].mean(0).reshape(4, 5), runs * q.count[j].sum(0).mean()); a, b = np.arange(0, J, 2), np.arange(1, J, 2)
        print("    tail learned from one half of the jobs, W from the other: link %+.2f and %+.2f" % tuple(np.corrcoef(np.array([(det(part(q, u)[0]), predict(*part(q, v))[0]) for q in qs]).T)[0, 1] for u, v in ((a, b), (b, a))))
    for what, (model, starts) in causes.items(): say(what, np.array([blind(p, N, model, starts)[1] for p, N in tab]) * 1e5)
print("""
On Garnet the tail was found first and checked on jobs it had not seen (PATTERNS.md). On Pittsburgh it points the right way on all ten qubits,
but a version of the same model with more freedom, tried earlier, fitted better and brought the link down to 0.39. So there it is a lead.""")
