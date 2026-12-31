"""Independent R516 Kingston check. Python 3.11 and NumPy, no network.

Usage: python -B check_data.py [kingston_zenodo.zip]
Source: https://doi.org/10.5281/zenodo.24350658
Only stdout is produced. All tests use exact integer counts until display.
"""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from io import BytesIO
from itertools import combinations
import json
from pathlib import Path
import sys
from zipfile import ZipFile

import numpy as np


DIGEST = "fde82ffdcb35c9461aafb53cbf54f65bda9e27662bd6b933fb5753951b9e8cd9"
CAMPAIGNS = ("zero_iq/20261107T073452Z", "zero_iq_energy_matched/20261107T075634Z")
N, JOBS = 1024, 40
QUBITS = [48, 49, 50]


def read_errors(z, campaign):
    root = "silentnoisehun-quantum-space-memory-68f84f0/measurement_raw/" + campaign + "/"
    spec = json.loads(z.read(root + "campaign.json"))
    assert not spec["dry_run"] and spec["backend"] == "ibm_kingston"
    assert spec["pairs"] == spec["completed_pairs"] == JOBS
    assert spec["physical_qubits"] == QUBITS and spec["shots"] == N
    last, ids, ties = 0, set(), 0
    errors = np.empty((JOBS, 2, N, 3), dtype=np.int8)
    for j in range(JOBS):
        base = root + f"pair{j:03d}"
        meta = json.loads(z.read(base + ".json"))
        assert meta["pair"] == j
        b = meta["B"]
        assert last < b["t_submit"] < b["t_done"]
        last = b["t_done"]
        ids.add(b["job_id"])
        with np.load(BytesIO(z.read(base + ".npz")), allow_pickle=False) as a:
            def table(key):
                v = a["B__" + key]
                assert v.shape == (N, 3) and np.iscomplexobj(v) and np.isfinite(v).all()
                return v.astype(np.complex128)

            def endpoint(u):
                v = table(f"cal{u}__c")
                return np.median(v.real, axis=0) + 1j * np.median(v.imag, axis=0)

            lo, hi = endpoint(0), endpoint(1)
            axis = hi - lo
            assert np.all(axis != 0)
            for u in range(2):
                x = table(f"ctrl_u{u}__c1")
                delta = ((x - (lo + hi) / 2) * axis.conj()).real
                ties += np.count_nonzero(delta == 0)
                assert np.array_equal(delta > 0, ((x - lo) / axis).real > 0.5)
                errors[j, u] = (delta > 0) != u
    assert len(ids) == JOBS
    print(f"\n{campaign}   jobs={JOBS}  rows={2*JOBS*N}  midpoint_ties={ties}")
    print("wrong by u and qubit", errors.sum(axis=(0, 2)).tolist())
    return errors


def sign_p(plus, minus):
    """Twice the lower fair-binomial tail at the rarer sign, capped at 1."""
    n = plus + minus
    term = total = 1
    for k in range(1, min(plus, minus) + 1):
        term = term * (n + 1 - k) // k
        total += term
    return min(Fraction(1), Fraction(2 * total, 1 << n))


def mask(x):
    return int.from_bytes(np.packbits(x, bitorder="little").tobytes(), "little")


