"""Exact checks for the IDA asking bounds and an optional published-data replay.

Python 3.10+, standard library. No network or writes. The optional file is a
pinned public research archive. Only aggregate summaries are printed.
"""
import argparse
from fractions import Fraction as F
from gzip import GzipFile
from hashlib import sha256
from itertools import product
from math import isfinite, log
from statistics import fmean, variance
from struct import unpack_from
import sys


def bounds(y, a, r1, r0, k):
    """Probabilities. Return None when the flip limit contradicts the marginals."""
    if not (0 <= y <= 1 and 0 <= r1 <= 1 and 0 <= r0 <= 1 and 0 <= k <= 1
            and max(0, y+r1-1) <= a <= min(y, r1)):
        raise ValueError("Invalid probabilities")
    h = r0-r1
    if abs(h) > k:
        return None
    return max(0, y+r0-1, a+(h-k)/2), min(y, r0, a+(h+k)/2)


def difference(early, late):
    if early is None or late is None:
        return None
    return early[0]-late[1], early[1]-late[0]


def compositions(n, length):
    if length == 1:
        yield (n,)
    else:
        for first in range(n+1):
            for tail in compositions(n-first, length-1):
                yield (first,)+tail


def enumerate_tables(limit):
    # Input order is Y,R1 = 11,10,01,00. Within each cell choose how many
    # would have R0=1. This exhausts integer 2x2x2 tables without using the bound.
    tables = marginals = cases = 0
    for n in range(1, limit+1):
        for cell in compositions(n, 4):
            a, b, c, d = cell
            possible = [dict() for _ in range(n+1)]
            for z in product(*(range(v+1) for v in cell)):
                tables += 1
                flips = a-z[0]+z[1]+c-z[2]+z[3]
                r, theta = sum(z), z[0]+z[1]
                possible[r][theta] = min(flips, possible[r].get(theta, n+1))
            y, r1 = a+b, a+c
            for r, costs in enumerate(possible):
                marginals += 1
                for s in range(n+1):
                    cases += 1
                    actual = {t for t, cost in costs.items() if cost <= s}
                    # Twice the number of people, retaining half-integer endpoints.
                    h = r-r1
                    lo = max(0, 2*(y+r-n), 2*a+h-s)
                    hi = min(2*y, 2*r, 2*a+h+s)
                    if abs(h) > s:
                        assert not actual
                        continue
                    assert actual == set(range((lo+1)//2, hi//2+1))
                    for t in (lo, hi):
                        # Both probability endpoints have integer witnesses on
                        # the doubled table. Compute the two strata separately.
                        other = 2*r-t
                        witness = (min(2*a, t), max(0, t-2*a),
                                   min(2*c, other), max(0, other-2*c))
                        assert all(0 <= v <= 2*m for v, m in zip(witness, cell))
                        assert sum(witness) == 2*r and sum(witness[:2]) == t
                        assert 2*a-witness[0]+witness[1]+2*c-witness[2]+witness[3] <= 2*s
                    if n <= 5:
                        model = bounds(F(y,n), F(a,n), F(r1,n), F(r,n), F(s,n))
                        assert model == (F(lo, 2*n), F(hi, 2*n))
    print(f"All integer tables of size 1 through {limit}: {tables}")
    print(f"Observed marginal configurations: {marginals}")
    print(f"Configurations with a flip limit: {cases}")
    print("Integer feasibility and doubled-table endpoint witnesses passed.")


def examples():
    y, r = F(3,5), F(3,5)
    ea, la = F(1,2), F(2,5)
    print("Invented probabilities. Asked joint difference:", ea-la)
    for k in (F(0), F(1,10), F(1,5), F(1)):
        e, l = (bounds(y, a, r, r, k) for a in (ea, la))
        gap = difference(e, l)
        print(f"k={k}: early [{e[0]}, {e[1]}], late [{l[0]}, {l[1]}],"
              f" early-late [{gap[0]}, {gap[1]}]")
        if k == F(1,5):
            assert gap == (-F(1,10), F(3,10))
    assert bounds(y, ea, r, r+F(1,10), F(1,20)) is None
    # Each pair gives counts with R0=1, in observed cell order 11,10,01,00.
    for e, l, diff in (((4,0,1,1), (4,1,1,0), -1),
                       ((5,1,0,0), (3,0,2,1), 3)):
        for z, counts in ((e, (5,1,1,3)), (l, (4,2,2,2))):
            assert all(0 <= v <= m for v, m in zip(z, counts))
            assert sum(z) == 6
            assert counts[0]-z[0]+z[1]+counts[2]-z[2]+z[3] == 2
        assert sum(e[:2])-sum(l[:2]) == diff
    print("Both opposite-sign allocations and the incompatible limit passed.")


# Safati and Smilek, Experiment 2. See README for source, methods and caveats.
# Read fixed XDR vectors directly from this one exact file. No R code is run.
STUDY_SHA = "5b995ae0a7797cdde057f5d755b116efc4485dbc6d6e5db7f38914e963894dd3"


def study(stream):
    with GzipFile(fileobj=stream) as f:
        raw = f.read(17881309)
    if sha256(raw).hexdigest() != STUDY_SHA:
        raise ValueError("Expected the published osf_data.RData version in README")

    def vec(offset):
        kind, count = unpack_from(">ii", raw, offset)
        assert count == 108900 and kind & 255 in (13, 14)
        return unpack_from(">108900"+("i" if kind & 255 == 13 else "d"), raw, offset+8)

    subject = vec(7847030)
    condition = vec(8718238)  # R factor order: Not Visible, Visible
    block = vec(9153930)
    trial = vec(9589538)
    clock = vec(10025146)
    deliberate, spontaneous = vec(10896354), vec(11767562)
    rt, probe = vec(12638770), vec(13509978)
    order = vec(17438709)  # R factor order: Visible First, Visible Second
    rows = []
    for start in range(0, len(subject), 900):
        assert clock[start+449] < clock[start+450]
        records = {}
        first = condition[start]
        for j in range(2):
            mark = start+450*j
            cond = condition[mark]
            assert cond in (1, 2) and cond not in records
            reports, logvars, complete, valid = [], [], [], []
            for i in range(mark, mark+450):
                assert subject[i] == 1+start//900 and trial[i] == i-mark
                assert order[i] == 3-first and block[i] == j and condition[i] == cond
                assert probe[i] in (0, 1)
                if rt[i] > 0:
                    valid.append(1000*(rt[i]-0.65))
                if probe[i]:
                    assert 0 <= deliberate[i] <= 100 and 0 <= spontaneous[i] <= 100
                    reports.append((deliberate[i]+spontaneous[i])/2)
                    assert len(valid) >= 5
                    lv = log(variance(valid[-5:]))
                    logvars.append(lv)
                    if all(t > 0 for t in rt[i-4:i+1]):
                        complete.append(lv)
                    valid = []
            assert len(reports) == len(logvars) == 9 and len(complete) >= 4
            records[cond] = (fmean(reports), fmean(logvars), fmean(complete))
        change = tuple(v-n for v, n in zip(records[2], records[1]))
        assert all(isfinite(v) and abs(v) > 1e-10 for v in change)
        rows.append((first, *change))

    print("Published-data replay, descriptive within-person comparisons")
    print("Group: n, report lower, timing more variable, both, lower and less variable")
    for group, code, expected in (("All", 0, (121,74,70,40,34)),
                                  ("Visible first", 2, (62,43,26,17,26)),
                                  ("Visible second", 1, (59,31,44,23,8))):
        sub = [(x,y) for first,x,y,_ in rows if not code or first == code]
        tally = (len(sub), sum(x < 0 for x,y in sub), sum(y > 0 for x,y in sub),
                 sum(x < 0 < y for x,y in sub), sum(x < 0 and y < 0 for x,y in sub))
        print(group, *tally)
        assert tally == expected
    counted = sum(x < 0 < y for _,x,_,y in rows)
    assert counted == 39
    print("Both with complete last-five windows only:", counted)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Run without -O so the checks execute")
    parser = argparse.ArgumentParser()
    parser.add_argument("--study", help="Optional local osf_data.RData, or - for standard input")
    args = parser.parse_args()
    enumerate_tables(12)
    examples()
    if args.study == "-":
        study(sys.stdin.buffer)
    elif args.study:
        with open(args.study, "rb") as file:
            study(file)
