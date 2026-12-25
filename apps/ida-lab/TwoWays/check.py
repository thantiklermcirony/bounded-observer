"""IDA two-way check. Synthetic examples or local aggregate counts. Python 3.10+."""
import argparse
import csv
from dataclasses import dataclass
from fractions import Fraction as F
from itertools import product
from math import comb

if not __debug__:
    raise RuntimeError("Use Python without -O so the checks run.")

GOALS = ("stay", "switch")
ARMS = ("quiet", "offer")


@dataclass(frozen=True)
class Counts:
    n: int
    switched: int
    action_unknown: int
    changed: int
    goal_unknown: int
    ease_yes: int
    ease_unknown: int
    harm_yes: int
    harm_unknown: int

    def __post_init__(self):
        if any(type(x) is not int or x < 0 for x in vars(self).values()) or not self.n:
            raise ValueError("Each row needs a positive total and nonnegative integers.")
        for yes, unknown in ((self.switched, self.action_unknown),
                             (self.changed, self.goal_unknown),
                             (self.ease_yes, self.ease_unknown),
                             (self.harm_yes, self.harm_unknown)):
            if yes + unknown > self.n:
                raise ValueError("A yes count and its unresolved count exceed the total.")

    def aligned(self, goal):
        return self.switched if goal == "switch" else self.n-self.action_unknown-self.switched

    def rates(self, goal, kind):
        if kind in ("match", "sensitivity"):
            known = self.aligned(goal)
            extra = self.changed+self.goal_unknown if kind == "sensitivity" else 0
            lo = max(0, known-extra)
            hi = min(self.n, known+self.action_unknown+extra)
        else:
            yes, missing = {"change": (self.changed, self.goal_unknown),
                            "ease": (self.ease_yes, self.ease_unknown),
                            "harm": (self.harm_yes, self.harm_unknown)}[kind]
            lo, hi = yes, yes+missing
        return F(lo, self.n), F(hi, self.n)


def contrast(table, goal, kind):
    a, b = table[goal, "offer"].rates(goal, kind)
    c, d = table[goal, "quiet"].rates(goal, kind)
    return a-d, b-c


def joint(table, kind="match"):
    left, right = [contrast(table, g, kind) for g in GOALS]
    return min(left[0], right[0]), min(left[1], right[1])


def upper_tail(n, k, p):
    """Exact binomial upper tail for a rational probability."""
    if not 0 <= k <= n or not 0 < p < 1:
        raise ValueError("Invalid tail arguments.")
    num, den = p.numerator, p.denominator
    return F(sum(comb(n, i)*num**i*(den-num)**(n-i) for i in range(k, n+1)), den**n)


def coin_test(table, margin):
    """Requires independent fair assignment and independent iid visits per goal."""
    if not 0 <= margin < 1:
        raise ValueError("The proposed gain must be in [0,1).")
    tails = []
    for g in GOALS:
        a, q = table[g, "offer"], table[g, "quiet"]
        # For the worst case, unresolved scores contribute zero in either arm.
        k = a.aligned(g) + q.n-q.aligned(g)-q.action_unknown
        tails.append(upper_tail(a.n+q.n, k, (1+margin)/2))
    return max(tails)


HEADER = ["goal", "arm", *Counts.__annotations__]


def load_csv(path):
    data = {}
    with open(path, encoding="utf-8-sig", newline="") as stream:
        rows = csv.reader(stream, strict=True)
        if next(rows, []) != HEADER:
            raise ValueError("Expected header " + ",".join(HEADER))
        for row in rows:
            if len(row) != len(HEADER) or row[0] not in GOALS or row[1] not in ARMS:
                raise ValueError("Expected stay/switch and quiet/offer with all counts.")
            key = tuple(row[:2])
            if key in data or not all(x.isascii() and x.isdigit() for x in row[2:]):
                raise ValueError("Duplicate group or invalid integer.")
            data[key] = Counts(*map(int, row[2:]))
    if len(data) != 4:
        raise ValueError("Supply all four nonempty groups exactly once.")
    return data


