"""A finder for hidden records.

Give it a table of results. Each row is a question, each column is a thing that was shown. The finder knows nothing
about the subject. It asks:

1. SIZE.   How many numbers does it take to explain the table?            (Lean: `least_record`, `count_from_outside`)
2. HIDDEN. Is that more than the thing is said to hold?                   (Lean: `bottleneck_table_zero`, `secret_size`)
3. FLOOR.  Then in what share of the runs, at the very least, did something more take part? (Lean: `illusion_exists`, `clean_share`)
4. WAYS.   If the table was taken many times, in how many ways does it change, and does the change always point one way?

The floor needs no idea of the cause. A record of d numbers that is shown more than d things must have an illusion: two
mixtures that look the same. If no two mixtures look the same, some runs went through something larger.

Run:  python finder.py        (needs numpy and scipy; about a minute)
"""
import itertools, json, os
import numpy as np
from scipy.optimize import linprog
from scipy.stats import chi2
import qubit_tail, torino_switch as ts

HERE = os.path.dirname(os.path.abspath(__file__)); rng = np.random.default_rng(0)


def misfit(T, C, known, s):
    """Smallest misfit, in squared standard errors, of any record of size s, and how many checks are left over.
    T: questions x things. C: error table of each row. known: the one row that is known beforehand (ones, if some answer always comes)."""
    T = np.asarray(T, float); U = np.linalg.svd(np.asarray(known, float)[None])[2][1:].T; X = T @ U; n, m, k = len(T), U.shape[1], s - 1
    if k >= min(n, m): return 0., 0
    L = [np.linalg.inv(np.linalg.cholesky(U.T @ c @ U)) for c in C]; Y = [l @ x for l, x in zip(L, X)]
    if k == 0: return sum(y @ y for y in Y), n * m

    def left(V): return np.concatenate([y - a @ np.linalg.lstsq(a, y, rcond=None)[0] for y, a in ((y, l @ V.T) for y, l in zip(Y, L))])
    best = np.inf; picks = list(itertools.combinations(range(n), k))
    for p in picks[:30]:
        V = np.linalg.qr(X[list(p)].T)[0].T; r = left(V); c = r @ r; damp = 1e-3
        for _ in range(60):
            tilt = [np.outer(np.eye(k)[i], v) for i in range(k) for v in np.linalg.svd(V)[2][k:]]
            J = np.array([(left(V + 1e-7 * t) - left(V - 1e-7 * t)) / 2e-7 for t in tilt]).T; H = J.T @ J
            V2 = np.linalg.qr((V - sum(z * t for z, t in zip(np.linalg.solve(H + damp * np.diag(np.diag(H) + 1e-300), J.T @ r), tilt))).T)[0].T; r2 = left(V2); c2 = r2 @ r2
            if c2 < c: done = c - c2 < 1e-7 * (1 + c); V, r, c, damp = V2, r2, c2, damp / 10
            else: done = damp > 1e8; damp *= 10
            if done: break
        best = min(best, c)
    return best, (n - k) * (m - k)


def size(T, C, known, sure=1e-6):
    """The smallest record that is not ruled out, with the misfit of every size tried."""
    tried = []
    for s in range(1, min(len(T), len(known) - 1) + 2):
        c, left = misfit(T, C, known, s); tried.append((s, c, left))
        if left == 0 or chi2.sf(c, left) > sure: return s, tried


def coins(T):
    """The floor: the pair of mixtures that comes nearest to looking the same, and by how much they still differ."""
    T = np.asarray(T, float); r, c = T.shape
    if r == c - 1:                                                                    # exact, in closed form
        A = np.linalg.inv(np.vstack([T, np.ones(c)]))[:, :r]; Y = np.array(list(itertools.product((1, -1), repeat=r))); X = Y @ A.T; w = np.abs(X).sum(1); i = w.argmax()
        return 2 / w[i], 2 * X[i] / w[i]
    best = (1., None)
    for s in itertools.product((1, -1), repeat=c):
        if abs(sum(s)) == c: continue
        s = np.array(s); o = linprog(np.r_[np.zeros(c), 1], np.vstack([np.c_[T * s, -np.ones(r)], np.c_[-T * s, -np.ones(r)]]), np.zeros(2 * r), np.array([np.r_[s, 0], np.r_[np.ones(c), 0]]), [0, 2])
        if o.success and o.x[-1] < best[0]: best = (o.x[-1], s * o.x[:-1])
    return best


def errors(T, runs): return [np.diag(np.clip(t * (1 - t), 1e-9, None) / runs) for t in np.asarray(T)]


def qubit(T, runs):
    """Everything the finder says about one qubit: strength of the failure in standard errors, floor, its error, and the floor that noise alone gives."""
    T = np.asarray(T, float); c, _ = misfit(T, errors(T, runs), np.ones(5), 4); f = coins(T)[0]; noise = lambda P: np.clip(P + rng.standard_normal((4, 5)) * np.sqrt(np.clip(T * (1 - T), 0, 1) / runs), 1e-9, 1 - 1e-9)
    g = ts.slope(T); near = T - g * ts.det(T) / (g ** 2).sum()                                                        # nearest table that closes
    return np.sqrt(c), f, np.std([coins(noise(T))[0] for _ in range(40)]), np.mean([coins(noise(near))[0] for _ in range(40)])


