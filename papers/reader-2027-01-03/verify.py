"""Check the R575–R601 collection offline, with Python 3.11+.

Run python -B verify.py from an extracted collection, or run this file by path
in the repository. The external study registry is checked when present, and
required in a repository. Use --registry PATH for another archive layout.

This checks bytes, indexes, dependencies and recorded evidence. It does not
rerun calculations, invoke Lean, contact a device or authenticate the publisher.
For the mathematical checks follow each study's guide in a trusted checkout.
"""
import argparse
from collections import Counter
from hashlib import sha256
import json
from pathlib import Path
import posixpath
import re

EDITION = "papers/reader-2027-01-03"
INDEX = "registry/studies-R601.json"
MANIFEST = "SHA256SUMS.txt"
CODES = tuple(f"R{n}" for n in range(575, 602))
EXTRAS = {
    "R576": ("Observation-Lab-R576",),
    "R577": ("R577-Circuit-followup",),
    "R578": ("R578-Exchange",),
    "R600": ("R600-paper", "R600-reader"),
}
STANDARD = {"propext", "Classical.choice", "Quot.sound"}


def require(ok, detail):
    if not ok:
        raise ValueError(str(detail))


def snapshot(root):
    """One read per artifact. Skip only local bytecode and known index locations."""
    data = {}
    ignore = {MANIFEST, INDEX, Path(INDEX).name}
    for p in root.rglob("*"):
        key = p.relative_to(root).as_posix()
        require(not p.is_symlink() and p.resolve().is_relative_to(root), f"Unexpected link {key}")
        if not p.is_file() or key in ignore:
            continue
        if "__pycache__" in p.parts and p.suffix == ".pyc":
            continue
        require(not any(c in key for c in "\n\r\\"), key)
        data[key] = p.read_bytes()
        require(data[key], f"Empty artifact {key}")
    return dict(sorted(data.items()))


def check_submanifest(folder, hashes, data):
    prefix = folder + "/"
    path = prefix + MANIFEST
    entries = {}
    for line in data[path].decode("utf8").splitlines():
        match = re.fullmatch(r"([0-9a-f]{64})  (.+)", line)
        require(match and match[2] not in entries, f"Invalid or duplicate entry in {path}: {line}")
        entries[match[2]] = match[1]
    expected = {k[len(prefix):]: v for k, v in hashes.items()
                if k.startswith(prefix) and k != path}
    changed = sorted(k for k in entries.keys() | expected.keys() if entries.get(k) != expected.get(k))
    require(not changed, f"{path} mismatches {changed}")
    return len(entries)


def formal_entry(key, text):
    source = text(key)
    targets = re.findall(r"^\s*#print axioms (\S+)", source, re.M)
    declared = re.findall(r"^\s*(?:private\s+)?(?:theorem|lemma)\s+([^ \n(:]+)", source, re.M)
    require(targets and sorted(declared) == sorted(s.rsplit(".", 1)[-1] for s in targets),
            f"Declaration and print lists differ in {key}")
    report = key.removesuffix(".lean") + "-log.txt"
    lines = text(report).splitlines()
    require(len(lines) == len(targets), f"Axiom trace length in {report}")
    for name, line in zip(targets, lines):
        if line == f"'{name}' does not depend on any axioms":
            continue
        prefix = f"'{name}' depends on axioms: ["
        require(line.startswith(prefix) and line.endswith("]") and
                set(line[len(prefix):-1].split(", ")) <= STANDARD, f"{report}: {line}")
    return dict(source=key, axiom_report=report, targets=targets)


