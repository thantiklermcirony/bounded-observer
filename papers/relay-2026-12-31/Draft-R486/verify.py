"""Replay the R486 local research note. Use a trusted working tree and toolchain."""
import argparse
from concurrent.futures import ThreadPoolExecutor
from hashlib import sha256
import json
import os
from pathlib import Path
import re
import subprocess
import sys
import tempfile

root = Path(__file__).resolve().parent
sources = {"Lift": 6, "Turn": 4, "Witness": 6, "Silent": 4}


def run(args, report, cwd=root, extra=None, announce=True):
    env = dict(os.environ, PYTHONUTF8="1", PYTHONDONTWRITEBYTECODE="1")
    env.update(OPENBLAS_NUM_THREADS="1",MKL_NUM_THREADS="1",OMP_NUM_THREADS="1")
    env.update(extra or {})
    p = subprocess.run(args, cwd=cwd, env=env, capture_output=True, encoding="utf8")
    expected = (root / report).read_text("utf8").strip()
    if p.returncode or p.stdout.strip() != expected or p.stderr.strip():
        raise RuntimeError(report + " mismatch\n" + p.stdout[-1500:] + "\n" + p.stderr[-1000:])
    if announce: print(Path(report).name, "reproduced")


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
    for stem, count in sources.items():
        s = (root / (stem+".lean")).read_text("utf8")
        log = (root / (stem+"-log.txt")).read_text("utf8").splitlines()
        assert not re.search(r"\b(?:sorry|axiom|admit|unsafe)\b", s)
        decls = re.findall(r"^#print axioms ([\w.]+)", s, re.MULTILINE)
        assert len(log) == len(decls) == len(set(decls)) == count
        assert {x.rsplit(".",1)[-1] for x in decls}==set(re.findall(r"^theorem ([\w.]+)", s, re.MULTILINE))
        for decl, line in zip(decls, log):
            prefix = ""
            suffix = ["depends on axioms: [propext, Classical.choice, Quot.sound]",
                      "depends on axioms: [propext, Quot.sound]", "depends on axioms: [propext, Classical.choice]", "depends on axioms: [propext]", "depends on axioms: [Quot.sound]", "does not depend on any axioms"]
            assert line in ["'"+prefix+decl+"' "+why for why in suffix],line
    print(sum(sources.values()), "Lean reports matched.")


def compile_notes(path, comparison=False):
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
        def rebuild(stem):
            src = (root.parent/"Draft-R485" if stem=="Span" else root)/(stem+".lean")
            args = ["lean", "-j4", "-DwarningAsError=true", "-R", str(src.parent),
                    "-o", str(Path(tmp)/(stem+".olean")), str(src)]
            run(args, src.with_name(stem+"-log.txt"), path, env, False)
            return stem+"-log.txt"
        groups = [("Span","Turn","Witness"), ("Lift","Silent")]
        assert sorted([x for row in groups for x in row])==sorted([*sources,"Span"])
        with ThreadPoolExecutor(max_workers=3) as pool:
            for group in groups:
                for log in pool.map(rebuild,group):
                    print(log,"reproduced")
        if comparison:
            from compare import compare
            compare(path, Path(tmp), env)


if __name__ == "__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    parser = argparse.ArgumentParser()
    parser.add_argument("--lean", type=Path)
    parser.add_argument("--numeric", action="store_true", help="also run calculation tests")
    parser.add_argument("--compare", action="store_true", help="compare two kernel exports and include the negative control")
    args = parser.parse_args()
    if args.compare and not args.lean: parser.error("--compare requires --lean")
    audit()
    checks = []
    if args.numeric:
        checks.extend(["clock","energy","paths","rank","silent","single","witness"])
    for key in checks:
        run([sys.executable, "-B", key+".py"], key+".txt")
    if args.lean:
        compile_notes(args.lean.resolve(), args.compare)
    print("R486 checks complete. Numerical replay:", args.numeric, "Lean compiler:", bool(args.lean))
