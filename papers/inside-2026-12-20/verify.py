"""Check the first 17 papers, optionally replaying trusted scripts in temporary copies."""
from argparse import ArgumentParser
from hashlib import sha256
from io import BytesIO
import json
import math
import os
from pathlib import Path
import re
import subprocess
import sys
from tempfile import TemporaryDirectory
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent


def sha(data):
    return sha256(data).hexdigest()


def manifest(data):
    rows = {}
    for line in data.decode("utf8").splitlines():
        h, name = line.split("  ", 1)
        assert re.fullmatch("[a-f0-9]{64}", h), name
        assert re.fullmatch("[A-Za-z0-9_./-]+", name), name
        assert all(part not in {"", ".", ".."} for part in name.split("/"))
        assert name not in rows, name
        rows[name] = h
    return rows


def members(data, name, source=None):
    with ZipFile(BytesIO(data)) as z:
        paths = z.namelist()
        assert len(paths) == len(set(p.casefold() for p in paths))
        assert all(p.split("/")[0] == name and p.count("/") == 1 for p in paths)
        files = {p.split("/")[1]: z.read(p) for p in paths}
    current = manifest(files["MANIFEST.sha256"])
    assert current == {p: sha(b) for p, b in files.items() if p != "MANIFEST.sha256"}
    if source:
        expected = source["source_manifest_sha256"]
        archived = files.get("ORIGINAL.sha256", files["MANIFEST.sha256"])
        assert sha(archived) == expected
        original = manifest(archived)
        changes = sorted(n for n in original if current.get(n) != original[n])
        assert changes == source["modified_or_omitted"], changes
        assert sorted(set(current) - set(original)) == source["added"]
    for p, b in files.items():
        if p.endswith(".zip"):
            with ZipFile(BytesIO(b)) as other:
                nested, = {s.split("/")[0] for s in other.namelist()}
            members(b, nested)
        if p.endswith(".npz"):
            with ZipFile(BytesIO(b)) as other:
                assert other.testzip() is None
    return files


def compare(old, new):
    if isinstance(old, dict):
        assert set(old) == set(new)
        for k in old:
            compare(old[k], new[k])
    elif isinstance(old, list):
        assert len(old) == len(new)
        for a, b in zip(old, new):
            compare(a, b)
    elif isinstance(old, float):
        assert math.isclose(old, new, rel_tol=1e-9, abs_tol=1e-11)
    else:
        assert old == new


def replay(files, number, scratch=None):
    # No downloads or source-data flags. The scripts are code, not sandboxed.
    env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1",
               OPENBLAS_NUM_THREADS="2", OMP_NUM_THREADS="2", MKL_NUM_THREADS="2")
    with TemporaryDirectory(dir=scratch) as tmp:
        work = Path(tmp)
        for f, content in files.items():
            assert re.fullmatch(r"[A-Za-z0-9_][A-Za-z0-9_.-]*", f), f
            (work/f).write_bytes(content)
        calls = {1: ["bench_check.py", "walk.py"],
                 2: ["verify.py", "joint.py"]}.get(number, ["verify.py"])
        if "verify_public.py" in files:
            calls = ["verify_public.py" if f == "verify.py" else f for f in calls]
        for f in calls:
            result = subprocess.run([sys.executable, "-B", f], cwd=work, env=env,
                                    stdout=subprocess.PIPE, stderr=subprocess.STDOUT)
            if result.returncode:
                print(result.stdout.decode("utf8", "replace")[-3000:])
                raise RuntimeError(f"Package {number}, {f} failed.")
        if number in (1, 2):
            output = "walk.json" if number == 1 else "joint.json"
            compare(json.loads(files[output]), json.loads((work/output).read_bytes()))


def main():
    if not __debug__:
        raise SystemExit("Run without optimization so checks remain enabled.")
    p = ArgumentParser(description=__doc__)
    p.add_argument("--originals", type=Path, help="Also match original source ZIPs from this folder.")
    p.add_argument("--replay", action="store_true", help="Execute archived offline checks in fresh copies.")
    p.add_argument("--only", type=int, nargs="+", choices=range(1, 18), help="Limit replay to selected numbers.")
    p.add_argument("--scratch", type=Path, help="Existing directory for temporary copies.")
    args = p.parse_args()
    if args.only and not args.replay:
        p.error("--only requires --replay")
    inventory = manifest((ROOT/"PACKAGES.sha256").read_bytes())
    for path, expected in inventory.items():
        assert sha((ROOT/path).read_bytes()) == expected, path
    records = json.loads((ROOT/"catalog.json").read_bytes())["packages"]
    assert [r["number"] for r in records] == list(range(1, 18))
    for r in records:
        number = r["number"]
        raw = (ROOT/r["zip"]).read_bytes()
        assert sha(raw) == r["sha256"]
        assert all(r[k] in inventory for k in ["guide", "pdf", "zip"])
        files = members(raw, r["root"], r)
        pdf = (ROOT/r["pdf"]).read_bytes()
        assert pdf == files[Path(r["pdf"]).name] and sha(pdf) == r["pdf_sha256"]
        assert len(files) == r["files"]
        for k, h in r["nested"].items():
            assert sha(files[k]) == h
        if not r["modified_or_omitted"]:
            assert r["source_sha256"] == r["sha256"]
        if args.originals:
            original = (args.originals / r["source_zip"]).read_bytes()
            assert sha(original) == r["source_sha256"]
            source = members(original, r["root"])
            assert sha(source["MANIFEST.sha256"]) == r["source_manifest_sha256"]
        if args.replay and (not args.only or number in args.only):
            replay(files, number, args.scratch)
            print(f"{number:02d} offline replay passed", flush=True)
    print(f"Verified {len(records)} packages and {len(inventory)} staged files.")


if __name__ == "__main__":
    main()
