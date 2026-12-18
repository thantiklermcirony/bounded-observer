#!/usr/bin/env python3
"""Build the Lean source directory and its ledger crosswalk. Python 3.10+, stdlib.

    python proofs/build_index.py                 # refresh generated files
    python proofs/build_index.py --check         # read only
    python proofs/build_index.py --check --verify-echo
    python proofs/build_index.py --check --verify-ida
    python proofs/build_index.py --find 'clock'
"""
import argparse
from collections import defaultdict
import hashlib
import html
import json
import os
from pathlib import Path
import re
import subprocess
import sys
from urllib.parse import quote

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
BLOB = "https://github.com/thantiklermcirony/bounded-observer/blob/main/"
STANDALONE = {
    "echo": ("proofs/echo/LinkEcho.lean",),
    "ida": ("proofs/ida/FollowUp.lean", "proofs/ida/IDAGain.lean", "proofs/ida/ReturnModel.lean"),
}
PIN = "leanprover/lean4:v4.37.0-rc2"
LIBS = [
    ("formal", "Composition and rescue windows", "formal", "lean",
     "The BoundedObserver library and RescueWindow share a build. The workflow audits axioms and replays both modules."),
    ("one-law", "The One Law", "papers/one-law-2026-12-17/formal", "one-law",
     "InsideKernel. The workflow checks its public declaration list, audits axioms and replays the library."),
    ("from-inside", "From inside", "papers/from-inside-2026-12-17/formal", "from-inside",
     "FromInside imports InsideKernel. Its workflow checks the public list, audits axioms and replays the library."),
    ("living-map", "Living map extractor", "papers/from-inside-2026-12-17/living-map", "",
     "An analysis command reads the compiled environment. It is outside the theorem audits."),
    ("echo", "Proposed link echo extension", "proofs/echo", "echo-proof",
     "A separate Lean Std model. The workflow checks the file and audits all its named results. Physical use remains open."),
    ("ida", "IDA decision and return models", "proofs/ida", "echo-proof",
     "Three independent Lean Std files cover two choices, a proposed return model and finite follow-up. The results depend on the stated assumptions. Benefit to people remains an empirical question."),
]
LIBRARIES = [dict(id=i,title=t,root=d,workflow=f".github/workflows/{w}.yml" if w else "",scope=s)
             for i,t,d,w,s in LIBS]
SKIP = {".git", ".lake", ".venv", "node_modules", "__pycache__", ".tox"}
DECL = re.compile(r"^\s*(?:@\[[^\]]*\]\s*)*(?P<mods>(?:(?:private|protected|noncomputable|scoped|local)\s+)*)"
                  r"(?P<kind>theorem|lemma)\s+(?P<name>[^\s:({\[]+)")
NAMESPACE = re.compile(r"^\s*(?:noncomputable\s+)?namespace\s+(\S+)")
END = re.compile(r"^\s*end\s+(\S+)")
IMPORT = re.compile(r"^\s*(?:(?:public|meta)\s+)*import\s+(\S+)")
PRINT = re.compile(r"^\s*#print\s+axioms\s+(\S+)")
TOKEN = re.compile(r'/-|-/|--|"(?:[^"\\]|\\.)*"')
BANNED = re.compile(r"\b(?:sorry|admit|native_decide|axiom)\b")
SPECIAL = {"MapAll": "Extract statements and dependency data from the compiled environment",
           "LinkEcho": "Endpoint overlaps and the number of active crossings",
           "Audit": "Axiom report for the public declarations"}
