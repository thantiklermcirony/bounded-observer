"""Four controls and two joint settings in measured silicon-spin circuits.

Run with Python 3.9+ (standard library). Add --verify-data to verify the rows
against the public archive with one byte-range request. No files are written.

Source: Serwan Asaad and Mateusz Madzik, Figure 3 - Two-qubit GST (2021),
https://doi.org/10.6084/m9.figshare.14898978.v1 . CC BY 4.0 per DataCite
https://creativecommons.org/licenses/by/4.0/ . Adaptation: select 24 circuits
and reduce their processed counts to row totals, parity and label differences.
See Observed.md for assumptions. This is not an observed Bell score.
"""
import argparse
import hashlib
import math
import struct
import zlib
from urllib.request import Request, urlopen

URL = "https://ndownloader.figshare.com/files/28690164"
ARCHIVE_SIZE = 1191960577
START, LENGTH = 32694733, 14920
PATH = b"#041_2Q_GST_set_20-31-34/results.txt"
DIGEST = "ff8147136445ab1918da73396d0a7e5af0b29429a5a4e5010fe592c7b8ce6315"

# (retained shots, equal output bits, wrong label at the fixed-input site).
# Order is A0, A1, B0, B1, joint-A, joint-B. See circuits() for exact names.
DATA = {
    ("y", True): ((478, 7, 6), (479, 11, 2), (496, 14, 1), (471, 25, 7),
                  (487, 5, None), (480, 13, None)),
    ("x", True): ((479, 9, 6), (502, 13, 6), (498, 7, 0), (476, 15, 4),
                  (491, 11, None), (479, 15, None)),
    ("y", False): ((478, 4, 3), (472, 452, 8), (486, 5, 0), (493, 488, 2),
                   (481, 241, None), (484, 247, None)),
    ("x", False): ((473, 10, 7), (493, 476, 8), (491, 5, 1), (491, 483, 4),
                   (474, 237, None), (496, 219, None)),
}


def circuits(axis, interaction):
    a, b = "G" + axis + "i", "Gi" + axis
    gate = "Gcz" if interaction else ""
    return (a + gate + a, a + "GixGix" + gate + a,
            b + gate + b, "GxiGxi" + b + gate + b,
            a + b + gate + a, a + b + gate + b)


def download():
    # Read a single compressed text member. Do not extract or run archive code.
    end = START + LENGTH + 511
    req = Request(URL, headers={"Range": f"bytes={START}-{end}"})
    with urlopen(req, timeout=40) as source:
        expected = f"bytes {START}-{end}/{ARCHIVE_SIZE}"
        if source.status != 206 or source.headers.get("Content-Range") != expected:
            raise ValueError("Expected a bounded ZIP range. Try --results-file instead.")
        data = source.read(end - START + 1)
    if data[:4] != b"PK\x03\x04" or struct.unpack_from("<H", data, 8)[0] != 8:
        raise ValueError("Unexpected ZIP header")
    name, extra = struct.unpack_from("<HH", data, 26)
    if data[30:30 + name] != PATH:
        raise ValueError("ZIP file changed")
    start = 30 + name + extra
    return zlib.decompressobj(-15).decompress(data[start:start + LENGTH], 70000)


def verify(text):
    if hashlib.sha256(text).hexdigest() != DIGEST:
        raise ValueError("Expected the original results.txt bytes")
    head, *rows = text.decode("ascii").splitlines()
    if head != "## Columns = 00 count, 01 count, 10 count, 11 count":
        raise ValueError("Unexpected outcome order")
    counts = {}
    for row in rows:
        gate, *values = row.split()
        if gate in counts or len(values) != 4:
            raise ValueError(row)
        counts[gate] = tuple(map(int, values))
    if len(counts) != 1592:
        raise ValueError("Unexpected number of circuits")
    selected = set()
    for group, measurements in DATA.items():
        for i, gate in enumerate(circuits(*group)):
            raw = counts[gate]
            selected.add(gate)
            wrong = None
            if i < 4:
                # A controls check the second bit. B controls check the first.
                shift = i // 2
                wrong = sum(k for j, k in enumerate(raw) if (j >> shift) % 2 != i % 2)
            derived = sum(raw), raw[0] + raw[3], wrong
            if derived != measurements[i]:
                raise ValueError((gate, derived))
    if len(selected) != 24:
        raise ValueError("Overlapping rows")
    print("Verified all 24 reductions against the 1592-row source.")


