"""Paired, aggregate-only reference test for the IDA alpha-power calculation.

Usage: python -B baseline.py CACHE
The cache is produced by fetch_baselines.py. This script never uses a network.
"""
import argparse
from collections import Counter
from hashlib import sha256
from math import comb, exp
from pathlib import Path

import numpy as np

from signals import alpha_uv2


MANIFEST = "7f5d16957d8ee7bce86cc7ccba0e5994f63f33781607eb3f838392d49311a208"
FS = 160
N = FS * 4
N_EPOCHS = 14
LABELS = ("O1", "OZ", "O2")


def require(ok, why):
    if not ok:
        raise ValueError(why)


def verify_cache(cache):
    """Return verified bytes so the analysis cannot reopen a changed file."""
    manifest = (cache / "SHA256SUMS.txt").read_bytes()
    require(sha256(manifest).hexdigest() == MANIFEST, "unexpected release manifest")
    expected = {}
    for line in manifest.decode("ascii").splitlines():
        checksum, name = line.split()
        name = name.removeprefix("./")
        require(name not in expected, "duplicate manifest path")
        expected[name] = checksum
    files = {}
    missing = damaged = 0
    for sid in range(1, 110):
        folder = f"S{sid:03d}"
        for run in (1, 2):
            name = f"{folder}R{run:02d}.edf"
            path = cache / name
            if not path.is_file():
                missing += 1
                continue
            data = path.read_bytes()
            if sha256(data).hexdigest() != expected.get(folder + "/" + name):
                damaged += 1
                continue
            files[sid, run] = data
    require(len(files) == 218, f"cache refused: missing {missing}, damaged {damaged}")
    return files


def decode(data):
    """Reader restricted to the pinned release's continuous 64+1 EDF+ layout."""
    n = int(data[252:256])
    records = int(data[236:244])
    header = int(data[184:192])
    require(data[:8].strip() == b"0" and data[192:197] == b"EDF+C", "unexpected format")
    require(n == 65 and header == 256 * (n+1), "unexpected channel layout")
    require(records > 0 and float(data[244:252]) == 1, "unexpected record duration")
    fields = []
    pos = 256
    for width in (16, 80, 8, 8, 8, 8, 8, 80, 8, 32):
        fields.append([data[j:j+width].strip() for j in range(pos, pos+n*width, width)])
        pos += n*width
    require(pos == header and fields[0][-1] == b"EDF Annotations", "bad EDF+ header")
    counts = [int(v) for v in fields[8]]
    require(counts == [FS]*64 + [80], "unexpected signal sample counts")
    require(len(data) == header + 2*records*sum(counts), "bad EDF+ data length")
    labels = [v.decode("ascii").upper().rstrip(".") for v in fields[0]]
    require(all(labels.count(ch) == 1 for ch in LABELS), "missing or duplicate channel")
    raw = np.frombuffer(data, dtype="<i2", offset=header).reshape(records, sum(counts))
    signals, rails = [], []
    for ch in LABELS:
        i = labels.index(ch)
        require(fields[2][i] == b"uV", "channel must be in microvolts")
        p0, p1, d0, d1 = (float(fields[f][i]) for f in (3, 4, 5, 6))
        require(d0 < d1 and p0 < p1, "invalid EDF+ calibration")
        j = sum(counts[:i])
        values = raw[:, j:j+FS].reshape(-1).astype(float)
        rails.append((values <= d0) | (values >= d1))
        signals.append(p0 + (values-d0)*((p1-p0)/(d1-d0)))
    return np.array(signals), np.array(rails), records


# Check the FFT by evaluating the 17 terms directly from sines and cosines.
index = np.arange(N)
hann = (1 - np.cos(2*np.pi*index/(N-1))) / 2
phase = (2*np.pi/N)*np.outer(index, np.arange(32, 49))
cosine, sine = np.cos(phase), np.sin(phase)


def check_spectrum(windows, power):
    x = windows.reshape(-1, N)
    y = (x-x.mean(axis=1, keepdims=True))*hann
    independent = 2*((y @ cosine)**2 + (y @ sine)**2).sum(axis=1)/(N*(hann**2).sum())
    require(np.allclose(power.ravel(), independent, rtol=1e-10, atol=1e-12),
            "FFT disagrees with direct Fourier calculation")


def summarize(data, quality):
    x, rail, duration = decode(data)
    quality[f"duration {duration} s"] += 1
    n = min(N_EPOCHS, (x.shape[1]-N)//N)
    require(n > 0, "no usable full epochs")
    slab = slice(N, (n+1)*N)
    windows = x[:, slab].reshape(3, n, N)
    quality["unavailable planned epochs"] += N_EPOCHS-n
    quality["scored epochs"] += n
    quality["channel-epochs"] += 3*n
    quality["flat channel-epochs"] += int((np.ptp(windows, axis=-1) == 0).sum())
    quality["channel-epochs touching or beyond digital limits"] += int(
        rail[:, slab].reshape(3, n, N).any(axis=-1).sum())
    power = np.array([[alpha_uv2(epoch, FS) for epoch in channel] for channel in windows])
    require(np.isfinite(power).all() and (power > 0).all(), "invalid log-power input")
    check_spectrum(windows, power)
    return float(np.median(np.log(power).mean(axis=0)))


def paired(differences):
    pos = int((differences > 0).sum())
    neg = int((differences < 0).sum())
    n = pos+neg
    count = sum(comb(n, k) for k in range(min(pos, neg)+1))
    p = min(1, 2*count/(2**n))
    return pos, neg, len(differences)-n, p


def main(cache):
    files = verify_cache(cache)
    quality = Counter()
    scores = {key: summarize(data, quality) for key, data in files.items()}
    diff = np.array([scores[i, 2]-scores[i, 1] for i in range(1, 110)])
    pos, neg, tied, p = paired(diff)
    median = float(np.median(diff))
    print("EEG Motor Movement/Imagery Dataset v1.0.0 | R02 closed minus R01 open")
    print("SHA-256 manifest", MANIFEST)
    print(f"Verified {len(files)} EDF+ files. Missing 0. Damaged 0. Pairs {len(diff)}.")
    for name, count in sorted(quality.items()):
        print(f"{name}: {count}")
    print("FFT versus direct Fourier sum: all channel-epochs agree.")
    print(f"Positive {pos}, negative {neg}, tied {tied}.")
    print(f"Median paired natural-log power difference {median:.9f}")
    print(f"Exponential of paired median {exp(median):.9f}")
    print(f"Two-sided exact sign test p = {p:.12g}")
    print("Reference contrast only. No IDA-specific intervention or prediction tested.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("cache", type=Path)
    main(parser.parse_args().cache)
