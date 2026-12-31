"""Post hoc Kingston A readout. python -B concordance.py PATH_TO_RELEASE_ZIP

Python 3.11 and NumPy. No writes. Source https://doi.org/10.5281/zenodo.24350658
"""
from collections import Counter
from fractions import Fraction as Q
from hashlib import sha256
from io import BytesIO
from itertools import product
import json
from math import comb, log2
from pathlib import Path
import sys
from zipfile import ZipFile

import numpy as np


DIGEST = "fde82ffdcb35c9461aafb53cbf54f65bda9e27662bd6b933fb5753951b9e8cd9"
BASE = "silentnoisehun-quantum-space-memory-68f84f0/measurement_raw/"
RUNS = ("zero_iq/20261107T073452Z", "zero_iq_energy_matched/20261107T075634Z")
N = 1024
PAIRS = comb(N, 2)


def read(z, run, seen):
    root = BASE + run + "/"
    cfg = json.loads(z.read(root + "campaign.json"))
    assert cfg["backend"] == "ibm_kingston" and cfg["dry_run"] is False
    assert cfg["pairs"] == cfg["completed_pairs"] == 40
    assert cfg["shots"] == N and cfg["physical_qubits"] == [48, 49, 50]
    b = np.array(cfg["secret_bits"], dtype=np.int64)
    rng = np.random.default_rng(cfg["seed"])
    cols = []
    for _ in range(3):
        col = np.array([1] * 20 + [0] * 20)
        rng.shuffle(col)
        cols.append(col)
    assert np.array_equal(b, np.stack(cols, axis=1))
    x = np.empty((40, 3, N, 3), dtype=np.complex128)
    for j in range(40):
        key = root + f"pair{j:03d}"
        meta = json.loads(z.read(key + ".json"))
        assert meta["pair"] == j and meta["secret_bits"] == b[j].tolist()
        assert meta["A"]["t_done"] <= meta["B"]["t_submit"]
        job = meta["A"]["job_id"]
        assert job not in seen
        seen.add(job)
        with np.load(BytesIO(z.read(key + ".npz")), allow_pickle=False) as d:
            for k, name in enumerate(("A__c", "B__cal0__c", "B__cal1__c")):
                a = d[name]
                assert a.shape == (N, 3) and np.iscomplexobj(a) and np.isfinite(a).all()
                x[j, k] = a

    def center(y):
        return np.median(y.real, axis=(0, 1)) + 1j * np.median(y.imag, axis=(0, 1))

    axis = center(x[:, 2]) - center(x[:, 1])
    assert np.all(abs(axis) > 0)
    return x[:, 0], b, axis


def kendall_numerator(x, y):
    """Exact concordant minus discordant. Process equal-x groups together."""
    _, v = np.unique(y, return_inverse=True)
    order = np.argsort(x)
    u, w = x[order], (v[order] + 1).tolist()
    tree = [0] * (len(w) + 1)
    total = a = 0
    while a < len(w):
        b = a + 1
        while b < len(w) and u[b] == u[a]:
            b += 1
        for k in w[a:b]:
            # Number below k plus number at or below k, minus all earlier.
            total -= a
            for i in (k - 1, k):
                while i:
                    total += tree[i]
                    i -= i & -i
        for k in w[a:b]:
            while k < len(tree):
                tree[k] += 1
                k += k & -k
        a = b
    return total


def direct(x, y):
    a, b = np.triu_indices(len(x), 1)
    return int(np.sum(np.sign(x[a] - x[b]) * np.sign(y[a] - y[b])))


def all_pairs(x):
    return np.array([[[kendall_numerator(a, b) for b in y.imag.T]
                      for a in y.real.T] for y in x], dtype=np.int64)


def paired(x, axis, shift=0):
    d = (x[:, ::2] - x[:, 1::2]) / axis
    r = np.sign(d.real).astype(np.int64)
    i = np.sign(d.imag).astype(np.int64)
    return r.transpose(0, 2, 1) @ np.roll(i, -shift, axis=1)


def totals(t):
    local = np.diagonal(t, axis1=1, axis2=2)
    return t.sum(axis=1) - local, t.sum(axis=2) - local, local


def ties(x):
    _, m = np.unique(x, return_counts=True)
    return int(m @ (m - 1)) // 2


def hits(x, b):
    return (1 + np.sign(x) * (2 * b - 1)) / 2


def convolve(a, b):
    out = Counter()
    for s, n in a.items():
        for v, m in b.items():
            out[s + v] += n * m
    return out


def centered_tail(law, obs):
    n = sum(law.values())
    m = sum(v * c for v, c in law.items())
    k = sum(c for v, c in law.items() if abs(n * v - m) >= abs(n * obs - m))
    return k, n, m / n


