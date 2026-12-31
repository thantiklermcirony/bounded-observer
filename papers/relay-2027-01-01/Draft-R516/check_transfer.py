"""Independent Plan transfer analysis for archived Kingston A records.

Run with Python 3.11 and NumPy, optionally passing the path to the original
archive (https://doi.org/10.5281/zenodo.24350658). Writes only to stdout.
All primary assignment probabilities use integer counts with exact ties.
"""
from collections import Counter
from fractions import Fraction
from hashlib import sha256
from io import BytesIO
import json
from math import comb
from pathlib import Path
import sys
from zipfile import ZipFile

import numpy as np


DIGEST = "fde82ffdcb35c9461aafb53cbf54f65bda9e27662bd6b933fb5753951b9e8cd9"
CAMPAIGNS = ("zero_iq/20261107T073452Z", "zero_iq_energy_matched/20261107T075634Z")
JOBS, ROWS = 40, 1024


def records(archive, campaign):
    prefix = "silentnoisehun-quantum-space-memory-68f84f0/measurement_raw/" + campaign + "/"
    spec = json.loads(archive.read(prefix + "campaign.json"))
    assert spec["backend"] == "ibm_kingston" and not spec["dry_run"]
    assert spec["physical_qubits"] == [48, 49, 50]
    assert spec["completed_pairs"] == spec["pairs"] == JOBS and spec["shots"] == ROWS
    bits = np.array(spec["secret_bits"], dtype=np.int64)
    # Verify balanced, separately shuffled assignments against the source seed.
    rng = np.random.default_rng(spec["seed"])
    expected = np.column_stack([rng.permutation([1]*20 + [0]*20) for _ in range(3)])
    assert np.array_equal(bits, expected)
    seen_ids, seen_tables, last = set(), set(), 0
    arrays = np.empty((3, JOBS, ROWS, 3), dtype=np.complex128)
    for j in range(JOBS):
        base = prefix + f"pair{j:03d}"
        meta = json.loads(archive.read(base + ".json"))
        assert meta["pair"] == j and np.array_equal(meta["secret_bits"], bits[j])
        if campaign == CAMPAIGNS[1]:
            assert meta["A_physical_pulses_per_qubit"] == [2, 2, 2]
        for block in ("A", "B"):
            job = meta[block]
            assert last < job["t_submit"] < job["t_done"] and job["job_id"] not in seen_ids
            seen_ids.add(job["job_id"])
            last = job["t_done"]
        with np.load(BytesIO(archive.read(base + ".npz")), allow_pickle=False) as a:
            for i, key in enumerate(["A__c", "B__cal0__c", "B__cal1__c"]):
                v = a[key]
                assert np.iscomplexobj(v) and v.shape == (ROWS, 3) and np.isfinite(v).all()
                fingerprint = sha256(v.tobytes()).digest()
                assert fingerprint not in seen_tables
                seen_tables.add(fingerprint)
                arrays[i, j] = v
    return bits, arrays[0], arrays[1:]


def axis(calibration):
    centers = (np.median(calibration.real, axis=(1, 2)) +
               1j*np.median(calibration.imag, axis=(1, 2)))
    v = centers[1] - centers[0]
    assert np.all(v != 0)
    return v


def signs(observations, v):
    # Offsets disappear before projection. No bit assignments are available here.
    differences = observations[:, ::2] - observations[:, 1::2]
    projected = differences * v.conj()
    return (np.sign(projected.real).astype(np.int64),
            np.sign(projected.imag).astype(np.int64))


def contrasts(r, i, offset=0):
    # Positive offset pairs R[t] with I[t+offset] within the same job.
    c = r.transpose(0, 2, 1) @ np.roll(i, -offset, axis=1)
    c[:, np.arange(3), np.arange(3)] = 0
    return c


