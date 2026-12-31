"""Independent R533 Ion-plan replication. Python 3.10+, standard library only.
Usage: python second.py [ExpDataYuOh.csv.zip]
Reads one raw archive. No shared tables or fitted parameters.
"""
import math
import sys
from collections import Counter
from fractions import Fraction
from pathlib import Path
from zipfile import ZipFile

RAYS = {1:(0,1,-1), 2:(1,0,-1), 3:(1,-1,0), 4:(0,1,1), 5:(1,0,1),
        6:(1,1,0), 7:(-1,1,1), 8:(1,-1,1), 9:(1,1,-1), 10:(1,1,1),
        11:(1,0,0), 12:(0,1,0), 13:(0,0,1)}


def dot(x, y):
    return sum(a*b for a,b in zip(x, y))


OVERLAP = {(i, j): Fraction(dot(x, y)**2, dot(x,x)*dot(y,y))
           for i,x in RAYS.items() for j,y in RAYS.items()}
MEMBER = "ExpDataYuOh.csv"


def upper(n, k, p):
    """Direct binomial right tail in the decreasing direction, by term ratios."""
    if k <= 0:
        return 1.
    if k > n or p == 0:
        return 0.
    if p == 1:
        return 1.
    if k <= n*p:
        return 1 - upper(n, n-k+1, 1-p)
    total = term = 1.
    for i in range(k, n):
        term *= (n-i)*p / ((i+1)*(1-p))
        total += term
        if term < total*1e-18:
            break
    if p == 0.5:
        # The null mass is computed as a ratio of exact integers.
        return total * (math.comb(n, k)/(1 << n))
    log_first = (math.lgamma(n+1)-math.lgamma(k+1)-math.lgamma(n-k+1)
                 + k*math.log(p) + (n-k)*math.log1p(-p))
    return math.exp(log_first) * total


def lower_cp(k, n):
    if not k:
        return 0.
    left, right = 0., k/n
    for _ in range(49):
        mid = (left+right)/2
        if upper(n, k, mid) < 0.005:
            left = mid
        else:
            right = mid
    return (left+right)/2


def inference(name, k, n, two_sided):
    tail = min(1., 2*upper(n, max(k,n-k), 0.5)) if two_sided else upper(n,k,0.5)
    print(f"{name}: {k}/{n} = {k/n:.10f}; p={tail:.12g}; "
          f"99% CP [{lower_cp(k,n):.10f}, {1-lower_cp(n-k,n):.10f}]")


class Tally:
    def __init__(self, title):
        self.title = title
        # Joint tables indexed by (training/held-out, key, middle answer).
        self.table = [Counter(), Counter()]
        self.orientation = Counter()
        self.changes = Counter()
        self.bright = Counter()

    def take(self, half, a, b, x, r, y, z, w, threshold):
        first = r >= threshold
        middle = y >= threshold
        changed = first != (z >= threshold)
        self.changes[x, changed] += 1
        if first:
            self.bright[x, changed] += 1
        if changed and 0 < x < 1:
            self.orientation[half, first, middle] += 1
            key = (a,b,first,w[0],w[1] >= threshold)
            self.table[half][key, middle] += 1

    def report(self, primary=False):
        print(f"\n{self.title}")
        train, test = self.table
        changes = train.total() + test.total()
        bright = sum(v for (h,f,y),v in self.orientation.items() if y)
        wins = 0
        for (key, y), qty in test.items():
            vote = train[key,True] > train[key,False]
            wins += qty*(vote == y)
        if primary:
            inference("T1 middle bright, two-sided", bright, changes, True)
            inference("T2 held-out correct, upper", wins, test.total(), False)
        else:
            print(f"Descriptive only, middle bright {bright}/{changes}; "
                  f"held-out correct {wins}/{test.total()}")
        print(f"Endpoint changes training {train.total()}, held out {test.total()}")
        if not primary:
            return
        for h in [0, 1]:
            for f in [False, True]:
                a = self.orientation[h,f,True]
                b = self.orientation[h,f,False]
                print(f"Half {h+1}, first {'bright' if f else 'dark'}, "
                      f"middle bright {a}/{a+b}")
        for x in sorted(set(x for x,_ in self.changes)):
            k = self.bright[x,True]
            n = k + self.bright[x,False]
            all_k = self.changes[x,True]
            all_n = all_k + self.changes[x,False]
            expected = 2*x*(1-x)
            print(f"x={x}, expected {expected}, bright-first changes {k}/{n} "
                  f"({k/n:.9f}), either-first changes {all_k}/{all_n}")


def analyze(path):
    main = Tally("Six photons, disjoint, code 2 excluded from A and B")
    low = Tally("Five photons, disjoint, same exclusions")
    incl = Tally("Six photons, disjoint, code 2=(1,0,-1) included")
    every = Tally("Six photons, overlapping starts, code 2 excluded, descriptive")
    with ZipFile(path) as z:
        # A separate marker-only pass determines the exact split before fitting.
        with z.open(MEMBER) as lines:
            flags = [line.startswith(b'o,') for line in lines]
        usable = len(flags)-sum(flags)
        split = usable//2
        seen = raw_pairs = windows = 0
        lengths = Counter()
        with z.open(MEMBER) as lines:
            for nrow, line in enumerate(lines, 1):
                if flags[nrow-1]:
                    continue
                # Decimal integer pairs from this row only, without a header.
                raw = list(map(int, line.rstrip().split(b',')))
                if len(raw)%2 or not raw:
                    raise ValueError(f"odd or empty row {nrow}")
                labels, photons = raw[0::2], raw[1::2]
                if min(labels)<1 or max(labels)>13 or min(photons)<0:
                    raise ValueError(f"invalid pair on row {nrow}")
                lengths[len(labels)] += 1
                raw_pairs += len(labels)
                half = int(seen >= split)
                seen += 1
                stop = min(997, len(labels))
                windows += (stop-1)//4
                # Positions 1..996 inclusive in zero-based counting.
                # A qualifying triple must have room also for its fourth pair.
                for i in range(1, stop-3):
                    a = labels[i]
                    if a != labels[i+2]:
                        continue
                    b = labels[i+1]
                    x = OVERLAP[a,b]
                    nominal = a != 2 and b != 2
                    fixed = i%4 == 1
                    if not (nominal or fixed):
                        continue
                    args = (half,a,b,x,photons[i],photons[i+1],photons[i+2],
                            (labels[i+3], photons[i+3]))
                    if fixed:
                        incl.take(*args,6)
                        if nominal:
                            main.take(*args,6)
                            low.take(*args,5)
                    if nominal and 0 < x < 1 and (photons[i]>=6) != (photons[i+2]>=6):
                        every.take(*args,6)
        assert seen == usable
        print(f"Rows {len(flags)}, o-flagged {sum(flags)}, usable {usable}, "
              f"training {split}, held out {usable-split}")
        print(f"Unflagged pairs {raw_pairs}, lengths {min(lengths)}..{max(lengths)}, "
              f"disjoint windows {windows}, parse failures 0")
        main.report(True)
        # Same-setting counts under both conventions for the disputed code.
        val = incl.changes[1,True]
        print(f"All same-setting controls including 2: {val}/{val+incl.changes[1,False]}")
        incl.report()
        low.report()
        every.report()


if __name__ == "__main__":
    archive = (Path(sys.argv[1]) if len(sys.argv)>1 else
               Path(__file__).with_name("ExpDataYuOh.csv.zip"))
    analyze(archive)