def balanced(d, b):
    """Independent balanced columns, fixed prediction table, two-sided."""
    law = {0: 1}
    for col in d.T.tolist():
        dp = {(0, 0): 1}
        for v in col:
            nxt = Counter()
            for (k, s), count in dp.items():
                nxt[k, s - v] += count
                if k < 20:
                    nxt[k + 1, s + v] += count
            dp = nxt
        law = convolve(law, {s: n for (k, s), n in dp.items() if k == 20})
    assert sum(law.values()) == comb(40, 20) ** 3
    return centered_tail(law, int((d * (2 * b - 1)).sum()))


def margins(d, b, block=40):
    """Also fix each job's weight. Optionally fix column totals by block."""
    law = {0: 1}
    obs = 0
    for start in range(0, 40, block):
        x, y = d[start:start + block], b[start:start + block]
        mixed = np.ptp(y, axis=1) > 0
        x, y = x[mixed], y[mixed]
        obs += int((x * (2 * y - 1)).sum())
        i, j, _ = y.sum(axis=0).tolist()
        dp = {(0, 0, 0): 1}
        for row, w in zip(x, y.sum(axis=1)):
            opts = [(a, c, int(row @ (2 * np.array([a, c, e]) - 1)))
                    for a, c, e in product(range(2), repeat=3) if a + c + e == w]
            nxt = Counter()
            for (u, v, s), count in dp.items():
                for a, c, r in opts:
                    if u + a <= i and v + c <= j:
                        nxt[u + a, v + c, s + r] += count
            dp = nxt
        law = convolve(law, {s: n for (u, v, s), n in dp.items() if (u, v) == (i, j)})
    assert obs in law
    return obs, centered_tail(law, obs)


def row_bound(success):
    """Positive-part inequality for three dependent Binomial(40, 1/2) totals."""
    return min((Q(3 * sum((j - t) * comb(40, j) for j in range(t + 1, 41)),
                  2**40 * (success - 3 * t)), t)
               for t in range(41) if 3 * t < success)


def fixed_patterns(d, b):
    """Shuffle complete observed label vectors among jobs of equal weight."""
    law = {0: 1}
    obs = 0
    for w in (1, 2):
        held = b.sum(axis=1) == w
        x, y = d[held], b[held]
        obs += int((x * (2 * y - 1)).sum())
        i, j, _ = (y == (2 - w)).sum(axis=0).tolist()
        dp = {(0, 0, 0): 1}
        for row in x:
            nxt = Counter()
            for k in range(3):
                r = (3 - 2 * w) * int(2 * row[k] - row.sum())
                for (u, v, s), count in dp.items():
                    if u + (k == 0) <= i and v + (k == 1) <= j:
                        nxt[u + (k == 0), v + (k == 1), s + r] += count
            dp = nxt
        sub = {s: n for (u, v, s), n in dp.items() if (u, v) == (i, j)}
        assert sum(sub.values()) == comb(len(x), i) * comb(len(x) - i, j)
        law = convolve(law, sub)
    assert obs in law
    k, n, _ = centered_tail(law, obs)
    return k / n


def by_channel(d, b, j):
    """Hold other labels fixed and preserve target totals in each stratum."""
    group = np.delete(b, j, axis=1) @ [1, 2]
    law = {0: 1}
    for label in range(4):
        mask = group == label
        goal = int(b[mask, j].sum())
        dp = {(0, 0): 1}
        for v in d[mask, j].tolist():
            nxt = Counter()
            for (k, s), count in dp.items():
                nxt[k, s - v] += count
                if k < goal:
                    nxt[k + 1, s + v] += count
            dp = nxt
        sub = {s: n for (k, s), n in dp.items() if k == goal}
        assert sum(sub.values()) == comb(int(mask.sum()), goal)
        law = convolve(law, sub)
    k, n, _ = centered_tail(law, int(d[:, j] @ (2 * b[:, j] - 1)))
    return k / n


def other_checks(col, b):
    d = np.sign(col)
    print("    I fixed pattern p %.9g, by channel given other labels p" % fixed_patterns(d, b),
          " ".join("%.9g" % by_channel(d, b, j) for j in range(3)))
    mixed = np.ptp(b, axis=1) > 0
    u = 3 - 2 * b[mixed].sum(axis=1, keepdims=True)
    rank = col[mixed] * u
    winners = rank == rank.max(axis=1, keepdims=True)
    correct = ((2 * b[mixed] - 1) * u > 0) & winners
    print("    I minority index given weight %.2f/%d" %
          ((correct.sum(axis=1) / winners.sum(axis=1)).sum(), mixed.sum()))


def entropy(x):
    return -sum((n / len(x)) * log2(n / len(x)) for n in Counter(x).values())


def binary_entropy(e):
    return -sum(p * log2(p) for p in (e, 1 - e) if p)


def info(s, b):
    d = np.sign(s)
    e = 1 - hits(s, b).mean(axis=0)
    h = sum(binary_entropy(v) for v in e)
    emp = [1 + entropy(list(x)) - entropy(list(zip(x, y))) for x, y in zip(d.T, b.T)]
    print("  information in bits, empirical law")
    print("    binary error bound, pooled %.9f by channel %.9f" %
          (1 - binary_entropy(e.mean()), 1 - h / 3))
    print("    actual mean I(bit; prediction | channel) %.9f" % np.mean(emp))
    print("    vector entropy %.9f vector lower bound %.9f" %
          (entropy(list(map(tuple, b))), entropy(list(map(tuple, b))) - h))