EXPLANATIONS = {
    "scale": "A constant factor passes through a finite sum.",
    "dot_symm": "The coordinate dot product is symmetric.",
    "factor": "Factor a two-record overlap into its two coordinate sums.",
    "one_link": "Only an active link between different labels contributes the squared overlap.",
    "product_law": "The return is the squared overlap raised to the number of active crossings.",
    "ensemble": "Average the return over finitely many switch configurations with arbitrary weights.",
    "diff_power": "Extract the linear factor from the difference of a power and its value at one.",
    "geometric_one": "A geometric sum at one equals the number of terms.",
    "difference_at_one": "Factor the ensemble difference exactly at one.",
    "mean_at_one": "The coefficient at one is the weighted active crossing count.",
    "independent_law": "Solve the recurrence for independently activated crossings.",
    "six_four_difference": "Compare the returns from six and four possible crossings under common loading.",
    "splitMass": "Relate the signed and absolute totals to the two nonnegative masses.",
    "gain_eq_min": "The best extra information is worth the smaller of the two opposing masses.",
    "gain_nonneg": "A free distinction can always be ignored.",
    "gain_absolute": "Twice the gain equals total absolute advantage less the absolute net advantage.",
    "exists_in_cons": "Separate a witness in a list into its first entry or the rest.",
    "gain_pos_iff": "Some strict preference for each option is necessary and sufficient for positive gain.",
    "gain_after_cost": "Both opposing masses must exceed the observation cost for a net gain.",
    "grouped_gain_pos_iff": "Opposing preferences must occur within at least one baseline group.",
    "best_fixed": "Taking the greater aggregate score finds the better constant rule.",
    "oracle_score": "A rule using the true sign achieves the best subgroup score.",
    "regret": "The lost score equals the sum of absolute advantages at wrong choices.",
    "policy_improves_iff": "A fitted rule wins when the gain covers mistakes and observation cost with room to spare.",
    "disagreement_le_error": "For a sign rule, the total absolute estimation error bounds regret.",
    "clear_previous": "Clear the denominators in the previous reading for positive rates.",
    "inversion_cleared": "Relate each component to the two readings without dividing by the rate gap.",
    "inversion": "Known positive ordered rates let two exact readings determine both components.",
    "forecast": "Compute the next quiet value from the current and previous readings.",
    "admissible": "Nonnegative components constrain the present to an interval set by the previous reading.",
    "elimination_cleared": "Remove the slow component from the effect equation without dividing by the rate gap.",
    "elimination": "For ordered rates the current value and quiet forecast fix the modelled effect.",
    "history_contrast": "At a matched present, the prior readings constrain the effect difference.",
    "unknown_rates": "With unknown rates, two positive decompositions predict different quiet futures.",
    "equal_rates": "At equal rates, identical readings and forecasts can hide opposite effects.",
    "two_rows": "Reproduce both invented numerical examples in exact rational arithmetic.",
}


def need(ok, message):
    if not ok:
        raise ValueError(message)


def files():
    for root, dirs, names in os.walk(ROOT):
        dirs[:] = [d for d in dirs if d not in SKIP]
        for name in names:
            if name.endswith(".lean"):
                yield (Path(root)/name).relative_to(ROOT).as_posix()


def clean(s):
    """Plain, short navigation text. Formal meaning stays in the linked source."""
    s = re.sub(r"\s+", " ", s.strip().strip("#").strip()).replace("**", "").replace("`", "")
    return s if len(s)<=230 else s[:227].rsplit(" ",1)[0]+"…"


def masked(text):
    """Preserve line numbers, remove strings and nested comments, retain doc text."""
    parts, docs, headings = [], {}, []
    depth = pos = 0
    while True:
        hit = TOKEN.search(text,pos) if not depth else re.compile(r"/-|-/" ).search(text,pos)
        if hit is None:
            need(depth==0, "Unterminated Lean comment")
            parts.append(text[pos:])
            break
        start, stop = hit.span()
        token = hit[0]
        if not depth:
            parts.append(text[pos:start])
        if token == "/-":
            if depth == 0:
                origin = start
            depth += 1
        elif depth:
            depth -= 1
            if depth == 0:
                start = origin
                body = text[start+3:stop-2].strip()
                if text.startswith("/--",start):
                    docs[text.count("\n",0,stop)+1] = clean(body)
                elif text.startswith("/-!",start) and body.startswith("#"):
                    headings.append(clean(body.splitlines()[0]))
        elif token == "--":
            stop = text.find("\n",stop)
            if stop < 0:
                stop = len(text)
        if not depth:
            parts.append(re.sub(r"[^\n]", " ", text[start:stop]))
        pos = stop
    return "".join(parts), docs, headings


