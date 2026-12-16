# No run is the first.
#
# The test of a qubit takes for granted that every run starts fresh. This asks the data whether that is so.
# A job on these machines is a ring: one run of every circuit in turn, then the next run of every circuit, thousands of
# times round. So every circuit always follows the same other circuit, and we know how often that one ended in 1.
#
# For every qubit it answers:
#   1  Does a run depend on what the run before ended in? (And, as a control, on the run AFTER it?)
#   2  In what way? a left-over 1 (the qubit was not wiped), a share of runs stuck at 1, or a push on the hidden switch
#      (the same slip on every pulse that was found earlier from the changes between jobs)
#   3  Does the size of the slip come out the same when it is read from this memory alone?
#   4  How fast does the memory fade?
#   5  What would W be if the last three runs had all ended in 0? (no model of the switch is used here)
#   6  How often is the switch on after 0, 0, 0 and after 1, 1, 1?
#   7  Is anything left unexplained inside the jobs?
#
# Data: runs_in_order.json (public counts, CC BY 4.0, source named inside). Needs numpy, scipy, torino_switch.py.
# Run:  python past.py            about three minutes
import json, os, zlib, base64
import numpy as np
from scipy.optimize import brentq
from torino_switch import run, GOOD

G = GOOD.ravel()
STEP = {12: -0.95, 23: -0.80, 42: -0.80, 122: -0.47, 124: -0.70}   # slip per pulse (radians), from the changes between jobs
HERE = os.path.dirname(os.path.abspath(__file__))


def load(machine):
    for m in json.load(open(os.path.join(HERE, "runs_in_order.json")))["machines"]:
        if m["machine"] == machine:
            shape = m["jobs"], m["circuits"], len(m["qubits"])
            raw = lambda key, kind: np.frombuffer(zlib.decompress(base64.b64decode(m[key])), kind).reshape(shape)
            return m["qubits"], m["runs_per_circuit"], raw("setting", "uint8").astype(int), raw("zeros", "<u2") / m["runs_per_circuit"]


def push(x):
    "what the switch does to the twenty settings when every pulse slips by x"
    return (run((x,) * 4) - GOOD).ravel()


class Qubit:
    def __init__(self, setting, z, runs):
        self.J, self.K = z.shape
        self.c, self.z = setting, z
        count = np.zeros((self.J, 20))
        mean = np.zeros((self.J, 20))
        for j in range(self.J):
            count[j] = np.bincount(setting[j], minlength=20)
            mean[j] = np.bincount(setting[j], z[j], 20) / count[j]
        self.count, self.mean = count, mean
        j = np.arange(self.J)[:, None]
        m = mean[j, setting]
        n = count[j, setting]
        self.rest = (z - m) * np.sqrt(n / (n - 1))                  # change against the same setting in the same job
        self.err = np.sqrt(np.maximum(m * (1 - m), 1e-4) / runs)
        self.p = mean.mean(0)
        self.floor, self.contrast = np.linalg.lstsq(np.stack([np.ones(20), G], 1), self.p, rcond=None)[0]
        self.ideal = (self.p - self.floor) / self.contrast
        self.one = (1 - self.ideal)[setting]                        # how often each circuit ends in 1
        self.level = self.one.mean()
        self.one = self.one - self.level

    def back(self, l):
        "how often the circuit l places before ended in 1 (the list is a ring)"
        return np.roll(self.one, l, 1)

    def fit(self, shapes):
        "least squares; every shape is first compared, like the data, with the same setting in the same job"
        A = []
        for s in shapes:
            s = s.copy()
            for j in range(self.J):
                s[j] -= (np.bincount(self.c[j], s[j], 20) / self.count[j])[self.c[j]]
            A.append((s / self.err).ravel())
        A = np.array(A)
        y = (self.rest / self.err).ravel()
        C = np.linalg.inv(A @ A.T)
        b = C @ (A @ y)
        left = ((y - b @ A) ** 2).mean()
        return b, np.sqrt(np.diag(C) * max(1.0, left)), b @ (A @ y), left

    def handed_on(self, lags, x):
        "left-over 1, stuck at 1, push on the switch, for each number of runs back"
        c = self.c
        S = [self.contrast * s[c] * self.back(l) for l in lags for s in (1 - 2 * self.ideal, -self.ideal, push(x))]
        b, e, gain, left = self.fit(S)
        return b.reshape(-1, 3), e.reshape(-1, 3), gain, left


def W(t):
    return np.linalg.det(np.concatenate([t.reshape(4, 5), np.ones((1, 5))]))


