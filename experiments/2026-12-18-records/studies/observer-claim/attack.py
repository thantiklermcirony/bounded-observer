"""After the score: looks for what carries it. None of this was locked. Usage: python -I attack.py <folder>"""
import collections
import csv
import os
import sys

import numpy as np

rng = np.random.default_rng(2)
first = {}
with open(os.path.join(sys.argv[1], "afterScreening_18pps.csv"), encoding="utf-8", newline="") as f:
    for r in csv.DictReader(f):
        if {r["c.resp"], r["resp"], r["sync.judge"]} <= {"0", "1"}:
            first.setdefault((r["subject"], r["lag.set"], r["session"], r["trial"]), r)
P = collections.defaultdict(list)
for (who, lag, _, _), r in first.items():
    P[who].append((int(lag), int(r["c.resp"]), r["resp"] == "0", r["sync.judge"] == "0", int(r["rating"])))


def parts(v):
    """Rarer disagreement: seen and due, over the two delays, as locked."""
    num = den = 0.0
    for lag in (80, 180):
        x = [y for y in v if y[0] == lag]
        k, m, t = (np.array([y[i] for y in x]) for i in (1, 2, 3))
        seen = np.array([(t & ~m).sum(), (~t & m).sum()], float)
        due = np.zeros(2)
        for s in (0, 1):
            w = k == s
            if w.any():
                due += w.sum() * np.array([t[w].mean() * (1 - m[w].mean()), (1 - t[w].mean()) * m[w].mean()])
        j = int(np.argmin(seen - 1e-9 * due))
        if due[j] >= 3:
            num, den = num + seen[j], den + due[j]
    return num, den


table = {}
for who, v in sorted(P.items()):
    k, m, t, rate = (np.array([y[i] for y in v]) for i in (1, 2, 3, 4))
    same = (m == t).mean()
    num, den = parts(v)
    own, pc = k == 0, k == 1
    yj = lambda a: a[own].mean() - a[pc].mean()
    # curve of the rating: how often a trial of one's own, and one of the computer's, is rated at most c
    fa = np.array([0] + [(rate[pc] <= c).mean() for c in range(1, 7)])
    hit = np.array([0] + [(rate[own] <= c).mean() for c in range(1, 7)])
    gap = t[own].mean() - np.interp(t[pc].mean(), fa, hit)
    table[who] = (same, num, den, (t & ~m).sum(), (~t & m).sum(), yj(m), yj(t), gap)
T = table
alike = [w for w in T if T[w][0] >= 0.90]
rest = [w for w in T if w not in alike]
def pool(ws):
    den = sum(T[w][2] for w in ws)
    return sum(T[w][1] for w in ws) / den if den else np.nan
print(f"\nsame answer in 9 of 10 trials or more: ({len(alike)} people), S = {pool(alike):.2f}")
print(f"the others: ({len(rest)} people), S = {pool(rest):.2f}")
boot = [pool([list(T)[i] for i in rng.integers(0, len(T), len(T))]) for _ in range(10000)]
print(f"other draws of 18 people: S between {np.percentile(boot, 2.5):.2f} and {np.percentile(boot, 97.5):.2f}; below 0.30 in {np.mean(np.array(boot) < .30):.2f}, above 0.45 in {np.mean(np.array(boot) > .45):.2f}")
for name, i in (("who was in control, told by MINE minus told by TOGETHER", None), ("sync point minus interpolated rating curve", 7)):
    for label, ws in (("all", list(T)), ("the others", rest)):
        x = np.array([T[w][5] - T[w][6] if i is None else T[w][i] for w in ws])
        flips = np.array([(x * rng.choice([-1, 1], len(x))).mean() for _ in range(20000)])
        print(f"{name}, {label}: mean {x.mean():+.3f}, {(x > 0).sum()} up {(x < 0).sum()} down, p = {np.mean(abs(flips) >= abs(x.mean()) - 1e-12):.3f}")
