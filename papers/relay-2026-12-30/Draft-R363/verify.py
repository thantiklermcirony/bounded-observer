"""Check the R363 draft. Run only on sources you trust."""
from pathlib import Path
from hashlib import sha256
import argparse
import json
import os
import re
import subprocess
import sys

root=Path(__file__).resolve().parent


def run(args,report,cwd=root):
    env=dict(os.environ,PYTHONUTF8="1",PYTHONDONTWRITEBYTECODE="1")
    p=subprocess.run(args,cwd=cwd,env=env,capture_output=True,encoding="utf8")
    if p.returncode or p.stdout.strip()!=(root/report).read_text("utf8").strip() or p.stderr.strip():
        raise RuntimeError(report+" mismatch\n"+p.stdout[-1500:]+"\n"+p.stderr[-1000:])
    print(report,"reproduced")


if __name__=="__main__":
    if not __debug__:
        raise RuntimeError("Enable Python assertions.")
    cli=argparse.ArgumentParser()
    cli.add_argument("--lean",type=Path)
    cli.add_argument("--numeric",action="store_true")
    cli.add_argument("--portable",action="store_true",help="default checks")
    args=cli.parse_args()
    manifest=(root/"SHA256SUMS.txt").read_text("utf8").splitlines()
    files={l[66:]:l[:64] for l in manifest}
    assert len(files)==len(manifest)
    assert set(files)=={p.name for p in root.iterdir() if p.name!="SHA256SUMS.txt"}
    for name,digest in files.items():
        p=root/name
        assert p.is_file() and sha256(p.read_bytes()).hexdigest()==digest,name
    print(len(files),"file digests matched.")
    for p in root.glob("*.md"):
        for dest in re.findall(r'\]\(([^)]+)\)',p.read_text("utf8")):
            if dest.startswith(("https://","#")):
                continue
            assert (root/dest.split("#")[0]).is_file(),dest
    for stem,n in [("Split",10),("LightBound",2)]:
        s=(root/(stem+".lean")).read_text("utf8")
        log=(root/(stem+"-log.txt")).read_text("utf8").splitlines()
        assert not re.search(r"\b(?:sorry|axiom|admit|unsafe)\b",s)
        decls=re.findall(r"^#print axioms (\w+)",s,re.MULTILINE)
        assert len(log)==len(decls)==len(set(decls))==n
        for decl,line in zip(decls,log):
            assert line.startswith("'"+stem+"363."+decl+"' depends on axioms: ")
            assert line.endswith(("[propext, Classical.choice]","[propext, Classical.choice, Quot.sound]"))
    print("12 Lean reports matched.")
    for key in ("signals","enumerate363")+(("price",) if args.numeric else ()):
        run([sys.executable,"-B",key+".py"],key+".txt")
    if args.lean:
        path=args.lean.resolve()
        assert (path/"lean-toolchain").read_text("utf8").strip()=="leanprover/lean4:v4.37.0-rc2"
        packages=json.loads((path/"lake-manifest.json").read_text("utf8"))["packages"]
        assert any(t["name"]=="mathlib" and t["rev"]=="6ab08a033f29692d52a38863426c26b85ddbd89e" for t in packages)
        for stem in ("Split","LightBound"):
            run(["lake","env","lean","-j4","-DwarningAsError=true",str(root/(stem+".lean"))],
                stem+"-log.txt",path)
    print("R363 checks complete. Numeric:",args.numeric,"Lean compiler:",bool(args.lean))