def shifts(x, y):
    """Total D for each cyclic offset k with y[i+k mod N], x held fixed.

    D(k) = sum_i (x[i] - x[i xor 1]) * y[(i+k) mod N].
    Two bit masks and a duplicated y word give every integer score directly.
    """
    coeff = x - x.reshape(-1, 2)[:, ::-1].reshape(-1)
    pos, neg = mask(coeff > 0), mask(coeff < 0)
    yy = mask(y)
    yy |= yy << N
    values = [((yy >> k) & pos).bit_count() - ((yy >> k) & neg).bit_count()
              for k in range(N)]
    assert sum(values) == 0
    for k in (0, 1, 2, 127, N//2, N-1):
        yr = np.roll(y, -k)
        reference = ((x[::2] - x[1::2]) * (yr[::2] - yr[1::2])).sum()
        assert values[k] == reference
    return values


def cyclic_test(x, y, observed):
    """One independent shift per job, shared between that job's two controls."""
    totals = {0: 1}
    observed_jobs, before, after = [], 0, 0
    for j in range(JOBS):
        s0, s1 = (shifts(x[j, u], y[j, u]) for u in (0, 1))
        s = [a + b for a, b in zip(s0, s1)]
        observed_jobs.append(s[0])
        before += s[-1]
        after += s[1]
        hist = Counter(s)
        conv = Counter()
        for a, na in totals.items():
            for b, nb in hist.items():
                conv[a + b] += na * nb
        totals = conv
    assert sum(observed_jobs) == observed
    assert sum(totals.values()) == N**JOBS
    assert sum(k * v for k, v in totals.items()) == 0
    tail = sum(v for k, v in totals.items() if abs(k) >= abs(observed))
    return Fraction(tail, N**JOBS), observed_jobs, before, after


def analyse(e, r, s):
    x, y = e[..., r], e[..., s]
    d = (x[..., ::2] - x[..., 1::2]) * (y[..., ::2] - y[..., 1::2])
    plus, minus = (int(np.count_nonzero(d == sign)) for sign in (1, -1))
    total = plus - minus
    p = sign_p(plus, minus)
    corrected = min(1, 6*p)
    cy, jobs, lag_m, lag_p = cyclic_test(x, y, total)
    assert np.array_equal(d.sum(axis=(1, 2)), jobs)
    same = int((x*y).sum())
    cross = int((x*y.reshape(JOBS, 2, -1, 2)[..., ::-1].reshape(x.shape)).sum())
    assert same - cross == total
    random = Fraction(int((x.sum(axis=-1) * y.sum(axis=-1)).sum()), N)
    scale = Fraction(10000, x.size)
    print(f"{QUBITS[r]}-{QUBITS[s]}  plus={plus} minus={minus} D={total} "
          f"p={float(p):.12g} bonf={float(corrected):.12g} cyclic={float(cy):.12g}")
    print(f"  same={same} crossed={cross} allperm_mean={float(random):.9f} "
          f"per10k_cross={float(total*scale):.7f} per10k_allperm={float((same-random)*scale):.7f}")
    print("  control (plus,minus,D)", [(int((du > 0).sum()), int((du < 0).sum()), int(du.sum()))
                                       for du in (d[:, 0], d[:, 1])],
          f"shift D(-1)={lag_m} D(+1)={lag_p}")
    print("  job D", *jobs)
    return (1 if total > 0 else -1) if corrected <= Fraction(1, 20) else 0


def main():
    path = (Path(sys.argv[1]) if len(sys.argv) > 1 else
            Path("kingston_zenodo.zip"))
    raw = path.read_bytes()
    assert sha256(raw).hexdigest() == DIGEST
    print("Kingston R516   sha256", DIGEST)
    print("Exact inclusive two-sided p. Cyclic tail uses |D| over 1024^40 shifts.")
    print("D(k) pairs row i of the first channel with row i+k of the second, cyclically.")
    print("Job/control boundaries preserved. Row order does not certify elapsed time.")
    needed = next(n for n in range(1, 100) if 6*sign_p(n, 0) <= Fraction(1, 20))
    print(f"At least {needed} informative signs needed per test even with unanimous direction.")
    pairs = list(combinations(range(3), 2))
    signs = []
    with ZipFile(BytesIO(raw)) as z:
        for campaign in CAMPAIGNS:
            data = read_errors(z, campaign)
            signs.append([analyse(data, r, s) for r, s in pairs])
    passed = [(QUBITS[r], QUBITS[s]) for (r, s), a, b in zip(pairs, *signs) if a == b != 0]
    print("\nSame direction with six-way Bonferroni p <= 0.05 in each campaign", passed)


if __name__ == "__main__":
    main()
