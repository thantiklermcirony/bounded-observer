"""Independent replay of R533 Seed-plan.md using Python 3.11+ stdlib only.

Read-only input archive. No previously parsed data or other scripts are used.
Usage: python -B seed_verify.py [ExpDataYuOh.csv.zip]
"""
from collections import Counter
from fractions import Fraction as F
from math import log, log1p, exp
from pathlib import Path
from sys import argv
from zipfile import ZipFile

TARGET = {3: (True, True), 7: (True, False),
          8: (False, True), 13: (False, False)}
PROBES = (7, 8)


def ratio(x):
    return f"{x.numerator}/{x.denominator} ({float(x):.10f})"


def collect(path):
    eligible, bright, kept, totals, correct = (Counter() for _ in range(5))
    raw = omitted = windows = 0
    with ZipFile(path) as z, z.open("ExpDataYuOh.csv") as rows:
        for num, line in enumerate(rows, 1):
            raw += 1
            if line.startswith(b"o,"):
                omitted += 1
                continue
            fields = line.rstrip().split(b",")
            if len(fields) % 2:
                raise ValueError(f"odd length at row {num}")
            # The first two fields are the skipped pair. Quartet has 8 fields.
            m = min(249, (len(fields)-2)//8)
            if m < 0:
                raise ValueError(f"missing start pair at row {num}")
            windows += m
            for i in range(2, 2 + 8*m, 8):
                if fields[i+2] != b"6":
                    continue
                a = int(fields[i])
                if a not in TARGET:
                    continue
                # Acceptance is tabulated before consulting the final probe.
                eligible[a] += 1
                if int(fields[i+1]) < 6:
                    continue
                bright[a] += 1
                if int(fields[i+3]) >= 6:
                    continue
                kept[a] += 1
                j = int(fields[i+4])
                if j not in PROBES:
                    continue
                observed = int(fields[i+5]) >= 6
                totals[a, j] += 1
                correct[a, j] += observed == TARGET[a][j-7]
    print(f"Rows {raw}, omitted {omitted}, used {raw-omitted}, quartets {windows}")
    return eligible, bright, kept, totals, correct


def analyze(path):
    eligible, bright, kept, totals, correct = collect(path)
    rates, acceptance = {}, {}
    print("Preparation, successes/total for probes 7 and 8, equal-probe rate")
    for a in TARGET:
        rates[a] = sum(F(correct[a, j], totals[a, j]) for j in PROBES)/2
        print(a, *(f"{correct[a,j]}/{totals[a,j]}" for j in PROBES), ratio(rates[a]))
    hit = correct.total()
    n = totals.total()
    unweighted = sum(rates.values())/4
    print(f"Equal eight-cell accuracy {ratio(unweighted)}")
    print(f"Pooled accuracy {hit}/{n} ({hit/n:.10f})")
    print(f"Ideal 29/36 ({29/36:.10f}), departures equal and pooled "
          f"{float(unweighted-F(29,36)):+.10f}, {float(F(hit,n)-F(29,36)):+.10f}")

    def llr(null):
        return (hit*(log(.8)-log(null)) + (n-hit)*(log(.2)-log1p(-null)))

    # LR at 3/4 is (16/15)^hit (4/5)^(n-hit); check threshold exactly.
    passes = 16**hit * 4**(n-hit) >= 100 * 15**hit * 5**(n-hit)
    print(f"Fixed alternative 4/5 vs 3/4: log LR {llr(.75):.10f}, "
          f"LR {exp(llr(.75)):.10g}, LR >= 100: {passes}")
    if passes:
        lo, hi = .75, .8
        for _ in range(63):
            mid = (lo+hi)/2
            if llr(mid) >= log(100):
                lo = mid
            else:
                hi = mid
        print(f"Supremum null reaching LR 100 on [.75,.80]: {lo:.12f}")
    print("Before probe restriction: preparation, (i,6), first bright, "
          "first bright and second dark, r_i, r_i*(s_i-1/2)")
    for a in TARGET:
        acceptance[a] = F(kept[a], eligible[a])
        print(a, eligible[a], bright[a], kept[a],
              f"{float(acceptance[a]):.10f}",
              f"{float(acceptance[a]*(rates[a]-F(1,2))):.10f}")
    weighted = sum(acceptance[a]*(rates[a]-F(1,2)) for a in TARGET)
    print("Sum r_i*(s_i-1/2)", ratio(weighted))
    print("Exceeds selection bound 1:", weighted > 1)


if __name__ == "__main__":
    analyze(Path(argv[1]) if len(argv)>1 else Path(__file__).with_name("ExpDataYuOh.csv.zip"))
