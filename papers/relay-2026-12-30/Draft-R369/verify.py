"""Replay the R369 local research note. Use a trusted working tree and toolchain."""
from hashlib import sha256
import os
from pathlib import Path
import re
import subprocess
import sys

root = Path(__file__).resolve().parent



def run(args, report, cwd=root, extra=None):
    env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
    env.update(OPENBLAS_NUM_THREADS="1",MKL_NUM_THREADS="1",OMP_NUM_THREADS="1")
    env.update(extra or {})
    p = subprocess.run(args, cwd=cwd, env=env, capture_output=True, encoding="utf8")
    expected = (root / report).read_text("utf8").strip()
    if p.returncode or p.stdout.strip() != expected or p.stderr.strip():
        raise RuntimeError(report + " mismatch\n" + p.stdout[-1500:] + "\n" + p.stderr[-1000:])
    print(Path(report).name, "reproduced")


def audit():
    manifest = (root / "SHA256SUMS.txt").read_text("utf8").splitlines()
    files = {l[66:]: l[:64] for l in manifest}
    assert len(files) == len(manifest)
    assert set(files) == {p.name for p in root.iterdir() if p.name not in {"SHA256SUMS.txt","__pycache__"}}
    for name, digest in files.items():
        p = root / name
        assert p.is_file() and sha256(p.read_bytes()).hexdigest() == digest, name
    print(len(files), "file digests matched.")
    for p in root.glob("*.md"):
        for dest in re.findall(r'\]\(([^)]+)\)', p.read_text("utf8")):
            if dest.startswith(("https://", "#")):
                continue
            assert (root / dest.split("#")[0]).is_file(), dest
    for name,h in {"control":"4203e019ebc1f242ee2b584f3f20c2fb3b7700d7de01e8a5547e79d6f9157397",
                   "readback":"8b10f5749b374c34c8655bba1770a834a0164cf05dda68da105732f2e2175143",
                   "timing":"06de472c59ffe17fa6b0b08b7c8ca548fcb92a9ee914a6aea34b149a6abfacce"}.items():
        assert sha256((root.parent/'Draft-R367'/(name+'.py')).read_bytes()).hexdigest()==h

    assert sha256((root.parent/'Draft-R368/axis.py').read_bytes()).hexdigest()=="e7e4bc267875d5458033c99ac7197123e65356ccc6d86efd6d6b880eba5344d4"
    print("R367 and R368 numerical dependencies matched.")

if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    audit()
    for key in ["echo","mask","sync"]:
        run([sys.executable, "-B", key+".py"],key+".txt")
    print("R369 numerical checks complete.")
