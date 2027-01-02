"""Check R572 edition bytes, archive and registry. Replay the study separately."""
from hashlib import sha256
import json
from pathlib import Path
import re
from zipfile import ZipFile


def check_manifest(folder, name):
    manifest = folder / name
    hashes = {}
    for line in manifest.read_text(encoding="utf8").splitlines():
        digest, key = line.split("  ", 1)
        path = (folder / key).resolve()
        assert path.is_relative_to(folder) and path.relative_to(folder).as_posix() == key, key
        assert path != manifest and path not in hashes, key
        assert sha256(path.read_bytes()).hexdigest() == digest, key
        hashes[path] = digest
    files = {p for p in folder.rglob("*") if p.is_file()
             and "__pycache__" not in p.parts and p.suffix != ".olean"}
    assert set(hashes) | {manifest} == files, files ^ (set(hashes) | {manifest})
    return hashes


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    root = Path(__file__).resolve().parent
    base = root.parents[1]
    study = root / "Draft-R572"
    archive = root.parent / "Bounded-Observer-R572-review.zip"
    registry = base / "registry/studies-R572.json"
    edition = check_manifest(root, "EDITION-SHA256SUMS.txt")
    study_files = check_manifest(study, "SHA256SUMS.txt")
    idx = json.loads(registry.read_text(encoding="utf8"))
    assert idx["schema"] == 1 and idx["coverage"] == ["R572", "R572"]
    row, = idx["studies"]
    assert row["id"] == "R572" and row["title"] == "R572 · One scale per vertex"
    assert base / row["working_directory"] == study
    assert base / row["guide"] == study / "README.md"
    assert base / row["overview"] == root / "Where-we-stand-R572.md"
    assert base / row["receipt"] == root / "R572-replay.txt"
    assert row["manifest_sha256"] == edition[study / "SHA256SUMS.txt"]
    assert row["receipt_sha256"] == edition[base / row["receipt"]]
    assert [base / p for p in row["pdfs"]] == [study / "paper/One-Scale-Per-Vertex.pdf"]
    assert base / row["pdfs"][0] in study_files
    assert row["verify_command"] == ["python", "-B", "verify.py"]
    assert row["add_for_compilation"] == ["--lean"] and row["optional_flags"] == [["--strict"]]
    assert study / "verify.py" in study_files

    papers = {p["paper"] for p in row["papers"]}
    assert len(row["papers"]) == len(papers) == 6
    assert papers == {"Global.md", "Three.md", "Four.md", "Grid.md", "Conformal.md", "Contour.md"}
    for item in row["papers"]:
        note = study / item["paper"]
        assert note in study_files and note.read_text(encoding="utf8").splitlines()[0] == "# " + item["title"]
        assert all(study / name in study_files for name in item["linked_artifacts"])
    jobs = {p["source"]: p["expected"] for p in row["calculations"]}
    names = ("grid", "quartic", "three", "four", "conformal", "response")
    assert len(row["calculations"]) == len(names)
    assert jobs == {name + ".py": name + ".txt" for name in names}
    assert all(study / name in study_files for name in (*jobs, *jobs.values()))

    lean, = row["formal"]
    assert lean["source"] == "Index.lean" and lean["axiom_report"] == "Index-log.txt"
    source = (study / lean["source"]).read_text(encoding="utf8")
    printed = re.findall(r"^#print axioms (\S+)$", source, flags=re.M)
    assert len(set(printed)) == len(printed) == 17 and lean["targets"] == printed
    assert printed == ["ReggeIndex." + name for name in re.findall(r"^theorem (\w+) ", source, re.M)]
    reports = (study / lean["axiom_report"]).read_text(encoding="utf8").splitlines()
    assert reports == [f"'{name}' depends on axioms: [propext, Classical.choice, Quot.sound]"
                       for name in printed]

    checksum = archive.with_suffix(".zip.sha256").read_text(encoding="ascii").split()[0]
    assert sha256(archive.read_bytes()).hexdigest() == checksum, archive
    packed = {p.relative_to(root).as_posix(): digest for p, digest in edition.items()
              if p.is_relative_to(study) or p.name in {"Where-we-stand-R572.md", "R572-replay.txt"}}
    assert len(packed) == len(study_files) + 3
    with ZipFile(archive) as z:
        assert len(z.namelist()) == len(packed) and set(z.namelist()) == set(packed)
        for name, digest in packed.items():
            assert sha256(z.read(name)).hexdigest() == digest, name
    print(f"R572 matched {len(packed)} archived files, 17 declarations and six calculation pairs.")


if __name__ == "__main__":
    main()
