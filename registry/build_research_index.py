"""Build an additive research index from two named collections, without running study code."""
from pathlib import Path
from hashlib import sha256
import argparse
import json
import re


def digest(p):
    return sha256(p.read_bytes()).hexdigest()


def read(p):
    return p.read_text(encoding="utf-8")


def study(folder, prefix, n):
    key = "R"+str(n)
    d = folder/("Draft-"+key)
    work = prefix+"/"+d.name
    receipt = folder/(key+"-replay.txt")
    overview = folder/("Where-we-stand-"+key+".md")
    log = read(receipt)
    m = re.search(r"(\d+) Lean reports matched",log)
    if m is None or "Numerical replay: True Lean compiler: True" not in log:
        raise ValueError(key+" missing successful receipt")
    manifest = d/"SHA256SUMS.txt"
    for row in read(manifest).splitlines():
        file = d/row[66:]
        if file.resolve().parent!=d.resolve() or digest(file)!=row[:64]:
            raise ValueError(key+" invalid checksum for "+file.name)
    verify = read(d/"verify.py")
    if "--lean" not in verify or "--numeric" not in verify:
        raise ValueError(key+" review options")
    checks = []
    for file in re.findall(r"(?m)^(\S+)\.txt reproduced$",log):
        if file.endswith("-log"):
            continue
        src = d/(file+".py")
        txt = d/(file+".txt")
        if not src.exists() or not txt.exists():
            raise ValueError(key+" missing transcript pair "+file)
        checks.append(dict(source=src.name,expected=txt.name,requires="--fixture" if n==472 and file=="fixture" else "--numeric"))
    formal = []
    for path in sorted(d.glob("*.lean")):
        report = path.with_name(path.stem+"-log.txt")
        declared = re.findall(r"(?m)^#print axioms ([^\s]+)",read(path))
        seen = re.findall(r"(?m)^'([^']+)' (?:depends on axioms|does not depend on any axioms)",read(report))
        if declared!=seen or not seen or "sorryAx" in read(report):
            raise ValueError(key+" declarations do not match "+path.name)
        formal.append(dict(source=path.name,axiom_report=report.name,targets=seen))
    if sum(len(row["targets"]) for row in formal)!=int(m[1]):
        raise ValueError(key+" formal count mismatch")
    covers = []
    for p in sorted(d.glob("*.md")):
        if p.name=="README.md":
            continue
        body = read(p)
        title = next((l[2:].strip() for l in body.splitlines() if l.startswith("# ")),p.stem)
        linked = sorted({x for x in re.findall(r"\]\(([^)#]+)",body) if "/" not in x and x.endswith((".lean",".py",".txt",".html")) and (d/x).is_file()})
        covers.append(dict(paper=p.name,title=title,linked_artifacts=linked))
    flags = ["--lean","PATH_TO_PREPARED_FORMAL"]
    if "--earlier" in verify:
        flags.extend(["--earlier","PATH_TO_RELAY_2026_12_29"])
    opts = []
    if "--fixture" in verify:
        opts.append(["--fixture","PATH_TO_PINNED_PYQUDA_WEAK_FIELD_LIME"])
    if "--compare" in verify:
        opts.append(["--compare"])
    if not overview.is_file():
        raise ValueError(key+" no overview")
    return dict(id=key, title=read(d/"README.md").splitlines()[0].lstrip("# ").strip(),
                overview=prefix+"/"+overview.name, guide=work+"/README.md",
                evidence_status="Local replay of selected mathematical components and calculations. See the individual papers for assumptions and physical status.",
                receipt=prefix+"/"+receipt.name,receipt_sha256=digest(receipt),
                working_directory=work, manifest_sha256=digest(manifest),
                verify_command=["python","-B","verify.py","--numeric"], add_for_compilation=flags,
                optional_flags=opts, papers=covers, formal=formal, calculations=checks,
                visualizations=sorted(p.name for p in d.glob("*.html")))


def main():
    parser=argparse.ArgumentParser()
    parser.add_argument("--older",type=Path,required=True)
    parser.add_argument("--newer",type=Path,required=True)
    parser.add_argument("--new-prefix",required=True)
    parser.add_argument("--through",type=int,required=True)
    parser.add_argument("--write",type=Path,required=True)
    opt=parser.parse_args()
    if not 452<=opt.through<=500:
        parser.error("expected R452 through R500")
    studies=[study(opt.older,"papers/relay-2026-12-30b",n) if n<=451 else
             study(opt.newer,opt.new_prefix,n) for n in range(412,opt.through+1)]
    data=dict(schema=1,coverage=["R412","R"+str(opt.through)],
        scope="Study index supplement to the selected claims register. Theorem counts refer to named axiom reports. A link alone does not establish formal coverage of the surrounding paper.",
        use="In a trusted copy keep the collections together. Commands are argument arrays, run in the indicated study folder. Run from a disposable copy. Use the named receipt and guide for dependencies and pins. Source, expected, paper, axiom_report, linked_artifacts and visualization filenames are local to the study working directory. The guide maps arguments to calculations. For R483 through R500, --compare also requires --lean and the comparison tools. Other paths start at the collection root.",
        studies=studies)
    tmp=json.dumps(data,indent=2,ensure_ascii=False)+"\n"
    out=opt.write
    out.write_text(tmp,encoding="utf8",newline="\n")
    print(len(studies),"studies",sum(len(s["papers"]) for s in studies),"study Markdown documents",
          sum(len(m["targets"]) for s in studies for m in s["formal"]),"axiom reports",
          sum(len(s["calculations"]) for s in studies),"calculation transcripts")


if __name__=="__main__":
    main()
