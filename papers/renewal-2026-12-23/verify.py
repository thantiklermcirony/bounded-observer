"""Replay the 23 December supplement from a checkout. See README for dependencies."""
import argparse
import hashlib
import json
from pathlib import Path
import subprocess
import sys

ROOT = Path(__file__).resolve().parent
parser = argparse.ArgumentParser(description=__doc__)
group = parser.add_mutually_exclusive_group()
group.add_argument("--portable", action="store_true", help="check inventory, sources and saved reports")
group.add_argument("--lean", action="store_true", help="also compile with the documented Lean environment")
args = parser.parse_args()
if not __debug__:
    raise RuntimeError("Enable assertions")

def check_files(folder):
    manifest = folder / "SHA256SUMS.txt"
    rows = manifest.read_text(encoding="utf8").splitlines()
    actual = {hashlib.sha256(p.read_bytes()).hexdigest() + "  " + p.relative_to(folder).as_posix()
              for p in folder.rglob("*") if p.is_file() and p != manifest and p.name != ".gitattributes"}
    if len(rows) != len(actual) or set(rows) != actual:
        raise ValueError(f"Inventory changed in {folder}: {set(rows) ^ actual}")

check_files(ROOT)
studies = json.loads((ROOT/"order.json").read_text(encoding="utf8"))
assert [s["code"] for s in studies] == [f"R{i}" for i in range(23,37)]
for study in studies:
    path = ROOT / study["folder"]
    print(study["code"], study["title"], flush=True)
    check_files(path)
    if study["code"] == "R23":
        if not args.portable:
            base = ROOT.parent / "memory-2026-12-23" / "Inside-Absorption"
            subprocess.run([sys.executable, "-B", "test.py", str(base)], cwd=path, check=True)
        if args.lean:
            log = subprocess.check_output(["lean","-j4","-DwarningAsError=true","TwoContacts.lean"],cwd=path,text=True)
            assert log.splitlines() == (path/"TwoContacts-log.txt").read_text().splitlines()
    else:
        subprocess.run([sys.executable, "-B", "verify.py", *sys.argv[1:]], cwd=path, check=True)
print("All 14 studies passed the requested checks.")