def report_table(name, t, b):
    col, row, local = totals(t)
    print(" ", name)
    for key, data in (("I column", col), ("R row", row), ("local", local)):
        a = hits(data, b)
        print("    %-8s %5.1f/120 %s" % (key, a.sum(), a.sum(axis=0).tolist()))


def report(run, x, b, axis, other):
    print("\n" + run)
    t = all_pairs(x)
    s, r, _ = totals(t)
    # Check all raw integer counts under an arbitrary common row permutation.
    perm = np.random.default_rng(516).permutation(N)
    assert np.array_equal(t, all_pairs(x[:, perm]))
    for i, j in product(range(3), repeat=2):
        assert t[0, i, j] == direct(x[0, :, i].real, x[0, :, j].imag)
    print("  direct pair check job 0 and common row shuffle all jobs passed")
    tr, ti = [np.array([[ties(v) for v in a.T] for a in z]) for z in (x.real, x.imag)]
    penalty = tr[:, :, None] + ti[:, None, :]
    margin = (abs(s) - totals(penalty)[0]).min()
    assert margin > 0
    print("  tied pairs across jobs R=%d I=%d minimum I vote tie margin=%d" %
          (tr.sum(), ti.sum(), margin))
    report_table("raw all pairs", t, b)
    print("  raw hits for each target j using only R_i and I_j, rows i")
    for v in hits(t, b[:, None, :]).sum(axis=0):
        print("   ", v.tolist())
    print("  mean tau-a times target sign, rows i")
    for v in (t * (2 * b[:, None, :] - 1)).mean(axis=0) / PAIRS:
        print("   ", " ".join("%+.7f" % z for z in v))
    mixed = np.ptp(b, axis=1) > 0
    print("  I mixed %.1f/%d, whole-job successes %d/40" %
          (hits(s, b)[mixed].sum(), 3 * mixed.sum(), (np.sign(s) == 2 * b - 1).all(axis=1).sum()))
    for mode, score in (("I", s), ("R", r)):
        d = np.sign(score)
        k, n, mid = balanced(d, b)
        assert mid == 0
        print("  %s balanced two-sided %d/%d = %.10g" % (mode, k, n, k / n))
        for block in (40, 10):
            obs, (k, n, mid) = margins(d, b, block)
            print("  %s weight + block %d observed %d mean %.8f two-sided %d/%d = %.10g" %
                  (mode, block, obs, mid, k, n, k / n))
    tail, threshold = row_bound(int(hits(s, b).sum()))
    print("  row permutation I one-sided upper bound %s = %.10g at t=%d" %
          (tail, tail, threshold))
    other_checks(s, b)
    info(s, b)
    report_table("raw disjoint pairs", paired(x, 1), b)
    report_table("own B axis disjoint pairs", paired(x, axis), b)
    report_table("own B axis all pairs", all_pairs(x / axis), b)
    report_table("other B axis disjoint pairs", paired(x, other), b)
    report_table("other B axis all pairs", all_pairs(x / other), b)
    col, row, _ = totals(paired(x, axis))
    lag = totals(paired(x, axis, shift=1))[0]
    print("  own B axis disjoint diagnostics")
    other_checks(col, b)
    for name, v in (("I", np.sign(col)), ("R", np.sign(row)),
                    ("I-R", np.sign(col) - np.sign(row)),
                    ("I-lag", np.sign(col) - np.sign(lag))):
        obs, (k, n, mid) = margins(v, b)
        print("  own B disjoint %s weight + margins observed %d mean %.8f p %.10g" %
              (name, obs, mid, k / n))
    for key, v in (("I", col), ("I-R", col - row)):
        _, (k, n, _) = margins(v, b, 10)
        print("  own B disjoint unthresholded %s fixed pattern p %.9g block 10 p %.9g" %
              (key, fixed_patterns(v, b), k / n))


if __name__ == "__main__":
    if not __debug__ or len(sys.argv) != 2:
        raise SystemExit("Use python -B concordance.py PATH_TO_RELEASE_ZIP with assertions enabled")
    raw = Path(sys.argv[1]).read_bytes()
    assert sha256(raw).hexdigest() == DIGEST
    print("Post hoc Kingston, A readout. Zip SHA256", DIGEST)
    print("Raw all-pair denominator", PAIRS, "per job and ordered channel pair")
    a, c = np.array([0, 1, 0, 1, 1, 2]), np.array([1, 0, 1, 0, 1, 0])
    assert kendall_numerator(a, c) == direct(a, c)
    with ZipFile(BytesIO(raw)) as z:
        ids = set()
        data = [read(z, run, ids) for run in RUNS]
    print("Distinct A jobs", len(ids), "and both assignment shuffles reproduced")
    for i, run in enumerate(RUNS):
        report(run, *data[i], data[1 - i][2])
