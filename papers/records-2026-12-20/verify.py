"""Read-only release check. Run from a checkout with Python 3.11+."""
from __future__ import annotations
from pathlib import Path
from hashlib import sha256
from urllib.parse import unquote
from zipfile import ZipFile
import csv
import json
import re
import subprocess
import sys
import tempfile

HERE = Path(__file__).resolve().parent
ROOT = HERE.parents[1]
EXP = ROOT / "experiments/2026-12-19-measurements"
MANIFEST = HERE / "MANIFEST.sha256"
SKIP = {".lake", "__pycache__", ".venv", ".pytest_cache"}
INDEX = HERE / "catalog.json"


def check(ok, detail):
    if not ok:
        raise ValueError(detail)


def parse(text):
    table = {}
    for line in text.splitlines():
        digest, name = line.split("  ", 1)
        check(re.fullmatch("[a-f0-9]{64}", digest) and name not in table, line)
        table[name] = digest
    return table


def files(base):
    return {f for f in base.rglob("*") if f.is_file() and not SKIP.intersection(f.relative_to(base).parts)}


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def verify_inventory():
    stated = parse(MANIFEST.read_text(encoding="utf-8"))
    found = {p.relative_to(ROOT).as_posix(): p for p in (files(EXP) | files(HERE)) - {MANIFEST}}
    check(found.keys() == stated.keys(), sorted(found.keys() ^ stated.keys())[:10])
    for name, p in found.items():
        check(not p.is_symlink() and digest(p) == stated[name], name)
    return len(found)


def local_links():
    total = 0
    cache = {}
    for p in files(HERE) | files(EXP):
        if p.suffix != ".md":
            continue
        for href in re.findall(r"\]\(([^)\s]+)\)", p.read_text(encoding="utf-8-sig")):
            if href.startswith(("https://", "http://", "mailto:")):
                continue
            path, _, anchor = href.partition("#")
            dest = (p.parent / unquote(path)).resolve() if path else p
            check(dest.is_relative_to(ROOT) and dest.exists(), (p, href))
            folder = ROOT
            for part in dest.relative_to(ROOT).parts:
                if folder not in cache:
                    cache[folder] = {child.name for child in folder.iterdir()}
                check(part in cache[folder], (p, href))
                folder = folder / part
            if anchor.startswith("L") and anchor[1:].isdigit():
                check(0 < int(anchor[1:]) <= len(dest.read_bytes().splitlines()), href)
            elif anchor and dest.suffix == ".md":
                headings = re.findall(r"^#+\s+(.+)$", dest.read_text(encoding="utf-8-sig"), re.M)
                check(anchor in {re.sub(r"[^\w -]", "", h.lower()).replace(" ", "-") for h in headings}, href)
            total += 1
    return total


def original_checks(src):
    count = 0
    for report in [*src.rglob("SHA256SUMS.txt"), *src.glob("release/*.sha256")]:
        folder = report.parent
        if folder.name == "stamp":
            folder = src / "frozen"
        elif folder.name.endswith("-stamp"):
            dest = folder.name.removesuffix("-stamp")
            folder = src / (dest + "-plan" if dest in ("hard", "transfer") else dest)
        elif folder.name == "release":
            folder = src
        for name, signature in parse(report.read_text(encoding="utf-8-sig")).items():
            path = (folder / name).resolve()
            check(path.is_relative_to(src) and digest(path) == signature, (report, name))
            count += 1
    return count


def check_kits(rows):
    packages = {ROOT / r["kit"] for r in rows if r["id"][0] in "ET"}
    check(len(packages) == 17, "wrong kit count")
    total = manifests = 0
    for path in sorted(packages):
        src = path.parent / "source"
        unpacked = {p.relative_to(src).as_posix():p for p in files(src)}
        with ZipFile(path) as z:
            check(len(z.namelist()) == len(unpacked) and set(z.namelist()) == set(unpacked), path)
            for name, p in unpacked.items():
                check(z.read(name) == p.read_bytes(), (path, name))
                total += 1
        manifests += original_checks(src)
    with ZipFile(EXP / "choice/Blind-Experiment-Packet.zip") as z:
        check(z.testzip() is None and set(z.namelist()) == {"START-HERE.txt", "round-1.txt", "round-2.txt"}, "packet")
    return total, manifests