def scan(path, lib):
    module = path[len(lib["root"])+1:-5].replace("/",".")
    ident = lib["id"]
    raw = (ROOT/path).read_text(encoding="utf-8")
    text, docs, heads = masked(raw)
    stack, imports, results, reports = [], [], [], []
    title = SPECIAL.get(module,heads[0] if heads else module)
    if module.endswith(".Audit"):
        title = SPECIAL["Audit"]
    role = ("audit" if module.endswith("Audit") else "extractor" if module=="MapAll"
            else "entry" if module in {"BoundedObserver","FromInside","InsideKernel"}
            else "tactic" if module.endswith(".Tactics") else "proof")
    pending = ""
    for n,line in enumerate(text.splitlines(),1):
        if n in docs:
            pending = docs[n]
        if not line.strip():
            continue
        if m:=IMPORT.match(line):
            imports.append(m[1])
        if m:=NAMESPACE.match(line):
            stack.append(m[1])
        elif (m:=END.match(line)) and stack and stack[-1]==m[1]:
            stack.pop()
        elif m:=PRINT.match(line):
            name = m[1]
            reports.append(".".join(stack+[name]) if "." not in name else name)
        elif m:=DECL.match(line):
            name = ".".join(stack+[m["name"]])
            short = name.rsplit(".",1)[-1]
            summary = EXPLANATIONS.get(short,pending) if ident in STANDALONE else pending
            results.append(dict(name=name,short=short,kind=m["kind"],private="private" in m["mods"],
                                library=ident,module=module,path=path,line=n,
                                url=BLOB+quote(path)+"#L"+str(n),summary=summary,claims=[]))
        if not line.lstrip().startswith(("@[","include ","omit ","set_option ","open ")):
            pending = ""
    if ident in STANDALONE:
        need(imports==["Std"],f"{path} must import only Std.")
        need(not BANNED.search(text),f"{path} contains a disallowed proof command.")
    source = dict(path=path,library=ident,module=module,role=role,title=title,imports=imports,
                  sha256=hashlib.sha256(raw.encode()).hexdigest(),lines=len(raw.splitlines()),
                  theorems=len(results),url=BLOB+quote(path))
    return source,results,reports


def build():
    sources, results, reports = [], [], defaultdict(list)
    paths = sorted(files())
    for path in paths:
        options = [l for l in LIBRARIES if path.startswith(l["root"]+"/")]
        need(len(options)==1, "Assign the new source to exactly one library in LIBS: "+path)
    for lib in LIBRARIES:
        ident = lib["id"]
        if lib["workflow"]:
            need((ROOT/lib["workflow"]).is_file(), "Missing workflow "+lib["workflow"])
        for path in paths:
            if path.startswith(lib["root"]+"/"):
                f,rows,printed = scan(path,lib)
                sources.append(f)
                results.extend(rows)
                reports[ident].extend(printed)
    lookup = {r["name"]:r for r in results}
    need(len(lookup)==len(results),"Duplicate declaration names require source disambiguation.")
    for ident, expected in STANDALONE.items():
        actual = tuple(f["path"] for f in sources if f["library"]==ident)
        need(actual==expected,f"Expected standalone files {expected}, found {actual}")
    for ident in ("formal","one-law","from-inside","ida"):
        actual = {r["name"] for r in results if r["library"]==ident and not r["private"]}
        target = set(reports[ident])
        need(actual==target and len(target)==len(reports[ident]),
             f"{ident} axiom list differs. Missing {sorted(actual-target)[:6]}, extra {sorted(target-actual)[:6]}")
    ledger = json.loads((ROOT/"registry/claims.json").read_text(encoding="utf-8"))
    claims = []
    for item in ledger["claims"]:
        if not item.get("lean"):
            continue
        claims.append({k:item[k] for k in ("id","title","mark","proof","lean","gap") if k in item})
        for name in item["lean"]:
            need(name in lookup and not lookup[name]["private"], "Unresolved ledger name: "+name)
            lookup[name]["claims"].append(item["id"])
    return dict(schema=1, libraries=LIBRARIES,files=sources,theorems=results,claims=claims,
                ledger_total=len(ledger["claims"]),
                digest="SHA-256 of UTF-8 source with CRLF and CR normalized to LF",
                scope="Named theorem and lemma declarations. Private helpers use their source spelling.")


def esc(s):
    return re.sub(r"([\\|_\[\]*~])",lambda m: chr(92)+m[0],html.escape(s,quote=False))


def anchor(s):
    return re.sub("[^a-z0-9-]","",s.lower())


def loc(t,short=False):
    label = t["short" if short else "name"]
    return f"[`{label}`](../{t['path']}#L{t['line']})"


