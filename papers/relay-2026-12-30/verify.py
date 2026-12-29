"""Check R363 through R411 from a trusted checkout."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Assertions are required.")
parser = ArgumentParser(description=__doc__)
parser.add_argument("--portable", action="store_true", help="also audit the individual studies")
args = parser.parse_args()
root = Path(__file__).resolve().parent


def verify(directory, manifest):
    rows = (directory / manifest).read_text(encoding="utf8").splitlines()
    files = {p.relative_to(directory).as_posix(): p for p in directory.rglob("*")
             if p.is_file() and "__pycache__" not in p.parts and p != directory / manifest}
    assert sorted(rows) == sorted(sha256(p.read_bytes()).hexdigest() + "  " + name
                                  for name, p in files.items()), directory.name
    return files


files = verify(root, "COLLECTION-SHA256SUMS.txt")
studies = range(363, 412)
for n in studies:
    verify(root / f"Draft-R{n}", "SHA256SUMS.txt")
    for key in [f"Draft-R{n}/README.md", f"Where-we-stand-R{n}.md", f"R{n}-replay.txt"]:
        assert key in files, key
verify(root / "Sampling-R363", "SHA256SUMS.txt")
links = 0
for key, p in files.items():
    if p.suffix not in {".md", ".html"}:
        continue
    pattern = r'\]\(([^)]+)\)' if p.suffix == ".md" else r"""(?:href|src)=["']([^"']+)["']"""
    for url in re.findall(pattern, p.read_text(encoding="utf8")):
        if url.startswith(("https://", "http://", "#", "mailto:", "data:")):
            continue
        name = (p.parent / url.split("#")[0]).resolve().relative_to(root).as_posix()
        assert name in files or name == "COLLECTION-SHA256SUMS.txt", (key, url)
        links += 1
print(f"{len(files)} file digests, 50 folder manifests and {links} local references verified.")
if args.portable:
    for n in studies:
        run = subprocess.run([sys.executable, "-B", "verify.py"], cwd=root / f"Draft-R{n}",
                             capture_output=True, encoding="utf8")
        if run.returncode:
            raise RuntimeError(f"R{n}\n{run.stdout}\n{run.stderr}")
    print("49 individual default audits passed. Additional numerical and Lean replays are separate.")
print("R363–R411 release verified.")
