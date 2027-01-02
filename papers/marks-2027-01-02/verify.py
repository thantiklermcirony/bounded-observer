"""Portable integrity checks. Study code, proof builds and rendering are separate."""
from pathlib import Path
from hashlib import sha256
from zipfile import ZipFile
import json
import re

if not __debug__:
    raise SystemExit("Run with assertions on")
root = Path(__file__).resolve().parent
base = root.parents[1]
study = root/"Draft-R571"
prev = root.parent/"relay-2027-01-02"
archive = root.parent/"Bounded-Observer-R571-review.zip"
reg = base/"registry/studies-R571.json"


def check(folder, name):
    entries = {}
    for row in (folder/name).read_text("utf8").splitlines():
        digest, key = row.split("  ", 1)
        f = (folder/key).resolve()
        assert f.is_relative_to(folder) and f not in entries, key
        assert sha256(f.read_bytes()).hexdigest() == digest, f
        entries[f] = digest
    expected = {f for f in folder.rglob("*") if f.is_file() and
                "__pycache__" not in f.parts and f.suffix != ".olean"}
    assert set(entries) | {folder/name} == expected
    return entries


all_files = check(root, "EDITION-SHA256SUMS.txt")
assert len(check(study, "SHA256SUMS.txt")) == 23
idx = json.loads(reg.read_text("utf8"))["studies"]
assert len(idx) == 1
row = idx[0]
assert row["id"] == "R571" and base/row["working_directory"] == study
assert row["manifest_sha256"] == all_files[study/"SHA256SUMS.txt"]
assert row["receipt_sha256"] == all_files[base/row["receipt"]]
assert [base/k for k in row["pdfs"]] == [study/"paper/The-Missing-Record.pdf"]
assert len(row["calculations"]) == 6
for pair in row["calculations"]:
    assert all(study/pair[k] in all_files for k in ["source","expected"])
proofs = re.findall(r"^#print axioms (\S+)", (study/"Mark.lean").read_text("utf8"), re.M)
assert len(set(proofs)) == 15 and row["formal"][0]["targets"] == proofs
assert proofs == re.findall(r"^'([^']+)' depends on axioms:", (study/"Mark-log.txt").read_text("utf8"), re.M)
assert sha256(archive.read_bytes()).hexdigest() == archive.with_suffix(".zip.sha256").read_text("ascii").split()[0]


def adapted(key, raw):
    if key.endswith(".md"):
        raw = raw.replace(b"](../Draft-R", b"](../../relay-2027-01-02/Draft-R")
        raw = raw.replace(b"use the extracted archive and keep", b"use the full repository checkout or extract the review archive. Keep")
        raw = raw.replace(b"in its neighboring draft", b"in the corresponding R570 folder")
        raw = raw.replace(b"a local research draft", b"a research draft")
    if key == "Draft-R571/probe.py":
        return raw.replace(b"places = [here,",b'places = [here.parents[1] / "relay-2027-01-02" / "Draft-R570", here,')
    if key == "Draft-R571/verify.py":
        return raw.replace(b"in (root.parent/'Draft-R570'",b"in (root.parent.parent/'relay-2027-01-02'/'Draft-R570', root.parent/'Draft-R570'")
    return raw


current = {f.relative_to(root).as_posix() for f in all_files if f.parent != root}
current.update({"R571-replay.txt","Where-we-stand-R571.md"})
with ZipFile(archive) as z:
    assert z.testzip() is None
    paths = set(z.namelist())
    assert current <= paths and len(paths) == len(z.namelist()) == 496
    assert len(paths-current) == 470
    for key in paths-current:
        path = (prev/key).resolve()
        assert path.is_relative_to(prev) and path.read_bytes() == z.read(key), key
    for key in current:
        if key != "Draft-R571/SHA256SUMS.txt":
            assert adapted(key,z.read(key)) == (root/key).read_bytes(), key
    for line in z.read("Draft-R571/SHA256SUMS.txt").decode("utf8").splitlines():
        assert sha256(z.read("Draft-R571/"+line[66:])).hexdigest() == line[:64]
print("R571 supplement matched 496 archive entries, 15 printed declarations and six calculation pairs.")