def nav(l):
    return l["id"]+".md"


def landing(d):
    rows, names = d["theorems"], {t["name"]:t for t in d["theorems"]}
    private = sum(t["private"] for t in rows)
    covered = sum(bool(t["claims"]) for t in rows)
    lines = ["# Lean proof directory","",
        f"**{len(d['files'])} source files · {len(rows)-private:,} public theorems and lemmas · {private} private helpers**","",
        "Find a precise statement, see which programme claims cite it, and identify the workflow that checks it. "
        "Every declaration link opens its first line. Read the premises in the source before using the result.","",
        "[Verification receipts](receipts.md) · [Claims and their theorems](claims.md) · [Machine-readable directory](index.json) · "
        "[Link echo model](echo/README.md) · [IDA models](ida/README.md) · [Corrections](../papers/from-inside-2026-12-17/CORRECTIONS.md)","",
        "## Choose a question","",
        "| Question | Open the declaration |","| --- | --- |"]
    for q,name in [
        ("When does a composition law have an additive coordinate?", "BoundedObserver.Conditions.lawful"),
        ("What assumptions fix passage time in the rescue model?", "RescueWindow.normal_form_passage_time"),
        ("How does the One Law constrain a web of records?", "InsideKernel.Reconstruction.one_law_everywhere"),
        ("When does disturbance give the distance between notes?", "InsideKernel.AnyShape.how_far_you_are"),
        ("What does a single transition matrix reveal about time reversal?", "InsideKernel.Arrow.the_arrow_shows_in_one_question"),
        ("When does a messenger count paths between two places?", "InsideKernel.FromAfar.the_pull_counts_the_ways"),
        ("What is equivalent to the gravity equation here?", "InsideKernel.FromTheLaw.gravity_in_a_lawful_web"),
        ("Can the gravity agreement also fail within the law?", "InsideKernel.FromTheLaw.the_law_does_not_decide"),
        ("Which extra premise lets us count links?", "InsideKernel.FromTheLaw.counting_links"),
        ("In the proposed model, how do record swaps change the overlap?", "LinkEcho.product_law"),
        ("When can an extra observation improve a decision?", "IDAGain.grouped_gain_pos_iff"),
        ("What does the two-rate model predict about the effect of an action?", "ReturnModel.elimination"),
        ("How far apart can two groups be after incomplete follow-up?", "IDAFollowUp.sharp_difference_bounds"),
        ("Can finite follow-up establish that an advantage lasts indefinitely?", "IDAFollowUp.finite_follow_up_cannot_decide")]:
        lines.append(f"| {q} | {loc(names[name],True)} |")
    lines += ["","## Source libraries","","| Directory | Files | Public | Private | Check |",
              "| --- | ---: | ---: | ---: | --- |"]
    for lib in LIBRARIES:
        ident = lib["id"]
        subset = [r for r in rows if r["library"]==ident]
        nf = sum(f["library"]==ident for f in d["files"])
        priv = sum(r["private"] for r in subset)
        job = f"[Workflow](../{lib['workflow']})" if lib["workflow"] else "Analysis only"
        lines.append(f"| [{lib['title']}]({nav(lib)}) | {nf} | {len(subset)-priv} | {priv} | {job} |")
    lines += ["",f"The [programme ledger](../docs/claims.md) has {d['ledger_total']} claims. Of these, {len(d['claims'])} refer explicitly "
              f"to {covered} distinct declarations. [The crosswalk](claims.md) retains the difference between full and partial coverage. "
              "Uncited lemmas can still support a cited result. Link echo and IDA have separate checks outside the ledger.",
              "","## Find a name or topic","","Search by a name fragment, module, claim identifier or words from a source comment. "
              "These commands run from the repository root with Python 3.10 or later and no extra packages.","",
              "```sh","python proofs/build_index.py --find gravity",
              "python proofs/build_index.py --find inside-far",
              "python proofs/build_index.py --find IDAFollowUp",
              "python proofs/build_index.py --check","```","",
              "Use `python proofs/build_index.py` to regenerate this directory after a source change. "
              "The read-only check compares the generated Markdown and JSON, resolves ledger references and checks public names against "
              "the existing print lists. To also compile the standalone [link echo](echo/README.md) and [IDA](ida/README.md) "
              "models using the pinned Lean toolchain, run `python proofs/build_index.py --check --verify-echo --verify-ida`.","",
              "## Reading the index","",
              "Each entry in `theorems` links by `path` and `library` to `files` and `libraries`. "
              "Join `theorems[].claims` to `claims[].id`. File hashes use UTF-8 with line endings normalized to LF. "
              "The URLs follow the main branch. For exact historical work use the source path, line and hash with the checkout under review.","",
              "This is a source inventory of explicit named `theorem` and `lemma` declarations. It includes Lean entry modules, "
              "audit scripts and the map extractor, even when they declare no theorems. It excludes build caches and vendored dependencies. "
              "The scanner follows the source conventions in this checkout. Compiler-generated declarations and individual proof steps are outside its scope. "
              "The [living map](../papers/from-inside-2026-12-17/living-map/README.md) is a separate, earlier dependency snapshot.","",
              "Descriptions help locate results. A linked statement gives the exact hypotheses, and its workflow records the checks to run. "
              "A successful Lean check establishes a formal implication. A physical application still needs its own evidence.",""]
    return "\n".join(lines)


