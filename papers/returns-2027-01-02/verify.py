"""Check R573 and R574 files, registry, compiler reports and review archives.

This is an offline integrity check. Run each study's verify.py for calculations
and optional Lean compilation. The separate circuit simulation needs Qiskit.
"""
import ast
from hashlib import sha256
import json
from pathlib import Path
import re
from zipfile import ZipFile

EDITION = "papers/returns-2027-01-02"
REGISTRY = "registry/studies-R574.json"
STUDIES = ("R573", "R574")
LEAN = {"R573": ("Odds", 43), "R574": ("Returns", 22)}
JOBS = {
    "R573": ("minimal topology shapes trace_check finite gate",
             "conformal inverse four floor hidden stability paired scan stress noise"),
    "R574": ("returns localtime shape sharp memory stopping", "monitor mesh quantum"),
}
CIRCUITS = [f"circuits/{arm}.qasm" for arm in ("full", "weak", "partial", "coherent")]
# Each bare calculation name expands to its program and recorded output.
ARTIFACTS = {
    "R573": {
        "Four": "Odds.lean four minimal inverse.py conformal.py tables572.py",
        "Floor": "Odds.lean floor",
        "Terminals": "noise finite",
        "Gate": "Odds.lean gate finite",
        "Metric": "inverse conformal tables572.py",
        "Stability": "stability",
        "Hidden": "hidden",
        "Topology": "topology",
        "Trace": "trace_check",
        "Shapes": "shapes",
        "Record": "Odds.lean Odds-log.txt paired stress",
        "Clock": "stress",
        "Sweep": "Odds.lean Odds-log.txt scan paired",
    },
    "R574": {
        "Returns": "Returns.lean Returns-log.txt returns",
        "LocalTime": "localtime",
        "Stopping": "stopping",
        "Mesh": "mesh conformal.py tables572.py",
        "Shape": "shape",
        "Quantum": "quantum",
        "Monitor": "Returns.lean Returns-log.txt monitor circuits/qverify",
        "Sharp": "sharp",
        "Memory": "memory monitor.py",
        "Run": "monitor circuits/qverify " + " ".join(CIRCUITS),
    },
}
STATUS = {
    "R573": "The four-bit comparison assumes specified scale laws and calibrated readings. "
            "The geometric inverse has separate hypotheses. The numerical controls are synthetic.",
    "R574": "Return identification requires a bound on accessible modes. The five-tick test "
            "uses a passive reversible comparison class. General hidden Markov memory bounds "
            "are separate written arguments. The circuit results are ideal simulations.",
}


def digest(path):
    return sha256(path.read_bytes()).hexdigest()


def check_manifest(folder, name):
    manifest = folder / name
    hashes = {}
    for line in manifest.read_text(encoding="utf8").splitlines():
        target, key = line.split("  ", 1)
        path = (folder / key).resolve()
        assert path.is_relative_to(folder) and path.relative_to(folder).as_posix() == key, key
        assert path != manifest and path not in hashes, key
        assert digest(path) == target, key
        hashes[path] = target
    files = {p for p in folder.rglob("*") if p.is_file()
             and "__pycache__" not in p.parts and p.suffix != ".olean"}
    assert set(hashes) | {manifest} == files, files ^ (set(hashes) | {manifest})
    return hashes


def heading(path):
    line = path.read_text(encoding="utf8").splitlines()[0]
    assert line.startswith("# ") and line[2:].strip(), path
    return line[2:].strip()


def study_material(code, folder):
    papers = []
    for stem, entries in ARTIFACTS[code].items():
        note = stem + ".md"
        links = []
        for name in entries.split():
            links.extend([name] if "." in name else [name+".py", name+".txt"])
        assert len(set(links)) == len(links)
        assert all((folder / name).is_file() for name in links), note
        papers.append(dict(paper=note, title=heading(folder / note), linked_artifacts=links))
    assert {p.name for p in folder.glob("*.md") if p.name != "README.md"} == {
        item["paper"] for item in papers}

    stem, count = LEAN[code]
    src, report = stem+".lean", stem+"-log.txt"
    assert list(folder.rglob("*.lean")) == [folder / src]
    source = (folder / src).read_text(encoding="utf8")
    printed = re.findall(r"^#print axioms (\S+)$", source, re.M)
    # Sweep requests several reports in a different order from its declarations.
    declarations, namespace = [], None
    for line in source.splitlines():
        if match := re.fullmatch(r"namespace (\w+)", line):
            assert namespace is None
            namespace = match[1]
        elif line == f"end {namespace}":
            namespace = None
        elif match := re.match(r"^(?:theorem|lemma) (\w+)\b", line):
            assert namespace
            declarations.append(namespace + "." + match[1])
    assert namespace is None and len(printed) == len(set(printed)) == count
    assert sorted(declarations) == sorted(printed), code
    reports = (folder / report).read_text(encoding="utf8").splitlines()
    assert reports == [f"'{name}' depends on axioms: [propext, Classical.choice, Quot.sound]"
                       for name in printed], code
    formal = [dict(source=src, axiom_report=report, targets=printed)]

    exact, numerical = (group.split() for group in JOBS[code])
    script = (folder / "verify.py").read_text(encoding="utf8")
    assignments = {n.targets[0].id: ast.literal_eval(n.value) for n in ast.walk(ast.parse(script))
                   if isinstance(n, ast.Assign) and isinstance(n.targets[0], ast.Name)
                   and n.targets[0].id in ("exact", "numerical")}
    assert assignments == {"exact": exact, "numerical": numerical}, code
    helpers = {"tables572.py", "verify.py"}
    if code == "R574":
        helpers.add("conformal.py")
    assert {p.name for p in folder.glob("*.py")} == helpers | {
        name+".py" for name in exact+numerical}, code
    calculations = []
    for name in exact+numerical:
        assert (folder / (name+".txt")).is_file()
        rule = ("exact transcript comparison by default" if name in exact
                else "--strict for exact transcript comparison")
        calculations.append(dict(source=name+".py", expected=name+".txt", requires=rule))
    extra = []
    if code == "R574":
        assert {p.relative_to(folder).as_posix() for p in folder.rglob("*.qasm")} == set(CIRCUITS)
        transcript = (folder / "circuits/qverify.txt").read_text(encoding="utf8").splitlines()
        assert transcript == ["Qiskit 2.6.3 ideal statevectors, no device submission"] + [
            f"{Path(c).stem} {n} qubits, 32 words and 6 first-click bins within 1e-12"
            for c, n in zip(CIRCUITS, (11, 11, 11, 7))]
        extra.append(dict(source="circuits/qverify.py", expected="circuits/qverify.txt",
                          command=["python", "-B", "circuits/qverify.py"], circuits=CIRCUITS,
                          requires="Optional Qiskit statevector check with NumPy. "
                                   "Recorded with Qiskit 2.6.3. No device results."))
    return dict(papers=papers, formal=formal, calculations=calculations, optional_calculations=extra)


