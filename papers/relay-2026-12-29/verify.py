"""Verify the R334–R362 archive and, optionally, replay the portable studies."""
from argparse import ArgumentParser
from hashlib import sha256
from pathlib import Path
from zipfile import ZipFile
import posixpath
import re
import subprocess
import sys

if not __debug__:
    raise RuntimeError("Run this verifier with assertions enabled.")
parser = ArgumentParser(description=__doc__)
parser.add_argument("--portable", action="store_true", help="also run each study offering --portable")
args = parser.parse_args()
root = Path(__file__).resolve().parent
index = "COLLECTION-SHA256SUMS.txt"
ledger = "R334-R362-checks.txt"
files = {p.relative_to(root).as_posix(): p.read_bytes() for p in root.rglob("*")
         if p.is_file() and "__pycache__" not in p.parts}


def read(p):
    return files[p].decode("utf8")


def digest(p):
    return sha256(files[p]).hexdigest()


def check_manifest(path, members):
    expected = "".join(f"{digest(p)}  {key}\n" for key, p in sorted(members.items()))
    assert sorted(read(path).splitlines()) == sorted(expected.splitlines()), path


check_manifest(index, {p: p for p in files if p != index})
additions = {index, ledger, "README.md", "R334-R362.md", "verify.py", "CHECKS.md"}
source = {("README.md" if p == "Local-edition.md" else p): p for p in files
          if p not in additions and p != "EDITION-SHA256SUMS.txt"}
assert len(source) == 1555
check_manifest("EDITION-SHA256SUMS.txt", source)
folders = sorted({p.split("/")[0] for p in files if "/" in p})
assert len(folders) == 37
for folder in folders:
    if folder == "Two-copies-R343":
        continue
    path = folder + "/SHA256SUMS.txt"
    check_manifest(path, {p[len(folder)+1:]: p for p in files
                          if p.startswith(folder+"/") and p != path})

links = 0
for p in files:
    if p.endswith(".md"):
        urls = re.findall(r"\]\(([^ )]+)\)", read(p))
    elif p.endswith(".html"):
        urls = re.findall(r"""(?:href|src)=["']([^"']+)["']""", read(p))
    else:
        continue
    for url in urls:
        if url.startswith(("https:", "http:", "mailto:", "#", "data:")):
            continue
        target = posixpath.normpath(posixpath.join(posixpath.dirname(p), url.split("#")[0]))
        assert target in files, (p, url)
        links += 1

archives = sorted(p for p in files if p.endswith(".zip"))
assert len(archives) == 31
for name in archives:
    signature = digest(name) + "  " + name
    assert read(name + ".sha256").strip() == signature
    if name.startswith("Bounded-Observer-"):
        label = name[len("Bounded-Observer-"):-4]
        receipt = read(label + "-checks.txt")
        assert signature in receipt and label.replace("-", " ") + " replay complete" in receipt
    with ZipFile(root / name) as z:
        assert len(z.namelist()) == len(set(z.namelist()))
        for p in z.namelist():
            assert z.read(p) == files[p], (name, p)

for ext in (".lean", "-log.txt"):
    assert files["Inside-R335/Local"+ext] == files["Six-comparisons-R334/Local"+ext]
originals = sorted(p for p in files if p.endswith(".lean") and p != "Inside-R335/Local.lean")
assert len(originals) == len({digest(p) for p in originals}) == 150
names = set()
for p in originals:
    src = read(p)
    declarations = re.findall(r"^(?:lemma|theorem) ([\w.]+)", src, re.M)
    queries = re.findall(r"^#print axioms (\S+)", src, re.M)
    lines = read(p[:-5]+"-log.txt").splitlines()
    assert len(declarations) == len(queries) == len(lines), p
    for line, query in zip(lines, queries):
        name = line.split("'")[1]
        assert name == query or name.endswith("."+query), (p, name, query)
        assert name not in names, name
        names.add(name)
        if line.endswith("does not depend on any axioms"):
            continue
        deps = line.split("depends on axioms: [")[1].rstrip("]").split(", ")
        assert set(deps) <= {"propext", "Classical.choice", "Quot.sound"}, p
assert len(names) == 1945
assert "Lean reports checked for 32 R362 statements" in read("R362-replay.txt")
for folder in folders:
    subset = [p for p in files if p.startswith(folder+"/")]
    lean = [p for p in originals if p.startswith(folder+"/")]
    count = sum(len(read(p[:-5]+"-log.txt").splitlines()) for p in lean)
    assert f"{folder} {len(subset)} {len(lean)} {count}" in read(ledger).splitlines()
for name in archives:
    assert digest(name)+"  "+name in read(ledger).splitlines()

print(len(files)-1, "files hashed,", links, "local links,", len(archives), "archives checked.")
print(len(originals), "distinct Lean files,", len(names), "saved axiom reports. No recompilation.")
if args.portable:
    studies = [p for p in folders if p.startswith("Inside-R") or p in ("Load-R351", "Source-R352")]
    assert len(studies) == 29
    for p in studies:
        subprocess.run([sys.executable, "-B", "-X", "utf8", "verify.py", "--portable"],
                       cwd=root/p, check=True)
    print("29 portable checks complete. See CHECKS.md for full replay instructions.")
