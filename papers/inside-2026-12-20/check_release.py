"""Check all files and saved compiler references. No downloads or source changes."""
import csv
import hashlib
import json
from pathlib import Path
import os
import re
import subprocess
import sys
import tempfile
from zipfile import ZipFile

root = Path(__file__).resolve().parent
boundary = "The-Cost-of-a-Boundary"
archive = "downloads/Bounded-Observer-" + boundary + ".zip"


def sha(data):
    return hashlib.sha256(data).hexdigest()


def inventory():
    names = set()
    for line in (root / "MANIFEST.sha256").read_text(encoding="utf8").splitlines():
        h, s = line.split("  ", 1)
        assert re.fullmatch(r"[a-zA-Z0-9_.\-/]+", s) and not s.startswith("/")
        assert all(t not in {"..", ".", ""} for t in s.split("/"))
        f = root/s
        assert s not in names and sha(f.read_bytes()) == h, s
        names.add(s)
    names.add("MANIFEST.sha256")
    assert len(names) == len(set(s.casefold() for s in names))
    for s in names:
        if not s.endswith(".md"):
            continue
        doc = (root/s).read_text(encoding="utf8")
        for target in re.findall(r"\]\(([^()\s]+)\)", doc):
            path = target.partition("#")[0]
            if not path or path.startswith(("https://", "http://")):
                continue
            dest = (root/s).parent/path
            if path.endswith("/"):
                dest = dest/"README.md"
            rel = os.path.relpath(dest, root).replace(os.sep, "/")
            assert rel in names, (s, target)
    with ZipFile(root/archive) as z:
        local = [s for s in names if s.startswith("18-boundary/")]
        assert len(z.namelist()) == len(local) == 27
        for s in local:
            assert z.read(boundary + "/" + Path(s).name) == (root/s).read_bytes()
    print(f"Checked {len(names)-1} digests, local links and paper 18 ZIP.", flush=True)


def statements():
    sources, reports, expected = {}, {}, set()
    items = json.loads((root/"catalog.json").read_bytes())["packages"]
    for name in [r["zip"] for r in items] + [""]:
        if name:
            with ZipFile(root/name) as z:
                files = {f: z.read(f) for f in z.namelist() if f.endswith((".lean", "-audit.txt"))}
        else:
            files = {"18-boundary/"+p.name: p.read_bytes() for p in (root/"18-boundary").iterdir()
                     if p.name.endswith((".lean", "-audit.txt"))}
        for f, data in files.items():
            lines = data.decode("utf-8-sig").splitlines()
            if f.endswith(".lean"):
                sources[name, f] = sha(data), lines
                for n, line in enumerate(lines, 1):
                    if line.startswith("theorem "):
                        expected.add((name, f, n))
            else:
                reports[name, f] = lines
    names = set()
    with (root/"statements.csv").open(encoding="utf8", newline="") as stream:
        for row in csv.DictReader(stream):
            a, f, n = row["archive"], row["source"], int(row["line"])
            key = row["declaration"]
            h, lines = sources[a, f]
            assert h == row["source_sha256"] and key not in names
            assert lines[n-1].split()[1] == key.split(".")[-1], key
            expected.remove((a, f, n))
            receipt = reports[a, row["report"]]
            assert any(h in line and line.startswith(Path(f).name+" ") for line in receipt)
            log = receipt[int(row["report_line"])-1]
            ax = row["axioms"]
            assert ax == "none" or set(ax.split(", ")) <= {"propext", "Classical.choice", "Quot.sound"}
            suffix = "does not depend on any axioms" if ax == "none" else f"depends on axioms: [{ax}]"
            assert log == f"'{key}' {suffix}", key
            names.add(key)
    assert not expected and len(names) == 951 and len(sources) == 80
    print("Matched 951 declarations to 80 sources and saved reports.", flush=True)


def run(name, *opts, cwd=root):
    subprocess.run([sys.executable, "-B", name, *opts], cwd=cwd, check=True,
                   env=dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1"))


if __name__ == "__main__":
    if not __debug__ or sys.argv[1:] not in ([], ["--full"]):
        raise SystemExit("Use python -B check_release.py [--full] with assertions enabled.")
    inventory()
    statements()
    run("correction.py")
    for f in ["gates.py","waves.py","device.py"]:
        run("clocks/"+f)
    run("verify.py", *(["--replay"] if "--full" in sys.argv else []))
    if "--full" in sys.argv:
        run("clocks/check_limit.py")
        run("clocks/distance.py")
        run("clocks/strip.py")
        with tempfile.TemporaryDirectory() as tmp:
            with ZipFile(root/archive) as z:
                z.extractall(tmp)
            run("verify.py", cwd=Path(tmp)/boundary)
    print("Supplement checks passed. The compiler reports were inspected without rebuilding Lean.")