def study_registry(root):
    studies = []
    for code in STUDIES:
        folder = root / ("Draft-"+code)
        wd = EDITION + "/" + folder.name
        overview, receipt = f"Where-we-stand-{code}.md", f"{code}-replay.txt"
        assert (root / overview).is_file()
        data = study_material(code, folder)
        pdf, = folder.rglob("*.pdf")
        assert pdf.parent == folder / "paper" and pdf.read_bytes().startswith(b"%PDF-")
        replay = (root / receipt).read_text(encoding="utf8").splitlines()
        assert all(Path(item["source"]).stem+" transcript matched" in replay
                   for item in data["calculations"]), receipt
        stem, count = LEAN[code]
        assert f"{stem} Lean transcript matched, {count} declarations with standard axioms" in replay
        studies.append(dict(
            id=code, title=heading(folder / "README.md"),
            overview=EDITION+"/"+overview, guide=wd+"/README.md", receipt=EDITION+"/"+receipt,
            receipt_sha256=digest(root / receipt), evidence_status=STATUS[code],
            working_directory=wd, manifest_sha256=digest(folder / "SHA256SUMS.txt"),
            verify_command=["python", "-B", "verify.py"], add_for_compilation=["--lean"],
            optional_flags=[["--strict"]], **data,
            additional_receipts=[wd+"/"+c["expected"] for c in data["optional_calculations"]],
            visualizations=[], pdfs=[wd+"/paper/"+pdf.name]))
    return dict(
        schema=1, coverage=list(STUDIES),
        scope="R573 and R574 contain 65 Lean declarations and 25 standard calculation pairs. "
              "The optional Qiskit simulation checks four circuits separately. "
              "The geometric and physical interpretations require additional premises.",
        use="Paths start at the repository root except source, expected, paper, linked_artifacts, "
            "axiom_report, circuits and visualizations, which start at working_directory. "
            "Run each command from working_directory. The study guides describe setup and scope.",
        studies=studies)


def check_zip(root, code, packed):
    path = root.parent / f"Bounded-Observer-{code}-review.zip"
    checksum = path.with_suffix(".zip.sha256").read_text(encoding="ascii").split()
    assert checksum == [digest(path), path.name], path
    with ZipFile(path) as archive:
        assert len(archive.namelist()) == len(packed) and set(archive.namelist()) == set(packed), path
        for name, target in packed.items():
            assert sha256(archive.read(name)).hexdigest() == target, name


def main():
    if not __debug__:
        raise SystemExit("Run with assertions enabled")
    root = Path(__file__).resolve().parent
    base = root.parents[1]
    assert root == base / EDITION
    edition = check_manifest(root, "EDITION-SHA256SUMS.txt")
    assert (root / "README.md") in edition and (root / "verify.py") in edition
    registry = json.loads((base / REGISTRY).read_text(encoding="utf8"))
    assert registry == study_registry(root), "Study registry differs"
    packed = {}
    for code in STUDIES:
        folder = root / ("Draft-"+code)
        files = check_manifest(folder, "SHA256SUMS.txt")
        part = {p.relative_to(root).as_posix(): target for p, target in edition.items()
                if p.is_relative_to(folder) or p.name in (f"Where-we-stand-{code}.md", f"{code}-replay.txt")}
        assert len(part) == len(files)+3 and not set(part).intersection(packed)
        # R573 stands alone. The R574 archive includes both studies.
        packed.update(part)
        check_zip(root, code, packed)
        print(f"{code} archive matched {len(packed)} files.")
    print("Matched 65 Lean declarations and 16 + 9 standard calculation pairs.")
    print("Optional Qiskit transcript checked separately for four ideal circuits. No device data.")
    print("Static verification only. Run each study's verify.py for replay.")


if __name__ == "__main__":
    main()
