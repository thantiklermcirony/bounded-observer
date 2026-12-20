"""Independent implementation of the locked UCI Landsat replay, standard library only."""

import hashlib
import zipfile
from bisect import bisect_right
from collections import Counter, defaultdict
from itertools import combinations
from pathlib import Path


HERE = Path(__file__).resolve().parent
SOURCE = HERE / "source" / "landsat.zip"
HASH = "7c54e0e11c872a1b0b647da370d596dcb06746159cce4121d92ccd70b7d7ce3c"
BANDS = (1, 2, 3, 4)
FEATURES = [(), *((b,) for b in BANDS), *combinations(BANDS, 2), BANDS]


def read_data(archive, filename, n):
    x, y = [], []
    for line in archive.read(filename).splitlines():
        fields = line.split()
        assert len(fields) == 37
        x.append(dict(zip(BANDS, map(int, fields[16:20]))))
        y.append(int(fields[-1]))
    assert len(x) == len(y) == n
    return x, y


def cutpoints(x):
    cuts = {}
    for b in BANDS:
        values = sorted(row[b] for row in x)
        cuts[b] = [values[(j * len(values)) // 8] for j in range(1, 8)]
    return cuts


def discretise(x, cuts):
    return [{b: bisect_right(cuts[b], row[b]) for b in BANDS} for row in x]


def cell(row, key):
    return tuple(row[k] for k in key)


def classifier(x, y, indices):
    # A separate contingency table for each observed subset.
    freq = {key: defaultdict(Counter) for key in FEATURES}
    for i in indices:
        for key in FEATURES:
            freq[key][cell(x[i], key)][y[i]] += 1
    mode = {}
    for key, table in freq.items():
        mode[key] = {c: min(labels, key=lambda k: (-labels[k], k))
                     for c, labels in table.items()}

    def predict(row, first, second=None, full=False):
        backoff = mode[first,].get((row[first],), mode[()][()])
        if full:
            return mode[BANDS].get(cell(row, BANDS), backoff)
        if second is None:
            return backoff
        key = tuple(sorted((first, second)))
        return mode[key].get(cell(row, key), backoff)

    return predict


def learn_choices(x, y):
    scores = {b: [Counter() for _ in range(8)] for b in BANDS}
    sizes = {b: Counter() for b in BANDS}
    for f in range(5):
        predict = classifier(x, y, (i for i in range(len(y)) if i % 5 != f))
        for i in range(f, len(y), 5):
            for b in BANDS:
                g = x[i][b]
                sizes[b][g] += 1
                for extra in BANDS:
                    if extra != b:
                        scores[b][g][extra] += int(predict(x[i], b, extra) == y[i])
    policy = {}
    for b in BANDS:
        choices = [a for a in BANDS if a != b]
        totals = {a: sum(r[a] for r in scores[b]) for a in choices}
        fixed = max(choices, key=totals.get)  # ordered low to high
        local = [max(choices, key=r.__getitem__) if sizes[b][g] else fixed
                 for g, r in enumerate(scores[b])]
        policy[b] = (fixed, local, totals, scores[b], sizes[b])
    return policy


def summary(hits):
    return f"{sum(hits)}/{len(hits)} ({100 * sum(hits) / len(hits):.2f}%)"


def main():
    assert hashlib.sha256(SOURCE.read_bytes()).hexdigest() == HASH
    with zipfile.ZipFile(SOURCE) as archive:
        training, y = read_data(archive, "sat.trn", 4435)
        cuts = cutpoints(training)
        train = discretise(training, cuts)
        rules = learn_choices(train, y)
        predict = classifier(train, y, range(len(y)))
        test, truth = read_data(archive, "sat.tst", 2000)
    # Commit each action using the starting value only, before scoring any policy.
    decisions = {b: [rules[b][1][bisect_right(cuts[b], row[b])] for row in test]
                 for b in BANDS}
    test = discretise(test, cuts)
    lines = ["Independent Landsat replay", "Archive SHA256 verified " + HASH,
             f"Training cutpoints {cuts}", "Band numbers 1-4. Bin numbers 0-7."]
    for key in FEATURES:
        if len(key) >= 2:
            occupied = {cell(row, key) for row in train}
            unseen = sum(cell(row, key) not in occupied for row in test)
            lines.append(f"Test rows falling back to the initial band for {key} = {unseen}")
    for b in BANDS:
        fixed, local, totals, scores, sizes = rules[b]
        additions = [a for a in BANDS if a != b]
        lines.extend(["", f"Starting band {b}", f"OOF correct {totals}",
                      f"Best fixed addition {fixed}", f"Local choices {local}",
                      f"Bin, training size, OOF correct for {additions}, test size"])
        test_sizes = Counter(row[b] for row in test)
        for g in range(8):
            lines.append(f"{g}, {sizes[g]}, {[scores[g][a] for a in additions]}, {test_sizes[g]}")
        used = Counter(decisions[b])
        lines.append("Test choices " + str({a: used[a] for a in additions}))
        single = [predict(row, b) == t for row, t in zip(test, truth)]
        full = [predict(row, b, full=True) == t for row, t in zip(test, truth)]
        pairs = {a: [predict(row, b, a) == t for row, t in zip(test, truth)]
                 for a in additions}
        adaptive = [predict(row, b, a) == t for row, a, t in zip(test, decisions[b], truth)]
        lines.append(f"Only {b}   " + summary(single))
        for a in additions:
            lines.append(f"Pair {b}+{a} " + summary(pairs[a]))
        lines.append("All four " + summary(full))
        lines.append("Adaptive " + summary(adaptive))
        joint = Counter(zip(adaptive, pairs[fixed]))
        w, l, c, m = (joint[True, False], joint[False, True],
                      joint[True, True], joint[False, False])
        assert w - l == sum(adaptive) - sum(pairs[fixed])
        lines.append(f"Adaptive vs fixed {fixed} wins {w}, losses {l}, ties {c+m} "
                     f"(both correct {c}, both missed {m})")
        lines.append(f"Difference {100 * (w-l)/len(truth):+.2f} percentage points")
    report = "\n".join(lines) + "\n"
    (HERE / "independent.txt").write_text(report, encoding="utf-8")
    print(report, end="")


if __name__ == "__main__":
    main()
