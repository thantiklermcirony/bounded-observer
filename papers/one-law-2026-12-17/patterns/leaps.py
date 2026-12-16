"""Leaps: the same few checks on eyes, minds, opinion polls, an AI and living networks.

Each part prints what the rules say and what the numbers say. The proofs are in formal/InsideKernel/Leaps.lean.
Run:  python leaps.py        (needs numpy and scipy; about a minute)
"""
import itertools
import math
import numpy as np
from scipy.integrate import solve_ivp
from scipy.optimize import fsolve, least_squares

rng = np.random.default_rng(0)


def strengths(rows):
    rows = np.array(rows, float)
    return np.linalg.svd(rows / np.linalg.norm(rows, axis=1)[:, None], compute_uv=False)


def eye():
    """Maxwell 1855. Each row is one observed match between five coloured papers; black counts as no light.
    An eye that keeps s numbers leaves 5 - s independent rows."""
    edinburgh = [[.37, .27, .36, -.28, 0], [0, .55, .12, -.37, .33], [.59, -.21, .41, 0, -.39]]         # V U EG SW PC
    # R G B Y W. Two digits garbled in the transcription (Y .427, B .537) are restored from Maxwell's own error columns.
    cambridge = [[.449, .299, .252, 0, -.224], [.696, .304, -.181, -.327, 0], [-.313, 0, .573, .427, -.297],
                 [0, .146, .537, .317, -.337], [.672, .328, 0, -.224, -.094]]
    blind = [[1, -.19, -.05, 0, 0], [.94, 0, .06, 0, -.10], [0, .59, .41, 0, -.34], [.86, -.40, 0, .14, 0],
             [-1, 0, .11, .15, 0], [-1, 0, .11, .13, 0], [0, -.86, .30, .70, 0], [0, -.83, .30, .70, 0],
             [0, 0, .60, .40, -.33], [0, 0, .56, .44, -.33]]
    print("1. THE EYE, 1855 (Maxwell). Size = 5 papers minus the number of strengths that are not close to zero")
    for name, rows, keep in (("ordinary eyes, Edinburgh", edinburgh, 2), ("ordinary eyes, Cambridge", cambridge, 2), ("colour-blind eyes, Cambridge", blind, 3)):
        s = strengths(rows); outside = lambda r: np.sqrt((strengths(r)[keep:] ** 2).sum())
        luck = np.mean([outside([np.array(x)[rng.permutation(5)] for x in rows]) <= outside(rows) for _ in range(4000)])
        print("   %-29s strengths %s -> size %d   (as good with shuffled labels: %.4f of the time)" % (name, np.round(s, 3), 5 - keep, luck))


def mind():
    """Spearman 1904: six marks of 33 pupils, one of them for telling tones apart (table checked against the original at psychclassics.yorku.ca).
    One hidden record means every 2 x 2 determinant is zero."""
    r = np.array([[1, .83, .78, .70, .66, .63], [.83, 1, .67, .67, .65, .57], [.78, .67, 1, .64, .54, .51],
                  [.70, .67, .64, 1, .45, .51], [.66, .65, .54, .45, 1, .40], [.63, .57, .51, .51, .40, 1]])

    def size(m):
        t = []
        for a, b, c, d in itertools.combinations(range(6), 4):
            x, y, z = m[a, b] * m[c, d], m[a, c] * m[b, d], m[a, d] * m[b, c]; t += [x - y, x - z, y - z]
        return np.sqrt(np.mean(np.square(t)))
    iu = np.triu_indices(6, 1)
    g = least_squares(lambda v: (np.outer(v, v) - r)[iu], np.full(6, .8)).x; one = np.outer(g, g); np.fill_diagonal(one, 1)
    low = np.linalg.cholesky(one); chance = np.mean([size(np.corrcoef((rng.standard_normal((33, 6)) @ low.T).T)) for _ in range(1000)])
    mixed = []
    for _ in range(1000):
        p = np.zeros((6, 6)); p[iu] = rng.permutation(r[iu]); mixed.append(size(p + p.T + np.eye(6)))
    print("\n2. PUPILS' MARKS, 1904 (Spearman). Typical 2 x 2 determinant %.3f; one hidden record and 33 pupils would give about %.3f; shuffled marks %.3f -> size 1" % (size(r), chance, np.mean(mixed)))


