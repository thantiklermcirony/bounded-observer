"""Check the R500 archive, reading edition, saved reports and study index."""
from pathlib import Path
from hashlib import sha256
import subprocess
import sys
import tempfile
import zipfile

root = Path(__file__).resolve().parents[1]
prefix = "papers/relay-2026-12-31"
folder = root / prefix
archive = root / "papers/Bounded-Observer-R452-R500-review.zip"
expected = "06796ecd51a20454ac8e537df0170f5c18371e4fec2e00cd17a7589379e2d667"
manifest = "R452-R500-SHA256SUMS.txt"


def check():
    if not __debug__:
        raise RuntimeError("Run with assertions enabled")
    assert sha256(archive.read_bytes()).hexdigest() == expected
    assert Path(str(archive)+".sha256").read_text("ascii").strip() == expected+"  "+archive.name
    with zipfile.ZipFile(archive) as bundle:
        names = set(bundle.namelist())
        assert len(names) == len(bundle.namelist()) == 1580
        def compare(read):
            rows = read(manifest).decode().splitlines()
            assert len(rows) == len(names)-1
            assert {row[66:] for row in rows} == names-{manifest}
            for row in rows:
                assert sha256(read(row[66:])).hexdigest() == row[:64], row
        compare(bundle.read)
        compare(lambda name: (folder/name).read_bytes())
        for name in names:
            if name.endswith((".md", "SHA256SUMS.txt")):
                continue
            assert bundle.read(name) == (folder/name).read_bytes(), name
    for n in range(452,501):
        log = (folder/f"R{n}-replay.txt").read_text("utf8")
        assert "Numerical replay: True Lean compiler: True" in log
        subprocess.run([sys.executable,"-B","verify.py"],cwd=folder/f"Draft-R{n}",check=True)
    with tempfile.TemporaryDirectory() as temp:
        target = Path(temp)/"index.json"
        subprocess.run([sys.executable,"-B","registry/build_research_index.py",
                        "--older","papers/relay-2026-12-30b","--newer",prefix,
                        "--new-prefix",prefix,"--through","500","--write",str(target)],
                       cwd=root,check=True)
        assert target.read_bytes() == (root/"registry/studies-R412-R500.json").read_bytes()
    print("R500 original archive, reading manifests, study index and 49 report sets matched.")


if __name__ == "__main__":
    check()