def describe(data):
    """Return deterministic manifest and registry bytes from the same snapshot."""
    sha = {k: sha256(v).hexdigest() for k, v in sorted(data.items())}
    manifest = "".join(f"{h}  {k}\n" for k, h in sha.items()).encode("utf8")
    owners = {name: code for code in CODES for name in ("Draft-" + code, *EXTRAS.get(code, ()))}
    top = {k.split("/")[0] for k in sha if "/" in k}
    require(top == set(owners), f"Study directory differences {top ^ set(owners)}")
    groups = {code: [] for code in CODES}
    collection = []
    for key in sha:
        if "/" in key:
            code = owners[key.split("/")[0]]
        else:
            match = re.fullmatch(r"(?:Where-we-stand-)?(R\d{3})(?:-[^.]+)?\.[^.]+", key)
            if not match:
                collection.append(key)
                continue
            code = match[1]
        groups[code].append(key)
    sizes = {name: check_submanifest(name, sha, data) for name in owners}

    def text(k):
        return data[k].decode("utf-8-sig")

    def title(k):
        head = text(k).strip().splitlines()[0]
        require(head.startswith("# ") and head[2:].strip(), f"Missing heading {k}")
        return head[2:].strip()

    def public(k):
        return EDITION + "/" + k

    def linked(k):
        links = re.findall(r"\]\(([^()\s#]+)(?:#[^()\s]*)?\)", text(k))
        paths = {posixpath.normpath(posixpath.join(posixpath.dirname(k), link)) for link in links}
        return sorted(p for p in paths if p in sha and not p.endswith(".md"))

    for path in ("README.md", "verify.py", "R601-signs.html", "R600-paper/A-Room-for-a-Record.pdf",
                 "R576-lab-replay.txt", "R578-exchange-replay.txt"):
        require(path in data, f"Missing {path}")
    for k in sha:
        if k.endswith(".pdf"):
            require(data[k].startswith(b"%PDF-") and b"%%EOF" in data[k][-1024:], k)
        elif k.endswith(".json"):
            json.loads(text(k))

    studies, seen = [], set()
    by_digest = {v: k for k, v in sha.items()}
    require(len(by_digest) == len(sha), "Identical artifacts detected. Review ownership before counting.")
    for code, keys in groups.items():
        folder = "Draft-" + code
        guide = folder + "/README.md"
        overview = f"Where-we-stand-{code}.md" if code != "R575" else "Where-we-stand-R576.md"
        require(overview in data and title(guide).startswith(code), f"Check {code} guide and overview")
        receipt = code + "-replay.txt"
        verifier = text(folder + "/verify.py")
        flags = [opt for opt in ("--strict", "--lean", "--qiskit") if opt in verifier]
        # Match archived digest literals to actual sibling artifacts without executing study code.
        pins = re.findall(r"['\"]([a-f0-9]{64})['\"]", verifier)
        require(all(v in by_digest and by_digest[v] not in keys for v in pins), f"{code} dependency digest")
        formal = [formal_entry(k, text) for k in keys if k.endswith(".lean")]
        for item in formal:
            for target in item["targets"]:
                require(target not in seen, f"Repeated Lean target {target}")
                seen.add(target)
        calculations = []
        for k in keys:
            if not k.endswith(".py") or k[:-3] + ".txt" not in sha:
                continue
            calculations.append(dict(source=k, expected=k[:-3] + ".txt"))
        # A transcript pair only proves the files exist. Require replay lines for
        # the 27 main studies and R578-Exchange, which supply full receipts.
        checks = {folder: receipt}
        if code == "R578":
            checks["R578-Exchange"] = "R578-exchange-replay.txt"
        for name, record in checks.items():
            lines = text(record).splitlines()
            require(f"{name} SHA-256 matched {sizes[name]} files" in lines, f"Check file count in {record}")
            for item in calculations:
                k = item["source"]
                if k.startswith(name + "/"):
                    require(f"{Path(k).stem} transcript matched" in lines, f"Missing {k} in {record}")
            for item in formal:
                k = item["source"]
                if k.startswith(name + "/"):
                    msg = f"{Path(k).stem} Lean transcript matched, {len(item['targets'])} declarations "
                    require(any(line.startswith(msg) for line in lines), f"Missing {k} in {record}")
        studies.append(dict(
            id=code, title=title(guide), overview=public(overview), guide=public(guide),
            working_directory=public(folder), verify_command=["python", "-B", "verify.py"],
            optional_flags=flags, receipt=public(receipt), receipt_sha256=sha[receipt],
            manifest_sha256=sha[folder + "/" + MANIFEST],
            supplementary_directories=list(EXTRAS.get(code, ())),
            pinned_dependencies=sorted(by_digest[v] for v in pins),
            papers=[dict(paper=k, title=title(k), linked_artifacts=linked(k)) for k in keys
                    if k.endswith(".md") and "/" in k and not k.endswith("/README.md")],
            formal=formal, calculations=calculations,
            visualizations=[k for k in keys if k.endswith(".html")],
            documents=[k for k in keys if k.endswith(".pdf")],
            circuits=[k for k in keys if k.endswith(".qasm")], files=keys))

    suffixes = Counter(Path(k).suffix for k in sha)
    counts = dict(studies=len(studies), supplements=len(owners) - len(studies),
                  files_in_manifest=len(sha), nested_manifests=len(sizes),
                  files_by_extension=dict(sorted(suffixes.items())),
                  lean_targets=len(seen), python_transcript_pairs=sum(len(x["calculations"]) for x in studies))
    registry = dict(
        schema=1, coverage=[CODES[0], CODES[-1]], collection=EDITION,
        scope="Recorded mathematical work, software and model calculations. Lean traces cover selected steps. "
              "The six-history sign test is numerical and a seventh gas can share a sign pattern. "
              "The record recovery result assumes projected dynamics and a joint decoder.",
        use="Guide, overview, receipt and working_directory start at the repository root. Run verify_command "
            "in working_directory. Other file paths start at collection. The files arrays and collection_files "
            "partition the manifest. Other fields are references. Dependencies belong to their original study. "
            "Python pairs record same-stem files. See each study guide for replay coverage and prerequisites.",
        manifest_sha256=sha256(manifest).hexdigest(), counts=counts, collection_files=collection, studies=studies)
    return manifest, (json.dumps(registry, ensure_ascii=False, indent=2) + "\n").encode("utf8")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--registry", type=Path, help="Path to a separate studies-R601.json")
    args = parser.parse_args()
    root = Path(__file__).resolve().parent
    manifest, registry = describe(snapshot(root))
    actual = (root / MANIFEST).read_bytes()
    if actual != manifest:
        delta = set(actual.decode("utf8").splitlines()) ^ set(manifest.decode("utf8").splitlines())
        raise ValueError(f"Collection manifest differs in content, order or line endings. {sorted(delta)[:4]}")
    indexes = [p for p in (root / INDEX, root / Path(INDEX).name, root.parent / INDEX) if p.is_file()]
    if root.parent.name == "papers":
        repo = root.parent.parent
        if (repo / INDEX).exists() or (repo / ".git").exists() or (repo / "registry/claims.json").exists():
            indexes.append(repo / INDEX)
    if args.registry:
        indexes.append(args.registry.resolve())
    for index in set(indexes):
        require(index.read_bytes() == registry, f"Registry differs: {index}")
    counts = json.loads(registry)["counts"]
    print("R575–R601 collection SHA-256 matched", counts["files_in_manifest"], "files including",
          counts["nested_manifests"], "nested manifests.")
    print(counts["studies"], "studies,", counts["supplements"], "supplements,",
          counts["lean_targets"], "distinct Lean targets,", counts["python_transcript_pairs"],
          "Python/transcript pairs.")
    print("Registry matched." if indexes else "Standalone archive. No external registry supplied.")
    print("Saved evidence only. No calculations or Lean compilation rerun.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, OSError) as error:
        raise SystemExit(f"Integrity check failed: {error}") from error