def example(tag):
    rows = {}
    for goal, arm in product(GOALS, ARMS):
        if arm == "quiet":
            row = Counts(100, 40 if goal == "stay" else 60, 0, 0, 0, 70, 0, 0, 0)
        elif tag == "C":
            row = Counts(100, 18 if goal == "stay" else 78, 4, 18, 4, 60, 15, 2, 3)
        else:
            switches = 80 if goal == "switch" else (20 if tag == "A" else 60)
            row = Counts(100, switches, 0, 0, 0, 75, 0, 0, 0)
        rows[goal, arm] = row
    return rows


def points(interval):
    return "[" + ", ".join(f"{float(100*x):+.2f}" for x in interval) + "]"


def report(table, margin):
    print(",".join(HEADER))
    for key, row in sorted(table.items()):
        print(",".join(map(str, (*key, *vars(row).values()))))
    print("Offer minus quiet in percentage points. Completion bounds only.")
    for goal in GOALS:
        print(goal, " ".join(k+" "+points(contrast(table, goal, k))
                             for k in ("match", "change", "ease", "harm")))
    print("Smaller match gain:", points(joint(table)))
    print("Allow either score after changed or unresolved goals:", points(joint(table, "sensitivity")))
    stay, switch = [contrast(table, g, "match") for g in GOALS]
    if stay[0] == stay[1] and switch[0] == switch[1]:
        d, b = (switch[0]+stay[0])/2, (switch[0]-stay[0])/2
        assert d-abs(b) == joint(table)[0]
        print(f"Goal tracking D = {float(100*d):+.2f}, switching pressure B = {float(100*b):+.2f}")
    if margin is not None:
        p = coin_test(table, margin)
        print(f"Joint one-sided p at margin {margin} under iid fair coins only: {float(p):.8g}")
    if any(c.harm_yes for c in table.values()):
        print("Harm reported. Keep separate and review. No benefit overrides this flag.")
    if any(c.harm_unknown for c in table.values()):
        print("Harm follow-up incomplete. Unknown is not a negative response.")
    print("No safety, treatment or individual flexibility conclusion.")


def verify():
    # Exhaust every possible overlap and rescoring range for small marginals.
    checked = 0
    for n in range(1, 7):
        for k in range(n+1):
            for u in range(n-k+1):
                known = (1,)*k+(0,)*(n-k-u)+(None,)*u
                for c in range(n+1):
                    row = Counts(n, k, u, c, 0, 0, 0, 0, 0)
                    ranges = []
                    for changed in product((False, True), repeat=n):
                        if sum(changed) != c:
                            continue
                        vals = [None if flag else x for flag, x in zip(changed, known)]
                        ranges.append((F(vals.count(1), n), F(n-vals.count(0), n)))
                    assert row.rates("switch", "sensitivity") == (
                        min(x for x, _ in ranges), max(y for _, y in ranges))
                    checked += 1
    assert joint(example("A")) == (F(1, 5),)*2
    assert joint(example("B")) == (F(-1, 5),)*2
    assert joint(example("C")) == (F(9, 50), F(11, 50))
    assert joint(example("C"), "sensitivity") == (F(-1, 25), F(2, 5))
    assert upper_tail(3, 2, F(1, 2)) == F(1, 2)
    assert coin_test(example("A"), F(1, 20)) < F(1, 20) < coin_test(example("B"), F(1, 20))
    print("Small-table overlap checks:", checked)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("csv", nargs="?", help="One local aggregate CSV with four rows.")
    parser.add_argument("--coin-margin", type=F, help="Only for the independent fair-coin design.")
    args = parser.parse_args()
    try:
        verify()
        if args.csv:
            report(load_csv(args.csv), args.coin_margin)
        else:
            print("Synthetic examples only. The displayed coin test assumes its stated sampling model.")
            for label in ("A", "B", "C"):
                print("\nExample", label)
                report(example(label), F(1, 20) if args.coin_margin is None else args.coin_margin)
    except (ValueError, csv.Error, OSError) as exc:
        parser.error(str(exc))