def made_up(kind, share=0., step=0.):
    """A made-up qubit with ordinary faults, and perhaps a hidden thing."""
    base = qubit_tail.run(rng.normal(0, .02), rng.normal(0, .02), share * np.exp(2j * np.pi * rng.random()) if kind == "tail" else 0j)
    if kind == "switch": base = base + share * (ts.run((step,) * 4) - ts.GOOD)
    return rng.uniform(.02, .08) + rng.uniform(.75, .92) * np.clip(base, 0, 1)


def trials(runs=650000):
    print("1. CAN THE FINDER BE TRUSTED?  Made-up qubits with ordinary faults, %d runs per entry" % runs)
    z = [misfit(t, errors(t, runs), np.ones(5), 4)[0] for t in (rng.binomial(runs, made_up("none")) / runs for _ in range(2000))]
    print("   2,000 with nothing hidden: %d accused at 5 standard errors, largest %.1f" % (sum(x > 25 for x in z), np.sqrt(max(z))))
    print("   hidden switch, share of bad runs    0.3%    1%     3%     5%")
    rows = {"found": [], "floor": [], "over": 0}
    for e in (.003, .01, .03, .05):
        hit, fl = 0, []
        for _ in range(200):
            t = rng.binomial(runs, made_up("switch", e, -rng.uniform(.5, 1.5))) / runs; hit += misfit(t, errors(t, runs), np.ones(5), 4)[0] > 25; f = coins(t)[0]; fl.append(f); rows["over"] += f > e + .0008
        rows["found"].append("%3.0f%%" % (hit / 2)); rows["floor"].append("%.2f%%" % (100 * np.median(fl)))
    print("   found                              ", "   ".join(rows["found"])); print("   floor given                        ", "  ".join(rows["floor"]), "  (above the truth in %d of 800)" % rows["over"])
    right = false = missed = 0
    for _ in range(300):
        kind = rng.choice(["none", "switch", "tail"], p=[.5, .25, .25]); t = rng.binomial(runs, made_up(kind, rng.uniform(.02, .05), -rng.uniform(.5, 1.2))) / runs; says = misfit(t, errors(t, runs), np.ones(5), 4)[0] > 25
        right += says == (kind != "none"); false += says and kind == "none"; missed += (not says) and kind != "none"
    print("   300 in a mixed line-up, half with something hidden: %d judged rightly, %d falsely accused, %d missed" % (right, false, missed))


def atoms():
    """Shifts of five colours of light between four neighbouring pairs of ytterbium isotopes, in Hz. If only the mass of the nucleus and one
    measure of its size matter, the record has two numbers."""
    print("\n2. ATOMS.  Five colours of light, four pairs of ytterbium isotopes. Mass and nuclear size alone would give size 2")
    eta = np.array([0.976715921749, 0.988355799258, 1, 1.011649212140, 1.023305557965]); mass = 1 / eta[:-1] - 1 / eta[1:]; D = np.eye(4, 5) - np.eye(4, 5, 1)

    def cov(s, links): c = np.diag(np.array(s) ** 2.); [c.__setitem__((i, j), r * s[i] * s[j]) or c.__setitem__((j, i), r * s[i] * s[j]) for i, j, r in links]; return c
    kHz = lambda v, s, l: (1e3 * np.array(v), 1e6 * cov(s, l))
    new411 = (D @ np.array([481090977315.9, 478911878447.9, 476867027166.9, 475283963017.6, 473774909821.9]), D @ np.diag(np.square([3.4, 4.1, 2.7, 4.0, 2.4])) @ D.T)
    new467 = (D @ np.array([108197800720.0, 112635960391.1, 116785150892.3, 119917471350.4, 122893863395.6]), D @ np.diag(np.square([11.1] * 5)) @ D.T)
    old411 = kHz([2179098.93, 2044854.73, 1583068.35, 1509055.29], [.21, .30, .31, .28], [(1, 2, -.3286)])
    old467 = kHz([-4438160.85, -4149190.66, -3132321.38, -2976391.58], [.38, .32, .33, .37], [(0, 1, -.4430), (0, 2, .1879), (0, 3, -.0906), (1, 2, -.4241), (1, 3, .2045), (2, 3, -.4822)])
    rest = [kHz([2212391.85, 2076421.04, 1609181.29, 1534144.06], [.37, .28, .20, .24], [(1, 2, -.4235)]), kHz([1358484.4763, 1275772.0060, 992714.5867, 946921.7751], [.0023, .0030, .0023, .0030], [(1, 2, -.7546)]),
            kHz([1781784.73, 1672021.40, 1294454.41, 1233942.14], [.55, .29, .21, .25], [(0, 1, -.2210), (2, 3, -.3885)])]
    ion = np.array([167.933891297, 169.934767242, 171.936386654, 173.938867545, 175.942574706]) - 6.254 / 931.49410242e6 - 5.48579909065e-4; w22 = 1 / ion[:-1] - 1 / ion[1:]; w22 *= mass[0] / w22[0]
    for name, rows, w in (("2022 table", [old411, old467] + rest, w22), ("with the sharper values of 2025", [new411, new467] + rest, mass)):
        T = [v / w for v, _ in rows]; C = [c / np.outer(w, w) for _, c in rows]; s, tried = size(T, C, np.ones(4))
        print("   %-32s" % name, " | ".join("size %d: %s" % (a, "fits, as any table this small must" if left == 0 else "misfit %.3g for %d" % (c, left)) for a, c, left in tried[1:]))
    print("   The 2022 authors published 25.4 for their second hidden source. The finder, told nothing about atoms, gives the same number.")


