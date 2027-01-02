"""Exact two-worker model selection test. Optionally pass the ranking.py folder."""
from fractions import Fraction as F
from itertools import combinations_with_replacement, product
from pathlib import Path
import sys

if not __debug__:
    raise RuntimeError("Run without -O")


def auc(ps, ns):
    return F(sum(2 * (p > n) + (p == n) for p in ps for n in ns),
             2 * len(ps) * len(ns))


def metrics(rows, key):
    ps = [row[key] for row in rows if row[0]]
    ns = [row[key] for row in rows if not row[0]]
    ap = sum(F(sum(v >= p for v in ps), sum(v >= p for v in ps + ns))
             for p in ps) / len(ps)
    return auc(ps, ns), ap


# Worker A/B is independent of the label. Each gets ten positives and ten negatives.
# All scores in this example are exactly representable in binary16.
rows = [(int(i < 10), 2 * w + int(i < 10), 1 if i < 9 else -1 if i == 9 else 0)
        for w in range(2) for i in range(20)]
layouts = [(rows[:20], rows[20:]), (rows[::2], rows[1::2])]
if len(sys.argv) > 1:
    sys.path.insert(0, str(Path(sys.argv[1]).resolve()))
    from ranking import BinaryRanks
    import numpy as np

for idx in (1, 2):
    pooled = metrics(rows, idx)
    assert pooled == [(F(3, 4), F(5, 6)), (F(9, 10), F(19, 20))][idx-1]
    print("Model", "AB"[idx-1], "pooled AUC and AP", *pooled)
    for name, workers in zip(("blocked", "striped"), layouts):
        local = [metrics(group, idx) for group in workers]
        mean = tuple((a+b)/2 for a, b in zip(*local))
        print(name, "mean of worker values", *mean)
        assert mean == ((F(1), F(1)) if idx == 1 and name == "blocked" else pooled)
        if len(sys.argv) > 1:
            merged = BinaryRanks()
            for group in workers:
                y = [r[0] for r in group]
                x = np.array([r[idx] for r in group], dtype=np.float16)
                merged.merge(BinaryRanks().update(y, x))
            assert merged.exact_auc() == pooled[0]
            assert all(abs(float(ref) - est) < 1e-14
                       for ref, est in zip(pooled, merged.scores()))
if len(sys.argv) > 1:
    print("Merged implementation verified for both layouts and both models.")

# Future answers only. No current value in any signature.
hist = list(combinations_with_replacement(range(4), 3))
signatures = {tuple([auc(p+(i,), n) for i in range(4)] +
                    [auc(p, n+(i,)) for i in range(4)])
              for p, n in product(hist, repeat=2)}
assert len(signatures) == 400
print("All 400 spectra distinguished using one-row future AUC alone.")
