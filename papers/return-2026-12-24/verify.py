"""Verify the reading edition and original archives offline with Python 3.10+.

This audits delivery and source correspondence. It never extracts an archive,
executes archived code or reruns Lean. See CHECKS.md for scientific replays.
"""
from argparse import ArgumentParser
from hashlib import sha256
from io import BytesIO
from pathlib import Path
import re
from zipfile import BadZipFile, ZipFile


ROOT = Path(__file__).resolve().parent
LATEST = 101
SUMS = "SHA256SUMS.txt"
R94_SHA256 = "482b8eb92c644a90b57674e7d81e1608a1e9b7675802c7faaeaa1c40fa483c6a"


def inventory(root):
    """Hash the exact distributed bytes, including all child manifests."""
    return {p.relative_to(root).as_posix(): sha256(p.read_bytes()).hexdigest()
            for p in root.rglob("*") if p.is_file() and p != root/SUMS
            and "__pycache__" not in p.relative_to(root).parts}


def manifest(raw, label):
    hashes = {}
    for number, line in enumerate(raw.decode("utf-8-sig").splitlines(), 1):
        digest, _, name = line.partition("  ")
        if not re.fullmatch("[0-9a-f]{64}", digest) or not name or name in hashes:
            raise ValueError(f"{label} line {number} is malformed or repeated")
        hashes[name] = digest
    return hashes


def compare(expected, actual, label):
    if expected != actual:
        differing = sorted(k for k in expected.keys() | actual.keys()
                           if expected.get(k) != actual.get(k))
        raise ValueError(f"{label} mismatch ({len(differing)}). First affected paths {differing[:5]}")


def below(hashes, prefix):
    return {k[len(prefix):]: v for k, v in hashes.items() if k.startswith(prefix)}


def check_archive(z, newest, oldest, reading):
    """Check the full embedded manifests before removing inherited paths.

    R95 holds R94 as a ZIP. Later releases use Earlier/Rn/ directories.
    R94 and its predecessors use Baseline/ to carry earlier work.
    """
    prefix = f"Inside-R{newest}/"
    hashes = {}
    for member in z.infolist():
        if member.is_dir():
            continue
        name = member.filename
        key = name.removeprefix(prefix)
        if (not name.startswith(prefix) or key in hashes or "\\" in key
                or any(part in ("", ".", "..") for part in key.split("/"))):
            raise ValueError(f"Unexpected or repeated archive member {name}")
        # Reading every member also checks its ZIP CRC, including earlier material.
        hashes[key] = sha256(z.read(member)).hexdigest()
    total = len(hashes)
    for n in range(newest, oldest - 1, -1):
        label = f"R{n}"
        expected = manifest(z.read(prefix+SUMS), label+" archive manifest")
        compare(expected, {k:v for k,v in hashes.items() if k != SUMS}, label+" archive")
        inherited = f"Earlier/R{n-1}/" if n >= 95 else "Baseline/"
        own = {k:v for k,v in hashes.items() if not k.startswith(inherited)}
        study = below(reading, label+"/")
        missing = sorted(own.keys() - study.keys())
        if missing:
            raise ValueError(f"{label} reading copy lacks {missing[:5]}")
        # Guides can have rewritten relative links. Check original sources both
        # ways, including verifier scripts and dependency copies in each study.
        compare(sources(own), sources(study), label+" Lean and Python files")
        if n == 95:
            nested = z.read(prefix+"History/R94.zip")
            if (sha256(nested).hexdigest() != R94_SHA256
                    or study.get("History/R94.zip") != R94_SHA256):
                raise ValueError("R94 archive digest differs from the pinned original")
            with ZipFile(BytesIO(nested)) as history:
                total += check_archive(history, 94, 78, reading)
        prefix += inherited
        hashes = below(hashes, inherited)
    return total


def sources(hashes):
    return {k:v for k,v in hashes.items() if k.endswith((".lean", ".py"))}


def verify():
    reading = inventory(ROOT)
    compare(manifest((ROOT/SUMS).read_bytes(), SUMS), reading, "Reading edition")
    # This separate supplement has its own reading manifest outside R101.
    follow = below(reading, "After-R78/")
    compare(manifest((ROOT/"After-R78"/SUMS).read_bytes(), "After-R78"),
            {k:v for k,v in follow.items() if k != SUMS}, "After-R78")

    archive = ROOT.parent/f"Bounded-Observer-R{LATEST}.zip"
    sidecar = archive.with_suffix(".zip.sha256").read_text(encoding="utf-8-sig").split()
    raw = archive.read_bytes()
    if not sidecar or sidecar[0] != sha256(raw).hexdigest():
        raise ValueError(f"{archive.name} SHA-256 disagrees with its sidecar")
    with ZipFile(BytesIO(raw)) as z:
        members = check_archive(z, LATEST, 95, reading)
    numbered = sum(len(sources(below(reading, f"R{n}/"))) for n in range(78, LATEST+1))
    print(f"R78–R{LATEST}. Verified {len(reading)} reading files, the archive sidecar, "
          f"the pinned R94 ZIP and {members} archive members across both ZIPs.")
    print(f"Matched {numbered} Lean and Python files in {LATEST-77} numbered studies. "
          f"Checked {len(follow)-1} additional files against the After-R78 manifest.")


if __name__ == "__main__":
    parser = ArgumentParser(description=__doc__)
    parser.add_argument("--portable", action="store_true", help="Offline checks only (the default)")
    parser.parse_args()
    try:
        verify()
    except (OSError, ValueError, KeyError, BadZipFile) as error:
        raise SystemExit(f"Edition verification failed. {error}") from None