def machines():
    d = json.load(open(os.path.join(HERE, "machines.json"), encoding="utf-8")); every = []
    print("\n3. MACHINES.  A qubit should hold 4 numbers. Floor: the share of runs that needed something more, at the very least (what noise alone gives is in brackets)")
    for m in d["machines"]:
        o = [(q, *qubit(t, m["runs_per_entry"])) for q, t in zip(m["qubits"], m["tables"])]; bad = sorted((x for x in o if x[1] > 5), key=lambda x: -x[2]); every += o
        print("   %-15s %-15s %2d of %d fail: %s" % (m["machine"], m["when"], len(bad), len(o), ", ".join("%d: %.2f%% (%.2f), 1 run in %.0f" % (q, 100 * f, 100 * g, 1 / f) for q, z, f, e, g in bad[:5]) + (" ..." if len(bad) > 5 else "")))
    print("   In all: %d of %d tables need a fifth number at 5 standard errors. Largest floor %.2f%%" % (sum(x[1] > 5 for x in every), len(every), 100 * max(x[2] for x in every)))


class Days:
    """One qubit of Torino over 40 jobs run one after another."""
    grid = np.r_[np.linspace(-2.2, -.05, 44), np.linspace(.05, 2.2, 44)]; V = np.array([(ts.run((g,) * 4) - ts.GOOD).ravel() for g in grid])

    def __init__(s, P, runs):
        s.P, s.n = P, len(P); s.m = P.mean(0); s.e = np.sqrt(np.clip(s.m * (1 - s.m), 1e-9, None) / runs); A = np.stack([np.ones(20), s.m], 1) / s.e[:, None]
        s.H = np.eye(20) - A @ np.linalg.pinv(A); s.R = (P / s.e) @ s.H                                             # what a new read-out floor and contrast cannot explain
        s.ways = np.linalg.svd(s.R, compute_uv=False) ** 2; Z = (s.V / s.e) @ s.H; a = s.R @ Z.T; zz = (Z ** 2).sum(1); s.nothing = (s.R ** 2).sum(); left = s.nothing - (a ** 2).sum(0) / zz
        i = left.argmin(); s.step, s.fixed = s.grid[i], left[i]; c = [np.polyfit(s.m, p, 1)[0] for p in P]; s.share = a[:, i] / zz[i] / np.ptp(s.m) / np.array(c); s.err = np.mean(1 / np.sqrt(zz[i]) / np.ptp(s.m)); s.share -= s.share.min()


def drivers():
    d = json.load(open(os.path.join(HERE, "torino_counts.json"), encoding="utf-8")); P = np.array(d["counts_of_0"]) / d["runs_per_entry_and_job"]; q = [Days(P[:, i], d["runs_per_entry_and_job"]) for i in range(10)]
    print("\n4. ONE MACHINE, 40 JOBS IN A ROW.  In how many ways does each qubit's table change, beyond its read-out? (pure noise gives about 99, 84, 71)")
    for i, x in zip(d["qubits"], q): print("   qubit %-4d strongest ways %6.0f %4.0f %4.0f | one step of %+.2f radians per pulse, only its share changing, removes %3.0f%%" % (i, *x.ways[:3], x.step, 100 * (1 - (x.fixed - 18 * x.n) / (x.nothing - 18 * x.n))))
    sw = [(i, x) for i, x in zip(d["qubits"], q) if x.ways[0] > 1000]; S = np.array([x.share for _, x in sw]); E = np.array([x.err for _, x in sw])
    print("   share of bad runs, in %, above the quietest job:"); [print("   qubit %-4d" % i, " ".join("%4.1f" % (100 * v) for v in x.share)) for i, x in sw]
    z = (S - S.mean(1, keepdims=True)) / E[:, None]; v = np.linalg.svd(z, compute_uv=False) ** 2; r = np.corrcoef(S); r = np.abs(r[np.triu_indices(len(sw), 1)])
    slid = [max(abs(np.corrcoef(S[a], np.roll(S[b], k))[0, 1]) for a, b in itertools.combinations(range(len(sw)), 2)) for k in range(5, 36)]
    print("   Now the same question about the switches themselves: how many hidden drivers move them? Strengths %s, noise about 60 or less -> %d drivers" % (" ".join("%.0f" % x for x in v), (v > 150).sum()))
    print("   Largest link between two of them %.2f; lists slid against each other give up to %.2f (middle value)" % (r.max(), np.median(slid)))


if __name__ == "__main__":
    trials(); atoms(); machines(); drivers()
