"""Sensitivity of public StateAtlas task-prediction summaries. Python 3.11+.

Run with --public to read two pinned JSON files into memory. Alternatively
download the two URLs listed with --help to one folder, keeping the names
results.json and antidote.json, then supply --directory followed by that folder.
Inputs are verified byte for byte. Only metadata and aggregates are printed.

The first summary includes saved out-of-fold predictions of task performance.
Drop two scored errors at a time, holding all fitted models fixed. The second
summary contains only aggregate errors, so only point contrasts are computed.
No recordings, individual reports, refits or causal inference are involved.
"""
import argparse
from hashlib import sha256
from itertools import combinations
import json
from math import fsum, isclose
from pathlib import Path
from statistics import median
from urllib.request import urlopen


REVISION = "841a7ad7b87f6f03c1306c2707c9d44ba2d7a39e"
BASE = f"https://raw.githubusercontent.com/thantiklermcirony/ida-stateatlas/{REVISION}/data/"
DIGESTS = {
    "results.json": "a7690b4312b3076dc934e2894f3092afa53b330015eefd7e78b16622cdef675c",
    "antidote.json": "512499ef4b7e3f97bc6f5cfdce02320493feef6e4d6117f84e1ce94cabef7ac5",
}


def read_summary(name, directory):
    if directory is None:
        with urlopen(BASE + name, timeout=30) as response:
            data = response.read()
    else:
        data = (directory / name).read_bytes()
    if sha256(data).hexdigest() != DIGESTS[name]:
        raise ValueError(f"{name} differs from the pinned public summary")
    return json.loads(data)


def contrast(metrics, reference, candidate):
    return {
        "reference": reference, "candidate": candidate,
        "mae_reference": metrics[reference]["mae"],
        "mae_candidate": metrics[candidate]["mae"],
        "mae_gain": metrics[reference]["mae"] - metrics[candidate]["mae"],
        "rmse_gain": metrics[reference]["rmse"] - metrics[candidate]["rmse"],
    }


def sensitivity(nominal, reference, candidate):
    summary = contrast(nominal["metrics"], reference, candidate)
    gains = [
        abs(r[reference] - r["actual_s2_od"]) - abs(r[candidate] - r["actual_s2_od"])
        for r in nominal["predictions"]
    ]
    n = len(gains)
    total = fsum(gains)
    if n != nominal["n"] or not isclose(total/n, summary["mae_gain"], abs_tol=1e-10):
        raise ValueError("Published errors and the mean paired gain disagree")
    drops = [(total-a-b)/(n-2) for a, b in combinations(gains, 2)]
    summary.update(
        individual_gains_positive=sum(g > 0 for g in gains),
        median_gain=median(gains),
        drop_two_cases=len(drops),
        drop_two_positive=sum(g > 0 for g in drops),
        drop_two_ties=sum(g == 0 for g in drops),
        drop_two_range=[min(drops), max(drops)],
    )
    return summary


def main():
    urls = "\n".join(BASE + name + "\nSHA-256 " + digest for name, digest in DIGESTS.items())
    p = argparse.ArgumentParser(description=__doc__, epilog=urls,
                                formatter_class=argparse.RawDescriptionHelpFormatter)
    source = p.add_mutually_exclusive_group(required=True)
    source.add_argument("--public", action="store_true", help="read both pinned public summaries over HTTPS")
    source.add_argument("--directory", type=Path, help="read local copies of both public summaries")
    args = p.parse_args()
    task = read_summary("results.json", args.directory)["nominal"]
    pupil = read_summary("antidote.json", args.directory)
    task_pairs = [
        ("combined_baseline", "combined_residue"),
        ("performance", "behavioral_history"),
        ("behavioral_history", "combined_residue"),
        ("generic_history", "residue"),
        ("behavioral_history", "combined_baseline"),
    ]
    pupil_pairs = [
        ("treatment_mood", "pre_task_pupils"),
        ("treatment", "pre_task_pupils"),
        ("pre_task_pupils", "during_task_pupil"),
        ("treatment", "during_task_pupil"),
    ]
    result = {
        "commit": REVISION,
        "inputs": [{"url": BASE + k, "sha256": v} for k, v in DIGESTS.items()],
        "sign": "Reference error minus candidate error. Positive means lower candidate error.",
        "task": {
            "n": task["n"], "units": "tank deviation",
            "method": "Delete each pair of saved out-of-fold errors without refitting. Ranges describe sensitivity only.",
            "comparisons": [sensitivity(task, a, b) for a, b in task_pairs],
        },
        "antidote": {
            "n": pupil["n"], "units": "intrusion count",
            "method": "Aggregate contrasts only. The summary supplies no paired error differences.",
            "comparisons": [contrast(pupil["metrics"], a, b) for a, b in pupil_pairs],
        },
    }
    print(json.dumps(result, indent=2, allow_nan=False))


if __name__ == "__main__":
    main()
