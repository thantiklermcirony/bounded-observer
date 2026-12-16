# Two roads to the size of the hidden slip on five Torino qubits.
#
#   Road 1  how the table changes from the quietest to the loudest jobs. The order of runs plays no part.
#   Road 2  what the last two runs hand on inside a job. Changes between jobs play no part, because every circuit is
#           compared with the same setting in the same job.
#
# Both ask for the same number: how far each pulse slips (in radians) while the switch is on. `past.py` gives a range for
# road 2 only, so here both get one in the same way: draw the 40 jobs afresh, with repeats, many times.
#
# Then a second question: is it the last ANSWER that is handed on, or something else about the circuit before? Every
# circuit has the same four pulses and only their phases differ. So the push on the switch is measured separately for each
# of the twenty circuits that can come before, and compared with how often that circuit ends in 1.
#
# Data: runs_in_order.json (public counts, CC BY 4.0, source named inside). Needs numpy, scipy, past.py, torino_switch.py.
# Run:  python two_roads.py        about half a minute; writes two_roads.json next to this file
import json, os
import numpy as np
from scipy.stats import chi2
from past import load, Qubit, push, G, STEP, HERE

DRAWS = 400
GRID = np.round(np.r_[np.arange(-1.6, -0.04, 0.025), np.arange(0.05, 1.61, 0.025)], 3)
PUSH = np.array([push(x) for x in GRID])
ONE = np.ones(20)


def between(q, jobs):
    "road 1: best slip for the change from the 13 jobs with most contrast to the 13 with least"
    m = q.mean[jobs]
    contrast = np.linalg.lstsq(np.stack([ONE, G], 1), m.T, rcond=None)[0][1]
    order = np.argsort(contrast)
    change = m[order[:13]].mean(0) - m[order[-13:]].mean(0)
    best = np.inf, 0
    for x, s in zip(GRID, PUSH):
        a = np.stack([ONE, G, s], 1)
        miss = ((change - a @ np.linalg.lstsq(a, change, rcond=None)[0]) ** 2).sum()
        best = min(best, (miss, x))
    return best[1]


def within(q, lags=(1, 2)):
    "road 2, prepared once: for every job and every trial slip, the sums that least squares needs"
    out = []
    y = q.rest / q.err
    for s in PUSH:
        A = []
        for l in lags:
            for shape in (1 - 2 * q.ideal, -q.ideal, s):
                a = q.contrast * shape[q.c] * q.back(l)
                for j in range(q.J):
                    a[j] -= (np.bincount(q.c[j], a[j], 20) / q.count[j])[q.c[j]]
                A.append(a / q.err)
        A = np.array(A)
        out.append((np.einsum("ajk,bjk->jab", A, A), np.einsum("ajk,jk->ja", A, y)))
    return np.array([o[0] for o in out]), np.array([o[1] for o in out])


def best_within(sums, jobs):
    AA, Ay = sums[0][:, jobs].sum(1), sums[1][:, jobs].sum(1)
    return GRID[(Ay * np.linalg.solve(AA, Ay[..., None])[..., 0]).sum(1).argmax()]


def only_the_answer(q, x):
    "twenty pushes, one for each circuit before: the push per answer 1, and how much of their spread a straight line takes"
    before = np.roll(q.c, 1, 1)
    plain = [1 - 2 * q.ideal, -q.ideal, push(x)]
    shapes = [s[q.c] * q.back(l) for l in (2, 3) for s in plain] + [s[q.c] * q.back(1) for s in plain[:2]] + [push(x)[q.c] * (before == k) for k in range(20)]
    A = []
    for s in shapes:
        s = q.contrast * s
        for j in range(q.J):
            s[j] -= (np.bincount(q.c[j], s[j], 20) / q.count[j])[q.c[j]]
        A.append((s / q.err).ravel())
    A, y = np.array(A), (q.rest / q.err).ravel()
    C = np.linalg.pinv(A @ A.T, rcond=1e-10)
    b = C @ (A @ y)
    C = C * max(1.0, ((y - b @ A) ** 2).mean())
    d, P = b[-20:], np.linalg.pinv(C[-20:, -20:], rcond=1e-10)

    def left(columns):
        B = np.stack(columns, 1)
        g = np.linalg.pinv(B.T @ P @ B) @ (B.T @ P @ d)
        return (d - B @ g) @ P @ (d - B @ g), g

    spread = left([ONE])[0]
    line, g = left([ONE, 1 - q.ideal])
    return 100 * g[1], spread, line, chi2.sf(line, 18)


if __name__ == "__main__":
    rng = np.random.default_rng(0)
    names, runs, setting, z = load("IBM Torino")
    print("slip per pulse in radians; ranges hold 95%% of %d fresh draws of the 40 jobs" % DRAWS)
    rows = []
    for i, name in enumerate(names):
        if name not in STEP:
            continue
        q = Qubit(setting[:, :, i], z[:, :, i], runs)
        sums = within(q)
        every = np.arange(q.J)
        one, two = between(q, every), best_within(sums, every)
        draws = [rng.integers(0, q.J, q.J) for _ in range(DRAWS)]
        a = np.array([between(q, d) for d in draws])
        b = np.array([best_within(sums, d) for d in draws])
        gap = b - a
        lo, hi = np.percentile(gap, [2.5, 97.5])
        row = dict(qubit=name, jobs=float(one), jobs_range=[float(v) for v in np.percentile(a, [2.5, 97.5])],
                   memory=float(two), memory_range=[float(v) for v in np.percentile(b, [2.5, 97.5])], gap_range=[float(lo), float(hi)])
        push1, spread, line, luck = only_the_answer(q, STEP[name])
        row["push_per_answer"], row["spread"], row["left_after_answer"] = float(push1), float(spread), float(line)
        rows.append(row)
        print("qubit %-3d  from the changes between jobs %.2f (%.2f to %.2f)   from the memory alone %.2f (%.2f to %.2f)   gap %+.2f (%+.2f to %+.2f)%s"
              % (name, one, *row["jobs_range"], two, *row["memory_range"], two - one, lo, hi, "" if lo <= 0 <= hi else "   they differ"))
    print("\nis it the last answer that is handed on? pushes for the twenty circuits that can come before")
    for r in rows:
        print("qubit %-3d  each 1 in the run before adds %.2f%% | spread over the twenty %.0f, left after the answer %.0f (18 expected): the answer explains %.0f%%"
              % (r["qubit"], r["push_per_answer"], r["spread"], r["left_after_answer"], 100 * (1 - r["left_after_answer"] / r["spread"])))
    json.dump(rows, open(os.path.join(HERE, "two_roads.json"), "w"), indent=0)
