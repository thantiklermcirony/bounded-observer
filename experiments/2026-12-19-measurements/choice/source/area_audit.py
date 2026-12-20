"""Rebuild the locked Covertype comparisons and add retrospective diagnostics.

Run with Python 3 from any directory. Inputs are relative to this script.
Held-out majority share and best held-out fixed pair use test labels and are
descriptive only. The feasible constant baseline uses the training majority.
"""
from bisect import bisect_right
from collections import Counter
import csv
import gzip
from hashlib import sha256
from itertools import product
from math import isclose
from pathlib import Path
from zipfile import ZipFile


HERE = Path(__file__).resolve().parent
AREAS = ("Rawah", "Neota", "Comanche Peak", "Cache la Poudre")
LABELS = range(1, 8)
ADDITIONS = (2, 3, 4)
BINS = range(8)
HASH = "89a975c2457cd48e824238ae43c5a3cb762e42c4b4078d9b44a4514055105f6d"


def load():
    archive = HERE / "source" / "covertype.zip"
    assert sha256(archive.read_bytes()).hexdigest() == HASH
    with ZipFile(archive) as z, z.open("covtype.data.gz") as stream, gzip.GzipFile(fileobj=stream) as f:
        for line in f:
            fields = line.rstrip().split(b",")
            area = fields[10:14]
            assert len(fields) == 55 and area.count(b"0") == 3 and area.count(b"1") == 1
            label = int(fields[54])
            assert label in LABELS
            yield (area.index(b"1"), *map(int, fields[:4]), label)


def mode(hist):
    return max(LABELS, key=hist.__getitem__)


