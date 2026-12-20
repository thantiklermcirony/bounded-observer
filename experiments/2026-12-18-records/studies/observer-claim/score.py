"""Scores the locked test of CLAIM.md on Sugano 2021. Usage: python -I score.py <folder with the csv files>"""
import collections
import csv
import os
import sys

import numpy as np

here = sys.argv[1]
rng = np.random.default_rng(1)


def trials(name):
    """One row for each trial: person, delay got used to, who was in control, MINE, TOGETHER."""
    seen = collections.defaultdict(set)
    with open(os.path.join(here, name), encoding="utf-8", newline="") as f:
        for r in csv.DictReader(f):
            seen[r["subject"], r["lag.set"], r["session"], r["trial"]].add((r["c.resp"], r["resp"], r["sync.judge"]))
    assert all(len(v) == 1 for v in seen.values()), "a trial with two answers"
    out, gone = [], 0
    for (who, lag, _, _), v in seen.items():
        c, mine, late = next(iter(v))
        if not {c, mine, late} <= {"0", "1"}:
            gone += 1
            continue
        out.append((who, lag, int(c), mine == "0", late == "0"))
    print(f"{name}: {len(out)} trials, {gone} without both answers, {len({o[0] for o in out})} people")
    return out


def cell(m, t, k):
    seen = np.array([(t & ~m).sum(), (~t & m).sum()], float)
    due = np.zeros(2)
    for s in (0, 1):
        w = k == s
        if w.any():
            due += w.sum() * np.array([t[w].mean() * (1 - m[w].mean()), (1 - t[w].mean()) * m[w].mean()])
    return seen, due


def S(rows, shuffle=False):
    groups = collections.defaultdict(list)
    for who, lag, c, m, t in rows:
        groups[who, lag].append((c, m, t))
    num = den = used = 0
    for g, v in sorted(groups.items()):
        k, m, t = (np.array(x) for x in zip(*v))
        if shuffle:
            t = t.copy()
            for s in (0, 1):
                t[k == s] = rng.permutation(t[k == s])
        seen, due = cell(m, t, k)
        j = int(np.argmin(seen - 1e-9 * due))
        ok = due[j] >= 3
        if ok:
            num, den, used = num + seen[j], den + due[j], used + 1
    if not den:
        raise ValueError("No eligible strata. Check input and coding.")
    return num / den, num, den, used, len(groups)


for name in ("afterScreening_18pps.csv", "beforeScreening_18pps.csv"):
    rows = trials(name)
    s, num, den, used, of = S(rows)
    null = [S(rows, shuffle=True)[0] for _ in range(300)]
    print(f"   S = {s:.3f}   ({num:.0f} seen, {den:.1f} due, {used} of {of} cases used)   shuffled answers: {np.median(null):.2f} ({np.percentile(null, 2.5):.2f} to {np.percentile(null, 97.5):.2f})")
    print("   verdict:", "stands" if s < 0.30 else "lost" if s > 0.45 else "undecided")