def polls():
    """Share of yes-yes, yes-no, no-yes, no-no (first person named first) in each order of asking. Wang and others 2014, Table 1."""
    print("\n3. ASKING IN ORDER. The total of equal answers should not depend on the order (Lean: same_answers_balance)")
    for name, a, b in (("Clinton, Gore", (.4899, .0447, .1767, .2886), (.5625, .0255, .1991, .2130)), ("white, black", (.3987, .0174, .1612, .4227), (.4012, .1379, .0597, .4012)),
                       ("Rose, Jackson", (.3379, .3241, .0178, .3202), (.4156, .1234, .0671, .3939))):
        print("   %-14s largest shift with order %.3f | equal answers %.3f and %.3f" % (name, max(abs(x - y) for x, y in zip(a, b)), a[0] + a[3], b[0] + b[3]))
    print("   The third poll gave people new information between the questions. The first two did not.")


def machine(n=40, noise=.5, reps=300):
    """A learner with n adjustable numbers sees k examples. `dose` is a small pull back towards zero."""
    print("\n4. AN AI WHOSE RECORD HOLDS %d NUMBERS. Error on new examples" % n)
    doses = np.r_[0, np.geomspace(.1, 1000, 25)]
    for k in (10, 20, 36, 40, 44, 60, 120, 200):
        e = np.zeros((reps, len(doses)))
        for r in range(reps):
            b = rng.standard_normal(n); b /= np.linalg.norm(b); x = rng.standard_normal((k, n)); y = x @ b + noise * rng.standard_normal(k)
            u, s, v = np.linalg.svd(x, full_matrices=False); c, p = u.T @ y, v @ b
            for i, d in enumerate(doses): e[r, i] = ((s * c / (s * s + d + 1e-12) - p) ** 2).sum() + 1 - (p ** 2).sum()
        m = np.median(e, 0); i = m.argmin()
        print("   %3d examples: no dose %6.2f | best dose %5.1f gives %.2f, %4.1f times better%s" % (k, m[0], doses[i], m[i], m[0] / m[i], "   <- exactly full" if k == n else ""))


class Net:
    """n parts that fade by themselves and push one another, under a stress p."""
    def __init__(s, n, seed):
        r = np.random.default_rng(seed); s.n = n; s.d = r.uniform(.6, 1.4, n); s.w = r.normal(0, .5, (n, n)); np.fill_diagonal(s.w, 0)
        s.k = r.integers(0, n); s.w[s.k, s.k] = 3.2; s.b = np.zeros(n); s.b[s.k] = 1.                    # one part feeds itself
    def f(s, x, p): return -s.d * x + s.w @ np.tanh(x) + s.b * (1.2 - p)
    def jac(s, x): return -np.diag(s.d) + s.w / np.cosh(x) ** 2
    def rest(s, p, x):
        y, _, ok, _ = fsolve(lambda z: s.f(z, p), x, full_output=True, xtol=1e-13)
        return y, ok == 1 and np.abs(s.f(y, p)).max() < 1e-9
    def go(s, x, p, t, dense=False): return solve_ivp(lambda _, y: s.f(y, p), (0, t), x, method="LSODA", rtol=1e-9, atol=1e-11, dense_output=dense)


rate = lambda j: -np.linalg.eigvals(j).real.max()


def signed_sum(j):
    """Rule 3's sum for n copies of one trip, from the values of round trips only."""
    n = len(j); value = [0] + [np.trace(np.linalg.matrix_power(j, m)) for m in range(1, n + 1)]; total = 0.
    for perm in itertools.permutations(range(n)):
        seen, term = [False] * n, 1.
        for i in range(n):
            m = 0
            while not seen[i]: seen[i] = True; i = perm[i]; m += 1
            if m: term *= value[m] * (-1) ** (m - 1)
        total += term
    return total / math.factorial(n)