def learn(train):
    # Each histogram key records elevation bin, extra column and extra bin.
    # (g, 0, 0) uses elevation alone. Subtract the validation fold to fit.
    cols = [sorted(row[i] for row in train) for i in range(1, 5)]
    cuts = [None] + [[c[len(c) * j // 8] for j in range(1, 8)] for c in cols]
    folds = [Counter() for _ in range(5)]
    for i, row in enumerate(train):
        hist = folds[i % 5]
        g, label = bisect_right(cuts[1], row[1]), row[-1]
        hist[g, 0, 0, label] += 1
        for a in ADDITIONS:
            hist[g, a, bisect_right(cuts[a], row[a]), label] += 1
    total = sum(folds, Counter())

    def fit(hist):
        common = mode({k: sum(hist[g, 0, 0, k] for g in BINS) for k in LABELS})
        pred = {}
        for g in BINS:
            base = {k: hist[g, 0, 0, k] for k in LABELS}
            pred[g, 0, 0] = mode(base) if sum(base.values()) else common
            for a, b in product(ADDITIONS, BINS):
                h = {k: hist[g, a, b, k] for k in LABELS}
                pred[g, a, b] = mode(h) if sum(h.values()) else pred[g, 0, 0]
        return pred

    hits = Counter()
    for valid in folds:
        pred = fit(total - valid)
        for (g, a, b), label in pred.items():
            hits[g, a] += valid[g, a, b, label]
    fixed = max(ADDITIONS, key=lambda a: sum(hits[g, a] for g in BINS))
    local = [max(ADDITIONS, key=lambda a: hits[g, a])
             if any(total[g, 0, 0, k] for k in LABELS) else fixed for g in BINS]

    def score(rule):
        j, left, right = rule
        return sum(hits[g, left if g < j else right] for g in BINS)

    # max returns the first tied solution, preserving the specified order.
    split = max(product(range(1, 8), ADDITIONS, ADDITIONS), key=score)
    return cuts, fixed, local, split, fit(total)


def audit(rows, index, recorded):
    train = [r for r in rows if r[0] != index]
    test = [r for r in rows if r[0] == index]
    cuts, fixed, local, (j, left, right), pred = learn(train)
    tr = Counter(r[-1] for r in train)
    te = Counter(r[-1] for r in test)
    lo, hi = min(r[1] for r in train), max(r[1] for r in train)
    n = len(test)
    counts = Counter({f"picked{a}": 0 for a in ADDITIONS})
    bins = Counter()
    for r in test:
        g = bisect_right(cuts[1], r[1])
        selected = local[g]
        bit = left if g < j else right
        bins[g] += 1
        counts[f"picked{selected}"] += 1
        correct = {a: pred[g, a, bisect_right(cuts[a], r[a])] == r[-1] for a in ADDITIONS}
        counts["base"] += pred[g, 0, 0] == r[-1]
        counts["adaptive"] += correct[selected]
        counts["fixed"] += correct[fixed]
        counts["threshold"] += correct[bit]
        counts["wins"] += correct[selected] and not correct[fixed]
        counts["losses"] += correct[fixed] and not correct[selected]
        for a in ADDITIONS:
            counts[f"plus{a}"] += correct[a]

    def pp(x):
        return 100 * x / n

    delta = pp(counts["adaptive"] - counts["fixed"])
    bit_delta = pp(counts["threshold"] - counts["fixed"])
    reference = dict(held=AREAS[index], n=n, fixed_add=fixed, choices="".join(map(str, local)),
                     edges=" ".join(map(str, cuts[1])), threshold_edge=cuts[1][j-1],
                     below=left, above_or_equal=right, **counts, delta_pp=delta, bit_pp=bit_delta)
    assert set(reference) == set(recorded)
    for key, value in reference.items():
        ok = (isclose(float(recorded[key]), value, abs_tol=1e-12, rel_tol=0)
              if isinstance(value, float) else recorded[key] == str(value))
        assert ok, (AREAS[index], key, recorded[key], value)
    below = sum(r[1] < lo for r in test)
    above = sum(r[1] > hi for r in test)
    best = max(counts[f"plus{a}"] for a in ADDITIONS)
    return dict(held=AREAS[index], n=n, **{f"class_{k}_n": te[k] for k in LABELS},
                train_mode=mode(tr), train_mode_test_pct=pp(te[mode(tr)]),
                test_mode=mode(te), test_mode_share_pct=pp(te[mode(te)]),
                unseen_label_n=sum(te[k] for k in LABELS if not tr[k]),
                train_min_m=lo, train_max_m=hi, held_min_m=min(r[1] for r in test),
                held_max_m=max(r[1] for r in test), below_train_n=below, above_train_n=above,
                outside_train_pct=pp(below + above), occupied_elevation_bins=len(bins),
                occupied_actions=len({local[g] for g in bins}), elevation_pct=pp(counts["base"]),
                fixed_pct=pp(counts["fixed"]), adaptive_pct=pp(counts["adaptive"]),
                adaptive_minus_fixed_pp=delta,
                adaptive_minus_elevation_pp=pp(counts["adaptive"] - counts["base"]),
                adaptive_minus_best_test_pair_pp=pp(counts["adaptive"] - best))


def main():
    rows = list(load())
    assert len(rows) == 581012
    with (HERE / "forest" / "areas.csv").open(encoding="utf-8", newline="") as f:
        reported = list(csv.DictReader(f))
    assert len(reported) == len(AREAS)
    result = [audit(rows, i, row) for i, row in enumerate(reported)]
    with (HERE / "area_audit.csv").open("w", encoding="utf-8", newline="") as f:
        writer = csv.DictWriter(f, fieldnames=list(result[0]), lineterminator="\n")
        writer.writeheader()
        writer.writerows(result)
    print("All fields in forest/areas.csv independently reproduced.")
    for key in result[0]:
        if key.endswith("_pp"):
            macro = sum(r[key] for r in result) / len(result)
            pooled = sum(r[key] * r["n"] for r in result) / len(rows)
            print(f"{key}  equal-area {macro:+.6f}  pooled {pooled:+.6f}")


if __name__ == "__main__":
    main()
