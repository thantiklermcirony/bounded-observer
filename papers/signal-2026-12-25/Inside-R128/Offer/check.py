"""Offline audit of a locked cue/quiet rule. No file means synthetic checks only."""
import argparse
import csv
from math import log, sqrt
from random import Random

FIELDS = "slot simple test arm before declined activity after intrusive worse status".split()
# key, span, minimum gain. All contrasts oriented so higher is better.
END = (("activity", 1, .10), ("difficulty", 10, 1), ("intrusion", 1, 0), ("worsening", 1, 0))


def validate(rows, n):
    if n < 1 or len(rows) != n:
        raise ValueError("Expected one row for every prespecified slot")
    seen = set()
    for i, r in enumerate(rows, 1):
        def require(ok):
            if not ok:
                raise ValueError(f"Invalid fields or duplicate slot at data row {i}")
        require(set(r) == set(FIELDS))
        require(r["slot"] not in seen and (r["slot"] or "").isascii()
                and r["slot"].isdigit() and 1 <= int(r["slot"]) <= n
                and str(int(r["slot"])) == r["slot"])
        seen.add(r["slot"])
        require(all(r[k] in ("0", "1") for k in ("test", "simple", "declined")))
        require(r["arm"] in ("simple", "test"))
        require(r["declined"] <= r[r["arm"]])
        require(r["status"] in ("clear", "stop", "concern", "unknown"))
        require(all(r[k] in ("0", "1", "") for k in ("activity", "intrusive", "worse")))
        ratings = tuple(map(str, range(11)))
        require(r["before"] in ratings and r["after"] in ratings + ("",))
    if sum(int(r["test"])-int(r["simple"]) for r in rows) != 0:
        raise ValueError("The rules have different offer totals")


def audit(rows, n, title="", show=True):
    validate(rows, n)
    m = sum(r["simple"] != r["test"] for r in rows)
    counts = {s: sum(r["status"] == s for r in rows) for s in ("stop", "concern", "unknown")}
    actual = sum(int(r[r["arm"]]) for r in rows)
    declines = sum(int(r["declined"]) for r in rows)
    offered = sum(int(r["test"]) for r in rows)
    if show:
        print(f"\n{title} | n={n}, different={m}, offers per rule={offered}, "
              f"assigned offers={actual}, declined={declines}")
        print("Safety flags", counts)
        print("Gain          missing(all/different)   completion range      joint 95%       minimum")
    result = {}
    for j, (key, span, goal) in enumerate(END):
        total = missed = missing = 0
        for r in rows:
            field = ("activity", "after", "intrusive", "worse")[j]
            missing += r[field] == ""
            if r["simple"] == r["test"]:
                continue
            if r[field] == "":
                missed += 1
                continue
            raw = 2*int(r[field]) - span
            total += raw * (1 if j == 0 else -1) * (1 if r["arm"] == "test" else -1)
        lo, hi = (total-span*missed)/n, (total+span*missed)/n
        margin = span * sqrt(2*m*log(2*len(END)/.05))/n
        lower, upper = max(-span*m/n, lo-margin), min(span*m/n, hi+margin)
        result[key] = lower, upper, goal
        if show:
            print(f"{key:12} {missing:7}/{missed:<9}     [{lo:7.4f},{hi:7.4f}] "
                  f"[{lower:7.4f},{upper:7.4f}]  {goal:g}")
    if any(counts.values()):
        decision = "HOLD FOR REVIEW"
    elif any(u < g for _, u, g in result.values()):
        decision = "TARGET RULED OUT"
    elif all(l >= g for l, _, g in result.values()):
        decision = "MEETS ALL FOUR MARGINS"
    else:
        decision = "INCONCLUSIVE"
    if show:
        print(decision)
    return decision, result


def synthetic(mode, n=4096):
    # One fixed toy cohort. Only the assignment coin varies by slot.
    coin = Random(20261225)
    rows = []
    for i in range(n):
        base, test = i % 2, (i//2) % 2
        arm = "test" if coin.random() < .5 else "simple"
        offer = test if arm == "test" else base
        fit = offer == test
        z = (i//4) % 100
        act = int(z < (90 if fit else 40))
        if mode == "tradeoff":
            fit = not fit
        after = 2 if fit else 7
        intrusion = int(z < (2 if fit else 26))
        worse = int(z < (1 if fit else 22))
        if mode == "missing" and z % 3 == 0:
            act = after = intrusion = worse = ""
        status = "clear"
        if mode == "stop" and i < 2:
            status = ("stop", "concern")[i]
        values = (i+1, base, test, arm, 5, int(offer and z == 99),
                  act, after, intrusion, worse, status)
        rows.append(dict(zip(FIELDS, map(str, values))))
    return rows


def tests():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    for case, want in (("strong", "MEETS ALL FOUR MARGINS"),
                       ("missing", "INCONCLUSIVE"),
                       ("tradeoff", "TARGET RULED OUT"),
                       ("stop", "HOLD FOR REVIEW")):
        rows = synthetic(case)
        status, bounds = audit(rows, len(rows), "SYNTHETIC "+case)
        assert status == want
        if case == "tradeoff":
            assert bounds["activity"][0] >= .10 and bounds["difficulty"][1] < 0
    rows = synthetic("strong", 16)
    assert audit(rows, 16, show=False)[0] == "INCONCLUSIVE"
    same = [dict(r, simple=r["test"]) for r in rows]
    assert all(l == u == 0 for l, u, _ in audit(same, 16, show=False)[1].values())
    for invalid in (rows[:-1], [rows[0]]+rows[:-1], [dict(rows[0], test="1")]+rows[1:],
                    [dict(rows[0], activity="9")]+rows[1:]):
        try:
            audit(invalid, 16, show=False)
        except ValueError:
            continue
        raise AssertionError("Invalid input accepted")
    print("Small sample, identical rules, incomplete roster, duplicates, burden and range checks passed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("file", nargs="?")
    parser.add_argument("--n", type=int, help="locked, fixed number of eligible assignments")
    opt = parser.parse_args()
    if opt.file is None and opt.n is None:
        tests()
    elif opt.file is None or opt.n is None:
        parser.error("Supply both the CSV path and --n, or neither")
    else:
        with open(opt.file, newline="", encoding="utf-8-sig") as f:
            reader = csv.DictReader(f)
            if reader.fieldnames != FIELDS:
                raise ValueError("Wrong header")
            audit(list(reader), opt.n, "Offline comparison")