def edge_of(net):
    x = np.zeros(net.n); x[net.k] = 3.; x = net.go(x, 0., 400).y[:, -1]
    if rate(net.jac(x)) <= 0 or x[net.k] < .8: return None
    p, step, path = 0., .02, []
    while p < 6 and step > 1e-10:
        y, ok = net.rest(p + step, x)
        if ok and rate(net.jac(y)) > 0 and np.abs(y - x).max() < .5: x = y; p += step; path.append((p, x))
        else: step /= 2
    return (p, x, path) if .8 < p < 6 and path else None


def living(systems=12):
    print("\n5. FULL AND EDGE. Networks under growing stress (Lean: full_is_edge)\n   parts | signed sum of loops, start -> edge | slowest return, start -> edge")
    miss, done = [], 0
    for seed in range(200):
        net = Net(2 + seed % 4, seed); e = edge_of(net)
        if e is None: continue
        pc, xc, path = e; done += 1; x0 = path[0][1]
        if done <= 4: print("     %d   |  %+.3f -> %+.5f  |  %.3f -> %.5f" % (net.n, signed_sum(net.jac(x0)), signed_sum(net.jac(xc)), rate(net.jac(x0)), rate(net.jac(xc))))
        at = lambda p: net.rest(p, min(path, key=lambda q: abs(q[0] - p))[1])[0]
        for before, rescue, past in ((.05, .05, .02), (.20, .20, .10)):
            xi, xr, xm = at(pc - before), at(pc - rescue), at(pc - past); ri, rr, rm = (rate(net.jac(x)) for x in (xi, xr, xm))
            say = 2 / rm * (np.arctan(ri / rm) + np.arctan(rr / rm)); run = net.go(xi, pc + past, 6 * say + 50, True)
            saved = lambda t: np.abs(net.go(run.sol(t), pc - rescue, 60 / min(rr, .2)).y[:, -1] - xr).max() < .02
            lo, hi = 0., 6 * say + 50
            if saved(hi): continue
            while hi - lo > 2e-3 * say: mid = (lo + hi) / 2; lo, hi = (mid, hi) if saved(mid) else (lo, mid)
            miss.append((past, lo / say - 1))
        if done == systems: break
    print("\n6. THE RESCUE WINDOW IN SYSTEMS OF 2 TO 5 PARTS. Three return rates measured on the safe side, against the true time left")
    for past in (.02, .10):
        m = np.array([b for a, b in miss if a == past]); print("   stress %.2f past the edge: typical miss %.0f%%, middle value %+.0f%%, range %+.0f%% to %+.0f%% (%d systems)" % (past, 100 * np.median(np.abs(m)), 100 * np.median(m), 100 * m.min(), 100 * m.max(), len(m)))


def settle(networks=300, n=4):
    """Can a network settle in two ways? Compare networks with and without a loop that feeds itself."""
    cycles = [c for m in range(2, n + 1) for c in itertools.permutations(range(n), m) if c[0] == min(c)]
    count = {False: [0, 0], True: [0, 0]}
    while min(count[False][0], count[True][0]) < networks:
        w = rng.normal(0, 3, (n, n)) * (rng.random((n, n)) < .5); np.fill_diagonal(w, 0)
        feeds = any(np.prod([w[c[(i + 1) % len(c)], c[i]] for i in range(len(c))]) > 0 for c in cycles)
        if count[feeds][0] >= networks: continue
        b = rng.normal(0, 1, n); x = rng.uniform(-6, 6, (24, n))
        for _ in range(1500): x = x + .05 * (-x + np.tanh(x) @ w.T + b)
        still = np.abs(-x + np.tanh(x) @ w.T + b).max(1) < 1e-6; y = x[still]
        ways = 0 if len(y) == 0 else len({tuple(np.round(v, 2)) for v in y}); count[feeds][0] += 1; count[feeds][1] += ways > 1
    print("\n7. TWO WAYS TO SETTLE (Lean: one_rest_without_a_feeding_loop)\n   no loop feeds itself: %d of %d networks can settle in two ways | some loop feeds itself: %d of %d" % (count[False][1], count[False][0], count[True][1], count[True][0]))


if __name__ == "__main__":
    eye(); mind(); polls(); machine(); living(); settle()