def check_catalog():
    rows = json.loads(INDEX.read_text(encoding="utf-8"))
    ids = [f"{prefix}{i:02}" for prefix, n in (("A", 3), ("E", 5), ("T", 13)) for i in range(1, n+1)]
    check([r["id"] for r in rows] == ids and len({r["sha256"] for r in rows}) == 21, "paper list")
    check(sum(r["pages"] for r in rows) == 293 and sum(bool(r["lab"]) for r in rows) == 3, "pages or labs")
    for row in rows:
        for key in ("pdf", "guide", "kit", "lab"):
            if row[key]:
                check((ROOT/row[key]).is_file(), row[key])
        check(digest(ROOT/row["pdf"]) == row["sha256"], row["id"])
    reader = (HERE / "READ.html").read_text(encoding="utf-8")
    check(re.findall(r'<article id="([AET]\d\d)"', reader) == ids, "reading order")
    targets = {(HERE / ref).resolve() for ref in re.findall(r'href="([^"#]+)"', reader)}
    check(all(p.is_relative_to(ROOT) and p.is_file() for p in targets), "offline links")
    for r in rows:
        for field in ("guide","lab","kit","pdf"):
            if r[field]:
                check(ROOT / r[field] in targets, (r["id"],field))
    return rows


def check_proofs():
    table = (HERE/"PROOFS.md").read_text(encoding="utf-8")
    links = re.findall(r"^- \[([^\]]+)\]\(([^)]+\.lean)#L(\d+)\)", table, flags=re.M)
    names = []
    for name, file, line in links:
        code = (HERE/file).read_text(encoding="utf-8-sig").splitlines()
        check(re.search(r"(?:theorem|lemma)\s+" + re.escape(name.split(".")[-1]) + r"(?![\w'])",
                        code[int(line)-1]), (name, file, line))
        names.append(name)
    archived = []
    for f in sorted(HERE.glob("*/source/*-audit.txt")):
        for line in f.read_text(encoding="utf-8-sig").splitlines():
            m = re.fullmatch(r"'([^']+)' (?:does not depend on any axioms|depends on axioms: \[([^\]]+)\])", line)
            check(m and set((m[2] or "").split(", ")) <= {"", "propext", "Classical.choice", "Quot.sound"}, (f, line))
            archived.append(m[1])
    check(sorted(archived) == sorted(names) and len(names) == 566 and len(set(names)) == 554, "axiom index")
    check((HERE/"07-distance/source/reunion.csv").read_bytes() == (HERE/"08-equilibrium/source/clock-data.csv").read_bytes(), "clock source")


def sample():
    kit = HERE / "13-seven/source"
    with tempfile.TemporaryDirectory() as tmp:
        out = Path(tmp) / "test.csv"
        subprocess.run([sys.executable,"-B",str(kit/"spectra.py"),str(kit/"spectra.csv"),str(out)],
                       check=True, capture_output=True)
        check(out.read_bytes() == (kit/"readings.csv").read_bytes(), "spectrum reader")
    with (EXP/"reset/source/kingston_summary.csv").open(encoding="utf-8-sig",newline="") as f:
        scores = {(r["train"],r["cut"]):r for r in csv.DictReader(f)}
    primary = scores["0","0.5"]
    check(round(float(primary["code_vs_single"]),2) == -8.93 and round(float(primary["full_vs_single"]),2) == 32.61,
          "Kingston baseline")
    check(float(scores["0","0.55"]["code_vs_single"]) > 0, "Kingston sensitivity")


if __name__ == "__main__":
    print("Release files verified:", verify_inventory())
    rows = check_catalog()
    print("21 papers, 293 pages and three offline labs. Local document links checked:", local_links())
    print("17 kits matched their browsable copies. Members and original digest checks:", check_kits(rows))
    check_proofs()
    sample()
    print("566 audit entries, 554 names. Five spectrum cases and Kingston figures checked.")