def page(d,lib):
    files = [f for f in d["files"] if f["library"]==lib["id"]]
    items = defaultdict(list)
    for r in d["theorems"]:
        items[r["path"]].append(r)
    src = lib["root"]
    top = ["# "+lib["title"],"", "[Proof directory](README.md) · [Claim crosswalk](claims.md) · "
           f"[Source folder](../{src}/)" + (f" · [Workflow](../{lib['workflow']})" if lib["workflow"] else ""),
           "",lib["scope"],""]
    if lib["id"]=="formal":
        top.extend(["[BoundedObserver guide](../formal/BoundedObserver/README.md) · [RescueWindow scope](../formal/README.md)",""])
    if lib["id"]=="one-law":
        top.extend(["[Paper](../papers/one-law-2026-12-17/THE_ONE_LAW.md) · [Subsequent corrections](../papers/from-inside-2026-12-17/CORRECTIONS.md)",""])
    if lib["id"]=="from-inside":
        top.extend(["[The forest](../papers/from-inside-2026-12-17/THE_FOREST.md) · [Open questions](../papers/from-inside-2026-12-17/WHAT_IS_LEFT.md)",""])
    if lib["id"] in STANDALONE:
        top.extend([f"[Model, assumptions and replay instructions]({lib['id']}/README.md)",""])
    top += ["| Module | Purpose | Named results |","| --- | --- | ---: |"]
    body = []
    for f in files:
        path,module = f["path"],f["module"]
        top.append(f"| [{module}](#{anchor(module)}) | {esc(f['title'])} | {f['theorems']} |")
        body += ["","## "+module,"",f"[Open `{path}`](../{path}) · {f['lines']:,} lines",""]
        if not items[path]:
            body.append("This source has no named theorem or lemma declarations.")
            continue
        body += ["| Declaration | "+("Guide" if lib["id"] in STANDALONE else "Source comment excerpt")+" | Ledger |",
                 "| --- | --- | --- |"]
        for t in items[path]:
            cited = " · ".join(f"[{cid}](claims.md#{cid})" for cid in t["claims"])
            kind = "Private " if t["private"] else ""
            body.append(f"| {kind}{loc(t)} | {esc(t['summary']) or '—'} | {cited or '—'} |")
    return "\n".join(top+body+[""])


def crosswalk(d):
    lookup = {t["name"]:t for t in d["theorems"]}
    covered = d["claims"]
    whole = sum(c["proof"]=="machine" for c in covered)
    lines = ["# Claims and the declarations they cite","",
             "[Proof directory](README.md) · [Complete claims ledger](../docs/claims.md) · [Authoritative data](../registry/claims.json)","",
             f"Among the {len(covered)} claims with Lean references, {whole} have full formal coverage and "
             f"{len(covered)-whole} have partial coverage according to the ledger. "
             "The partial rows retain the stated limit. The ledger gives the complete claim and its loss condition.",""]
    for c in covered:
        full = c["proof"]=="machine"
        lines.extend(["## "+c["id"],"",f"**{esc(c['title'])}** · [{c['mark']}] · "+("Full" if full else "Partial"),""])
        if c.get("gap"):
            lines.extend([esc(c["gap"]),""])
        lines.extend("- "+loc(lookup[name]) for name in c["lean"])
        lines.append("")
    return "\n".join(lines)