def lower_probability(k, n, tail):
    # One-sided Clopper-Pearson lower endpoint, via P_p(X >= k) = tail.
    if not k:
        return 0.
    lo, hi = 0., 1.
    coef = [math.comb(n, i) for i in range(k, n + 1)]
    for _ in range(58):
        p = (lo + hi) / 2
        value = math.fsum(c * p**i * (1 - p)**(n - i)
                          for i, c in enumerate(coef, k))
        if value > tail:
            hi = p
        else:
            lo = p
    return lo


def summary(row):
    n, k, _ = row
    tail = 0.05 / (2 * 24)
    # Confidence intervals are conditional on a binomial model for each row.
    estimate = 1 - 2 * k / n
    low = 2 * lower_probability(n - k, n, tail) - 1
    high = 1 - 2 * lower_probability(k, n, tail)
    if not (-1 <= low <= estimate <= high <= 1):
        raise ArithmeticError(row)
    return estimate, low, high


def guess(c_lower):
    x = max(0., c_lower)
    return (1 + math.sqrt(1 - x*x)) / 2


def review():
    print("Conditional 95% simultaneous binomial intervals over 24 parities.")
    print("S is inferred under trusted axes. No CHSH trial records or external guesses.")
    for group, measurements in DATA.items():
        axis, interaction = group
        print(f"\n{axis} {'CZ' if interaction else 'omitted'}")
        metrics = list(map(summary, measurements))
        for name, row, stats in zip(circuits(*group), measurements, metrics):
            n, k, wrong = row
            t, l, h = stats
            print(f"{name:19s} n={n} equal={k:3d} wrong={str(wrong):4s}"
                  f" parity={t: .6f} [{l: .6f},{h: .6f}]")
        print("Controls, then comparison with separate joint rows")
        for label, values in zip(("plug-in", "lower", "upper"), zip(*metrics)):
            da = (values[0] + values[1])/2
            db = (values[2] + values[3])/2
            ca, cb = values[4:]
            # Two orientations of the interval from the mixture identity.
            if label == "upper":
                fa, fb = min(1., 2*da+1), min(1., 2*db+1)
            else:
                fa, fb = max(-1., 2*da-1), max(-1., 2*db-1)
            floor = math.sqrt(2) * (fa+fb)
            score = math.sqrt(2) * (ca+cb)
            print(f"{label:7s} d=({da: .6f},{db: .6f}) bound=({fa: .6f},{fb: .6f})"
                  f" S_bound={floor: .6f} C=({ca: .6f},{cb: .6f}) S={score: .6f}")
            if label == "lower" and interaction:
                print(f"  guessing ceilings A,B from controls {guess(fa):.6f},{guess(fb):.6f}"
                      f" and joint {guess(ca):.6f},{guess(cb):.6f}")
                print(f"  per-contrast systematic allowance to S=2"
                      f" (controls only) {(floor-2)/(4*math.sqrt(2)):.6f}")
        print("N =", sum(r[0] for r in measurements))


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    options = parser.add_mutually_exclusive_group()
    options.add_argument("--verify-data", action="store_true", help="read 15 KB range from Figshare")
    options.add_argument("--results-file", help="path to original results.txt instead of network")
    args = parser.parse_args()
    if args.verify_data:
        verify(download())
    if args.results_file:
        with open(args.results_file, "rb") as f:
            verify(f.read(70000))
    review()
