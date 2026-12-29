"""Replay the R370 local research note. Use a trusted working tree and toolchain."""
import argparse
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parent
sources = {'Patterns':13,'Sidebands':14,'Sectors':7}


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
    for stem, count in sources.items():
        s = (root / (stem+".lean")).read_text("utf8")
        log = (root / (stem+"-log.txt")).read_text("utf8").splitlines()
        assert not re.search(r"\b(?:sorry|axiom|admit|unsafe)\b", s)
        decls = re.findall(r"^#print axioms (?:\w+\.)?(\w+)", s, re.MULTILINE)
        assert len(log) == len(decls) == len(set(decls)) == count
        assert set(decls)==set(re.findall(r"^theorem (\w+)", s, re.MULTILINE))
        for decl, line in zip(decls, log):
            prefix = stem + "370."
            suffix = ["depends on axioms: [propext, Classical.choice, Quot.sound]",
                      "depends on axioms: [propext, Quot.sound]", "depends on axioms: [propext]", "does not depend on any axioms"]
            assert line in ["'"+prefix+decl+"' "+why for why in suffix],line
    print(sum(sources.values()), "Lean reports matched.")


def compile_notes(path):
    assert (path / "lean-toolchain").read_text("utf8").strip() == "leanprover/lean4:v4.37.0-rc2"
    packages = json.loads((path / "lake-manifest.json").read_text("utf8"))["packages"]
    assert any(t["name"] == "mathlib" and t["rev"] == "6ab08a033f29692d52a38863426c26b85ddbd89e" for t in packages)
    modules = """Asking Balls Bets Capacity Currency Cut Diary Empty Everyday Islands Law Leaps Leftover
    Many OneLoop Outside Past Patterns Reconstruction Roads Shadow SignedSum Skeleton Stage Tensor Twist Water Web WhyComplex"""
    pinned = [path / "InsideKernel" / (name+".lean") for name in modules.split()]
    content = "".join(p.name+"\n"+p.read_text("utf8")+"\n" for p in pinned)
    assert sha256(content.encode()).hexdigest() == "8f3390e6e29ebcc2488b45017638c8ae87f10970234bec9ff04373ca58ee551a"
    print("Kernel sources, Lean toolchain and Mathlib pin matched.")
    cmd = ["lake", "env", sys.executable, "-c", "import os;print(os.environ['LEAN_PATH'])"]
    libs = subprocess.check_output(cmd, cwd=path, encoding="utf8").strip()
    with tempfile.TemporaryDirectory() as tmp:
        env = {"LEAN_PATH": tmp+os.pathsep+libs}
        for src in [root/(stem+".lean") for stem in sources]:
            stem=src.stem
            args = ["lean", "-j4", "-DwarningAsError=true", "-R", str(src.parent),
                    "-o", str(Path(tmp)/(stem+".olean")), str(src)]
            run(args, src.with_name(stem+"-log.txt"), path, env)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    parser = argparse.ArgumentParser()
    parser.add_argument("--lean", type=Path)
    parser.add_argument("--numeric", action="store_true", help="also run NumPy and SciPy tests")
    args = parser.parse_args()
    audit()
    checks = ["histories","support"]
    if args.numeric:
        checks.extend(["third","inverse","record"])
    for key in checks:
        run([sys.executable, "-B", key+".py"], key+".txt")
    if args.lean:
        compile_notes(args.lean.resolve())
    print("R370 checks complete. NumPy:", args.numeric, "Lean compiler:", bool(args.lean))