def verify_standalone(d, libraries):
    """Replay each independent file with extra axiom reports in memory."""
    exe = os.environ.get("LEAN_BIN","lean")
    env = {**os.environ,"ELAN_TOOLCHAIN":PIN}
    def run(args,src=None):
        out = subprocess.run([exe]+args,cwd=ROOT,env=env,input=src,encoding="utf-8",
                             stdout=subprocess.PIPE,stderr=subprocess.STDOUT,timeout=300)
        need(out.returncode==0,out.stdout)
        return out.stdout
    version = run(["--version"])
    need("version "+PIN.split(":v")[1]+"," in version,"Unexpected Lean version: "+version)
    print(version.strip())
    for library in libraries:
        for path in STANDALONE[library]:
            expected = {r["name"]:r["private"] for r in d["theorems"] if r["path"]==path}
            src = (ROOT/path).read_text(encoding="utf-8")+"\n"
            src += "".join("#print axioms "+name+"\n" for name in sorted(expected))
            log = run(["-DwarningAsError=true","--stdin"],src)
            check_axioms(path, expected, log)


def check_axioms(path, expected, log):
    """Match private Lean names from stdin back to the same file's source names."""
    found = set()
    for name,listed in re.findall(r"'([^'\s]+)' (?:depends on axioms: \[([^\]]*)\]|does not depend on any axioms)",log):
        private = re.fullmatch(r"_private\._stdin\.\d+\.(.+)", name)
        if private:
            name = private[1]
        need(expected.get(name) == bool(private), f"{path} unexpected axiom report or visibility for {name}")
        unknown = {a.strip() for a in listed.split(",") if a.strip()} - {"propext","Classical.choice","Quot.sound"}
        need(not unknown,f"Unexpected axioms for {name}: {sorted(unknown)}")
        found.add(name)
    need(bool(expected) and found==set(expected),f"{path} axiom report mismatch: {sorted(found ^ set(expected))}")
    print(f"Verified {path} ({len(found)} declarations, {sum(expected.values())} private) with standard axioms.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true",help="Compare with disk and write nothing.")
    parser.add_argument("--find",metavar="TEXT",help="Search source names, topics and claim IDs without writing.")
    parser.add_argument("--verify-echo",action="store_true",help="Run the pinned Lean toolchain on the echo model.")
    parser.add_argument("--verify-ida",action="store_true",help="Run the pinned Lean toolchain on all three IDA files.")
    args = parser.parse_args()
    verify = [key for key in STANDALONE if getattr(args,"verify_"+key)]
    if args.find is not None and (args.check or verify):
        parser.error("Run --find separately from validation.")
    d = build()
    if args.find is not None:
        key = args.find.casefold()
        files_by_path = {f["path"]:f for f in d["files"]}
        labels = {c["id"]:c["title"] for c in d["claims"]}
        hits = 0
        for r in d["theorems"]:
            text = " ".join([r["name"],r["path"],r["summary"],files_by_path[r["path"]]["title"],
                             *r["claims"],*(labels[c] for c in r["claims"])])
            if key in text.casefold():
                print(f"{r['name']}  {r['path']}#L{r['line']}  {' '.join(r['claims'])}")
                hits += 1
        print(f"{hits} matches")
        return 0
    out = {"index.json":json.dumps(d,ensure_ascii=False,indent=2)+"\n",
           "README.md":landing(d),"claims.md":crosswalk(d)}
    out.update({nav(l):page(d,l) for l in LIBRARIES})
    stale = []
    for filename,text in out.items():
        path = HERE/filename
        if args.check or verify:
            if not path.is_file() or path.read_text(encoding="utf-8")!=text:
                stale.append(filename)
        else:
            path.write_text(text,encoding="utf-8",newline="\n")
    need(not stale,"Stale directory: "+", ".join(stale)+". Run python proofs/build_index.py")
    print(f"{len(d['files'])} Lean files, {len(d['theorems'])} named declarations, {len(d['claims'])} linked claims.")
    if verify:
        verify_standalone(d,verify)
    return 0


if __name__=="__main__":
    try:
        sys.exit(main())
    except (ValueError,OSError,subprocess.TimeoutExpired) as exc:
        sys.exit(str(exc))