def wiped(q, jobs=None, lags=(1, 2, 3)):
    "tables: as measured, if the last runs had all ended in 0, all in 1. A straight line for every setting, nothing else"
    if not hasattr(q, "sums"):
        past = np.array([q.back(l) + q.level for l in lags]).transpose(1, 2, 0)
        xx = np.zeros((q.J, 20, len(lags), len(lags)))
        xy = np.zeros((q.J, 20, len(lags)))
        mx = np.zeros((q.J, 20, len(lags)))
        for j in range(q.J):
            for k in range(20):
                i = q.c[j] == k
                a = past[j, i]
                mx[j, k] = a.mean(0)
                a = a - mx[j, k]
                xx[j, k] = a.T @ a
                xy[j, k] = a.T @ (q.z[j, i] - q.mean[j, k])
        q.sums = xx, xy, mx
    jobs = np.arange(q.J) if jobs is None else jobs
    xx, xy, mx = q.sums
    b = np.linalg.solve(xx[jobs].sum(0), xy[jobs].sum(0)[..., None])[..., 0]
    m = q.mean[jobs].mean(0)
    x = mx[jobs].mean(0)
    return m, m - (b * x).sum(1), m + (b * (1 - x)).sum(1)


def share(w, contrast, x):
    "how often the switch is on, from W itself"
    f = lambda s: contrast ** 4 * W((1 - s) * G + s * (G + push(x))) - w
    grid = np.linspace(-0.03, 0.25, 57)
    v = [f(s) for s in grid]
    for a, b, fa, fb in zip(grid, grid[1:], v, v[1:]):
        if fa * fb <= 0:
            return brentq(f, a, b)
    return np.nan


def slip(q, lags=(1, 2)):
    "the slip per pulse read from the memory alone: best value, range, and how much it is worth (in units of noise)"
    grid = np.round(np.arange(-1.6, 1.61, 0.05), 2)
    grid = grid[np.abs(grid) > 0.04]
    without = q.fit([q.contrast * s[q.c] * q.back(l) for l in lags for s in (1 - 2 * q.ideal, -q.ideal)])[2]
    got = [q.handed_on(lags, x)[2:] for x in grid]
    gain = np.array([g[0] for g in got])
    noise = max(1.0, min(g[1] for g in got))
    near = grid[gain > gain.max() - 4 * noise]
    return grid[gain.argmax()], near.min(), near.max(), (gain.max() - without) / noise


def who_came_before(qs):
    "for every place in the list: which other place best explains what was handed on?"
    K = qs[0].K
    S = np.zeros((K, K))
    for q in qs:
        S += np.einsum("ji,jk->ik", q.contrast * (0.25 - q.ideal[q.c]) / q.err * q.rest / q.err, q.one)
    np.fill_diagonal(S, -np.inf)
    return int((S.argmax(1) == (np.arange(K) - 1) % K).sum()), int(S[0].argmax()), K


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    for machine in ("IBM Torino", "IQM Garnet"):
        names, runs, setting, z = load(machine)
        qs = [Qubit(setting[:, :, i], z[:, :, i], runs) for i in range(len(names))]
        print("\n%s: %d jobs of %d circuits, %d runs of each" % (machine, qs[0].J, qs[0].K, runs))
        if machine == "IBM Torino":
            right, first, K = who_came_before([q for n, q in zip(names, qs) if n in (42, 122, 124)])
            print("asked only the numbers which circuit came before: the one before it in the list for %d of %d places; before the first comes number %d" % (right, K, first + 1))
        for name, q in zip(names, qs):
            x = STEP.get(name, -0.70)
            b, e, _, left = q.handed_on(range(1, 7), x)
            t = [q.fit([q.contrast * (1 - 2 * q.ideal)[q.c] * q.back(l)]) for l in (1, -1)]
            boot = np.array([[W(v) for v in wiped(q, rng.integers(0, q.J, q.J))] for _ in range(300)])
            w = [W(v) for v in wiped(q)]
            print("qubit %-3d  run before %5.1f s.e., run after %4.1f | left-over 1 %5.2f%%, stuck at 1 %5.2f%%, push on the switch %5.2f%% (%.1f s.e.) | spread inside jobs %.2f, left %.2f | W %+.2e, past wiped %+.2e (+-%.1e)"
                  % (name, t[0][0][0] / t[0][1][0], t[1][0][0] / t[1][1][0], 100 * b[0, 0], 100 * b[0, 1], 100 * b[0, 2], b[0, 2] / e[0, 2], ((q.rest / q.err) ** 2).mean(), left, w[0], w[1], boot[:, 1].std()))
            if name in STEP and machine == "IBM Torino":
                s = slip(q)
                on = np.array([share(v, q.contrast, x) for v in w])
                se = np.nanstd(np.array([[share(v, q.contrast, x) for v in r] for r in boot[:100]]), 0)
                print("           slip per pulse from the memory alone %.2f (%.2f to %.2f), from the changes between jobs %.2f | push, 1 to 6 runs back: %s %%" % (s[0], s[1], s[2], x, " ".join("%.2f" % (100 * v) for v in b[:, 2])))
                print("           switch on: after 0,0,0 %.2f%% (+-%.2f), as measured %.2f%%, after 1,1,1 %.2f%% (+-%.2f) | part of the failure written by the last three runs: %.0f%% (+-%.0f)"
                      % (100 * on[1], 100 * se[1], 100 * on[0], 100 * on[2], 100 * se[2], 100 * (1 - w[1] / w[0]), 100 * (boot[:, 1] / boot[:, 0]).std()))
