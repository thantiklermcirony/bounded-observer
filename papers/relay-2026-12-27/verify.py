"""Check R237 through R251 from an unpacked collection with Python 3.12+."""
from hashlib import sha256
from pathlib import Path
import re
import subprocess
import sys
from zipfile import ZipFile

ROOT = Path(__file__).resolve().parent
MANIFEST = "COLLECTION-SHA256SUMS.txt"
RUNS = range(237, 252)


def require(condition, context):
    if not condition:
        raise ValueError(context)


def read(name):
    return (ROOT / name).read_text(encoding="utf-8")


def digest(data):
    return sha256(data).hexdigest()


def inventory():
    actual = {p.relative_to(ROOT).as_posix() for p in ROOT.rglob("*")
              if p.is_file() and "__pycache__" not in p.parts}
    hashed = set()
    for row in read(MANIFEST).splitlines():
        expected, name = row.split("  ", 1)
        path = ROOT / name
        require(name in actual and name not in hashed and ROOT in path.resolve().parents, name)
        require(digest(path.read_bytes()) == expected, name)
        hashed.add(name)
    require(actual == hashed | {MANIFEST} and MANIFEST not in hashed,
            f"Collection inventory mismatch: {actual ^ (hashed | {MANIFEST})}")
    for guide in ROOT.glob("*.md"):
        for url in re.findall(r"\]\(([^ )]+)\)", read(guide)):
            if not url.startswith(("https://", "#")):
                require(url.split("#", 1)[0] in actual, f"{guide.name} -> {url}")
    return hashed


def check_zip(stem):
    name = f"Bounded-Observer-{stem}.zip"
    archive = ROOT / name
    expected = f"{digest(archive.read_bytes())}  {name}"
    require(read(name + ".sha256").strip() == expected, name)
    with ZipFile(archive) as z:
        require(z.testzip() is None and len(set(z.namelist())) == len(z.namelist()), name)
    return archive, expected


def study(n, hashed):
    prefix = f"Inside-R{n}/"
    archive, header = check_zip(f"R{n}")
    files = {name for name in hashed if name.startswith(prefix)}
    with ZipFile(archive) as z:
        require(files == set(z.namelist()), archive.name)
        for member in files:
            require(z.read(member) == (ROOT / member).read_bytes(), member)
    log = read(f"R{n}-checks.txt").splitlines()
    require(log[0] == header and log[-1] == f"R{n} replay complete.", archive.name)
    reports = len(read(prefix + "Record-log.txt").splitlines())
    require(log[1].startswith(f"{len(files)-1} files matched. {reports} saved dependency reports."),
            f"R{n} saved totals")
    scripts = {Path(name).stem for name in files if name.endswith(".py") and name != prefix+"verify.py"}
    for stem in scripts | {"Record-log"}:
        require(prefix + stem + ".txt" in files and stem + ".txt matched." in log, stem)
    for width in (320, 390, 800, 1280):
        require(any(line.startswith(f"Browser {width} px.") and line.endswith("passed.")
                    for line in log), f"R{n} missing browser log for {width}")
    require(prefix + "index.html" in files and f"R{n}.md" in hashed, prefix)
    return len(files), reports, len(scripts)


def earlier_bundle(first, last, hashed, prefix=""):
    """Original review bundles retain their own outer introductions."""
    path, _ = check_zip(f"R{first}-R{last}")
    with ZipFile(path) as z:
        if prefix:
            manifest = prefix + "REVIEW-SHA256SUMS.txt"
            rows = z.read(manifest).decode("utf-8").splitlines()
            entries = set()
            for row in rows:
                expected, short = row.split("  ", 1)
                require(digest(z.read(prefix + short)) == expected, short)
                entries.add(prefix + short)
            require(entries | {manifest} == set(z.namelist()), path.name)
        for n in range(first, last + 1):
            names = {name for name in hashed if name.startswith(f"Inside-R{n}/")}
            names.update([f"Bounded-Observer-R{n}.zip", f"Bounded-Observer-R{n}.zip.sha256",
                          f"R{n}-checks.txt"])
            for name in names:
                require(z.read(prefix + name) == (ROOT / name).read_bytes(), prefix + name)


def main():
    require(__debug__, "Run with assertions enabled")
    hashed = inventory()
    totals = tuple(map(sum, zip(*(study(n, hashed) for n in RUNS))))
    require(totals == (401, 343, 98), f"Unexpected totals {totals}")
    earlier_bundle(237, 244, hashed, "R237-R244/")
    earlier_bundle(245, 246, hashed)
    for n in RUNS:
        print(f"R{n} portable check", flush=True)
        subprocess.run([sys.executable, "-B", "-X", "utf8", "verify.py", "--portable"],
                       cwd=ROOT / f"Inside-R{n}", check=True)
    print(f"R237-R251 passed. {len(hashed)} files hashed. {totals[0]} study files matched.")
    print(f"{totals[1]} saved Lean reports, {totals[2]} calculation logs, "
          f"{len(RUNS)} portable checks. Full simulations and compilation are separate.")


if __name__ == "__main__":
    main()
