"""Integer verification of exact stability constants for two 12-state designs.

Run python stability.py with stability.json in the same directory.
No numerical solver, third-party dependencies or network access required.
"""
from collections import defaultdict
from itertools import combinations, combinations_with_replacement
from pathlib import Path
import json

I = range(4)
N = ((-1, 1, 0, 0), (0, 0, 1, 0), (0, 1, 0, 0), (0, 0, 0, 1))
ORIENT = tuple((i,) for i in I) + ((0, 1), (1, 2), (2, 3), (0, 3))
CELLS = tuple(combinations_with_replacement(I, 2))
STATES = ("0",) + CELLS + ("I",)
VARS = [(s, i, j) for s in STATES[1:] for i, j in CELLS]
INDEX = {v: k for k, v in enumerate(VARS)}
REF = INDEX[(0, 2), 0, 2]


def entry(s, i, j):
    if s == "I":
        return int(i == j)
    return int(s == (min(i, j), max(i, j)))


def tests():
    """Each row is a scalar functional of the 110 independent output entries."""
    rows, keys = [], []
    speeds = defaultdict(set)
    for J in ORIENT:
        n = tuple(sum(N[i][k] for i in J) for k in I)
        for a, b in combinations(STATES, 2):
            if any(sum(entry(a, i, j) - entry(b, i, j) for i in J) for j in I):
                continue
            key = (n[1:], a, b)
            speeds[key].add(-n[0])
            for j in I:
                rows.append({INDEX[s, min(i, j), max(i, j)]: sign
                             for s, sign in ((a, 1), (b, -1)) if s != "0" for i in J})
                keys.append(key)
    return rows, {k for k, key in enumerate(keys) if len(speeds[key]) == 1}


def verify(data, count, sharp):
    rows, allowed = tests()
    assert len(rows) == 4 * 124 and len(allowed) == 4 * 108
    if count == 124:
        allowed = set(range(len(rows)))
    zero = [k for k, v in enumerate(VARS) if not entry(*v)]
    unit = [k for k, v in enumerate(VARS) if entry(*v)]
    forms = [(a, None) for a in zero] + list(combinations(unit, 2))
    assert len(zero) == 96 and len(unit) == 14
    assert len(forms) == len(data["common"]) == 187
    leak, pinned, diameter = sharp
    for z, (a, b) in enumerate(forms):
        # A signed integer combination represents twice the target functional.
        coeff = data["common"][z]
        if count == 124:
            coeff = data["all_only"].get(str(z), coeff)
        assert len(coeff) % 2 == 0 and all(type(x) is int for x in coeff)
        got, want = [0] * len(VARS), [0] * len(VARS)
        want[a] = 2
        if b is not None:
            want[b] = -2
        for k, c in zip(coeff[::2], coeff[1::2]):
            assert k in allowed
            for j, v in rows[k].items():
                got[j] += c * v
        assert got == want
        cap = leak if b is None else pinned if REF in (a, b) else diameter
        assert sum(map(abs, coeff[1::2])) <= 2 * cap

    # A separate feasible table may witness each sharp lower bound at epsilon=1.
    witnesses = data["witness_" + str(count)]
    assert len(witnesses) == 3
    for i, y in enumerate(witnesses):
        assert len(y) == len(VARS) and all(type(x) is int for x in y)
        assert all(abs(sum(y[j] * v for j, v in rows[k].items())) <= 1 for k in allowed)
        values = [y[j] for j in unit]
        attained = (max(abs(y[j]) for j in zero),
                    max(abs(v - y[REF]) for v in values),
                    max(values) - min(values))
        assert attained[i] == sharp[i]
    assert diameter % 2 == 0
    print(count, "interfaces,", len(allowed), "scalar tests.",
          "Sharp leakage", leak, "pinned", max(leak, pinned),
          "diameter", diameter, "best scalar", max(leak, diameter // 2))


if __name__ == "__main__":
    if not __debug__:
        raise SystemExit("Enable assertions by running Python without -O.")
    payload = json.loads(Path(__file__).with_suffix(".json").read_text(encoding="utf-8"))
    verify(payload, 124, (4, 10, 16))
    verify(payload, 108, (5, 10, 18))
