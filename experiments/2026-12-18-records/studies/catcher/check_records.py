"""Read-only consistency checks. Never import or execute the archived model code."""
from collections import Counter
from hashlib import sha256
import json
import math
from pathlib import Path

import numpy as np

ROOT = Path(__file__).resolve().parent


def require(condition, message):
    if not condition:
        raise ValueError(message)


def lock(filename, expected):
    rows = (ROOT / filename).read_text(encoding="ascii").splitlines()[1:]
    require(len(rows) == len(expected), f"{filename} entry count")
    for row, name in zip(rows, expected):
        digest, target = row.split()
        require(target == name, f"{filename} unexpected target")
        require(sha256((ROOT / name).read_bytes()).hexdigest() == digest.lower(), name)
    print(filename, len(rows), "hashes matched")


def verdicts(filename, n, seed, controls=False):
    rows = json.loads((ROOT / filename).read_text(encoding="utf-8"))
    ids = set(map(str, range(n)))
    require(set(rows) == (ids | {"empty"} if controls else ids), filename)
    # In both locked runners ORDER[j] is the anonymous ID assigned to job j.
    order = np.random.default_rng(seed).permutation(n)
    return [rows[str(i)] for i in order], rows.get("empty")


def main():
    common = ["worlds.py", "catcher.py", "run.py"]
    lock("LOCK.txt", ["RULES.md", *common])
    lock("LOCK-2.txt", ["RULES-2.md", *common, "run2.py"])

    first, _ = verdicts("verdicts.json", 18, 1218)
    labels = []
    for row in first:
        require(len(row["all"]) == 3 and all(math.isfinite(x) and x >= 0 for x in row["all"]),
                "Bad first-run residuals")
        k = min(row["all"])
        label = "round" if k < 0.15 else "not round" if k > 0.30 else "undecided"
        require(row["k"] == k and row["says"] == label, "First-run label mismatch")
        labels.append(label)
    q, c, empty = map(Counter, (labels[:7], labels[7:14], labels[14:]))
    correct = q["round"] + c["not round"] + empty["not round"]
    passed = correct >= 16 and empty["round"] == 0
    print("Run 1", correct, "/ 18 correct,", empty["round"], "/ 4 controls round, passed", passed)
    require(q == {"round": 6, "undecided": 1} and c == {"not round": 7}
            and empty == {"not round": 3, "round": 1} and not passed, "Run 1 disagrees with report")

    second, empty = verdicts("verdicts-2.json", 20, 1812, controls=True)
    labels = []
    for label, k in second:
        # Only necessary conditions are available. Cone fit and signature are missing.
        require(math.isfinite(k) and k >= 0 and
                ((label == "round" and k < 0.20) or (label == "not round" and k > 0.30)
                 or (label == "undecided" and k <= 0.30)), "Inconsistent second-run label")
        labels.append(label)
    q, c = map(Counter, (labels[:10], labels[10:]))
    correct = q["round"] + c["not round"]
    positives = empty.get("round", 0)
    passed = correct >= 18 and sum(empty.values()) == 300 and positives <= 3
    print("Run 2", correct, "/ 20 correct,", positives, "/ 300 controls round, passed", passed)
    require(q == {"round": 9, "undecided": 1} and c == {"not round": 10}
            and empty == {"not round": 244, "too little kept": 54, "undecided": 2}
            and passed, "Run 2 disagrees with report")


if __name__ == "__main__":
    main()
