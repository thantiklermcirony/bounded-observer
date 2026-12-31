"""Run the three archival analyses and their checks. No network or unpacking."""
from hashlib import sha256
from pathlib import Path
import sys
from verify import run

root = Path(__file__).resolve().parent
if __name__ == "__main__":
    if len(sys.argv) != 2 or not __debug__:
        raise SystemExit("python -B observations.py PATH_TO_ExpDataYuOh.csv.zip")
    raw = Path(sys.argv[1]).resolve()
    assert sha256(raw.read_bytes()).hexdigest() == "5e10a3e6085cce998a2659e001597db46667afc0c2b0b947e7b310f1a23fc8b3"
    print("ETH ExpDataYuOh.csv.zip SHA-256 matched.")
    for name, receipt in [("Ion", "pre-data"), ("Memory", "pre-memory"), ("Seed", "pre-seed")]:
        stamp = (root / (receipt + ".txt")).read_text("utf8").split()[-1]
        assert sha256((root / (name + "-plan.md")).read_bytes()).hexdigest() == stamp
        print(name, "plan digest matched.")
    for stem in ["ion", "second", "memory", "exact", "seed", "seed_verify"]:
        run([sys.executable, "-B", stem + ".py", str(raw)], stem + ".txt")
    print("Archive checks complete. This is a replay of one dataset.")