def assignment_counts(pred):
    """Count twice the correct answers for a single balanced qubit assignment."""
    pos, neg, tie = (int((pred == sign).sum()) for sign in (1, -1, 0))
    assert pos + neg + tie == JOBS
    counts = Counter()
    for ones_on_pos in range(pos+1):
        for ones_on_neg in range(neg+1):
            ones_on_tie = JOBS//2 - ones_on_pos - ones_on_neg
            if 0 <= ones_on_tie <= tie:
                twice = 2 * (ones_on_pos + neg - ones_on_neg) + tie
                counts[twice] += (comb(pos, ones_on_pos) * comb(neg, ones_on_neg) *
                                  comb(tie, ones_on_tie))
    assert sum(counts.values()) == comb(JOBS, JOBS//2)
    assert all(counts[k] == counts[2*JOBS-k] for k in counts)
    return counts


def test(bits, scores):
    prediction = np.sign(scores)
    twice = 1 + (2*bits - 1)*prediction
    total = int(twice.sum())
    law = {0: 1}
    for column in prediction.T:
        h = assignment_counts(column)
        updated = Counter()
        for a, na in law.items():
            for b, nb in h.items():
                updated[a+b] += na*nb
        law = updated
    denominator = comb(JOBS, JOBS//2)**3
    assert sum(law.values()) == denominator
    above = Fraction(sum(v for k, v in law.items() if k >= total), denominator)
    below = Fraction(sum(v for k, v in law.items() if k <= total), denominator)
    both = Fraction(sum(v for k, v in law.items() if abs(k-bits.size) >= abs(total-bits.size)),
                    denominator)
    assert both == min(1, 2*min(above, below))
    return twice, above, below, both


def brief(bits, c):
    return tuple(float((1 + (2*bits-1)*np.sign(c.sum(axis=dim))).sum()) / 2
                 for dim in (2, 1))


def report(bits, c):
    total = c.sum(axis=(1, 2))
    weight = bits.sum(axis=1)
    homogeneous = (weight == 0) | (weight == 3)
    for label in (0, 3):
        v = total[weight == label]
        success = (1 + (1 if label else -1)*np.sign(v)).sum()/2
        print(f"  {int(label == 3)} repeated: {success:g}/{len(v)} mean={v.mean():.5g} scores={v.tolist()}")
    local = sum(int(((bits[:, i]-bits[:, j])*(c[:, i, j]-c[:, j, i])).sum())
                for i, j in [(0, 1), (0, 2), (1, 2)])
    assert local == int((bits * (c.sum(axis=2) - c.sum(axis=1))).sum())
    print(f"  mismatch localizer={local}")
    for name, dim in [("R", 2), ("I", 1)]:
        scores = c.sum(axis=dim)
        twice, upper, lower, both = test(bits, scores)
        correct = twice.sum()/2
        print(f"  {name} {correct:g}/{bits.size} mixed={twice[~homogeneous].sum()/2:g}/{bits[~homogeneous].size}"
              f" ties={(scores == 0).sum()} by_qubit={(twice.sum(axis=0)/2).tolist()}"
              f" p_upper={float(upper):.12g} p_lower={float(lower):.12g}"
              f" p_two={float(both):.12g} Bonf={float(min(1, 4*both)):.12g}")


def analysis(bits, a, cal, prior):
    v = axis(cal)
    r, i = signs(a, v)
    print(f"Projection sign zeros R={(r==0).sum()} I={(i==0).sum()}")
    c = contrasts(r, i)
    # Invariance to translating each job and channel, and reversing all pairs.
    translated = a - a[:, :1]
    assert np.array_equal(c, contrasts(*signs(translated, v)))
    assert np.array_equal(c, contrasts(*signs(a[:, ::-1], v)))
    print("Plan, same pair")
    report(bits, c)
    print("Plan, I shifted by one pair (+1)")
    report(bits, contrasts(r, i, 1))
    print("Additional descriptive checks, number correct (R,I)")
    first5 = contrasts(*signs(a, axis(cal[:, :5])))
    print("  axis only from B jobs 0-4, A jobs 5-39 /105", brief(bits[5:], first5[5:]))
    loo = np.stack([axis(np.delete(cal, j, axis=1)) for j in range(JOBS)])[:, None, :]
    print("  axis excludes current B job /120", brief(bits, contrasts(*signs(a, loo))))
    if prior is not None:
        print("  axis only from earlier campaign /120", brief(bits, contrasts(*signs(a, prior))))
    print("  shifted I by -1 /120", brief(bits, contrasts(r, i, -1)))
    print("  first and last 256 pairs /120",
          brief(bits, contrasts(r[:, :256], i[:, :256])),
          brief(bits, contrasts(r[:, 256:], i[:, 256:])))
    shifted = np.array([brief(np.roll(bits, k, axis=0), c) for k in range(1, JOBS)])
    print("  39 nonzero cyclic shifts of job labels /120",
          "min", tuple(shifted.min(axis=0).tolist()), "max", tuple(shifted.max(axis=0).tolist()))
    return v


def main():
    path = (Path(sys.argv[1]) if len(sys.argv) > 1 else
            Path("kingston_zenodo.zip"))
    raw = path.read_bytes()
    assert sha256(raw).hexdigest() == DIGEST
    print("Kingston transfer audit, sha256", DIGEST)
    print("Two-sided inclusive balanced assignment test. Bonferroni factor 4.")
    print("Repeated label denotes 000 or 111. Each bit tie earns half a point.")
    prior = None
    with ZipFile(BytesIO(raw)) as archive:
        for campaign in CAMPAIGNS:
            print("\n" + campaign)
            bits, a, cal = records(archive, campaign)
            prior = analysis(bits, a, cal, prior)


if __name__ == "__main__":
    main()
