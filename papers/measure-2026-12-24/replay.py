"""Restore the exact R57–R77 verifier context from the pinned archive."""
from pathlib import Path
from zipfile import ZipFile
from hashlib import sha256
import sys, subprocess, tempfile, os
ROOT = Path(__file__).resolve().parent
ARCHIVE = ROOT.parent / "Bounded-Observer-R77.zip"
DIGEST = "b9886952dca397aad95598b3d3b59aa38485a42150753b9adb33bcf2b7905821"

def directory(number):
    if number not in range(57,78):
        raise ValueError(number)
    if number<67:
        return "Inside-Scale/"+"Baseline/"*10+"Inside-Recoil/"+"Baseline/"*(67-number)
    return "Inside-Scale/"+"Baseline/"*(77-number)

def check():
    if sha256(ARCHIVE.read_bytes()).hexdigest()!=DIGEST:
        raise ValueError("Original archive digest mismatch")
    return ARCHIVE

def main():
    if not __debug__:
        raise RuntimeError("Enable assertions")
    name=sys.argv[1]
    path=Path(name)
    base=directory(int(path.parts[0].removeprefix('R')))
    target=base+Path(*path.parts[1:]).as_posix()
    with tempfile.TemporaryDirectory(prefix='r77-') as temp, ZipFile(check()) as z:
        if target not in z.namelist() or not target.endswith('/verify.py'):
            raise ValueError(name)
        # Only the selected study and its prerequisites belong in this replay.
        # Trim the ancestors so older studies still fit short working paths.
        for member in z.namelist():
            if not member.startswith(base):
                continue
            file=Path(temp)/member[len(base):]
            assert file.resolve().is_relative_to(Path(temp).resolve())
            file.parent.mkdir(parents=True,exist_ok=True)
            file.write_bytes(z.read(member))
        job=Path(temp)/target[len(base):]
        print("Running original",target,flush=True)
        subprocess.run([sys.executable,'-B',job.name,*sys.argv[2:]],cwd=job.parent,
            env=dict(os.environ,PYTHONDONTWRITEBYTECODE='1'),check=True)

if __name__=='__main__':
    main()
