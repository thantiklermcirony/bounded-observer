#!/usr/bin/env python3
"""Audit the Lean libraries of the One Law: papers/one-law-2026-12-17/formal/ (InsideKernel) and
papers/from-inside-2026-12-17/formal/ (FromInside). The name of the library is read from its lakefile.toml.

  one_law_audit.py gen    <formal-dir>              write Audit.lean
  one_law_audit.py check  <formal-dir>              fail if Audit.lean does not list every theorem
  one_law_audit.py audit  <formal-dir> <build-log>  audit the output of `lake build` followed by
                                                    `lake env lean Audit.lean`

The build itself must already have exited with status 0. `audit` then fails (exit status 1) unless
all of the following hold.

1. No Lean source that the library's root file reaches through its imports contains `sorry`, `admit`
   or `native_decide`, or declares an axiom.
2. The log has no line with an error, and no warning except the one known packaging advisory of Lake
   (a note that Mathlib is built for the module system, which concerns no proof) and the notes on style
   in STYLE: an old name for a lemma, a tactic or an argument that is not needed. They say nothing about
   whether a proof holds. They are counted and printed. Any other warning fails, `sorry` first of all.
3. Every theorem and lemma that these sources declare is reported in the log, and no report lists an
   axiom outside Lean's three standard ones.

`audit` also writes one-law-theorems.json beside the log: the list of checked theorem names, against
which registry/validate_claims.py holds the claims that cite this library.
"""
import json
import pathlib
import re
import sys

ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
ADVISORY = "which is designed for use with the module system"
STYLE = {
    "an old name for a lemma": re.compile(r"has been deprecated"),
    "an unused argument or variable": re.compile(r"This simp argument is unused|automatically included section variable\(s\) unused|is not explicitly referenced"),
    "a shorter way to write a tactic": re.compile(r"Used `tac1 <;> tac2` where|Unused tactic linter:|Try this:"),
}
DECL = re.compile(r"^\s*(?:@\[[^\]]*\]\s*)?(?:(?:protected|noncomputable|scoped|local)\s+)*(?:theorem|lemma)\s+([^\s:({\[]+)")
PRIVATE = re.compile(r"^\s*(?:@\[[^\]]*\]\s*)?(?:\w+\s+)*private\s+(?:\w+\s+)*(?:theorem|lemma)\s")
NAMESPACE = re.compile(r"^\s*(?:noncomputable\s+)?namespace\s+(\S+)")
END = re.compile(r"^\s*end\s+(\S+)")
NAME = re.compile(r'^name\s*=\s*"(\w+)"', re.M)


def root_module(formal: pathlib.Path) -> str:
    """The name of the library, which is also the name of its root file."""
    return NAME.search((formal / "lakefile.toml").read_text(encoding="utf-8")).group(1)


def sources(formal: pathlib.Path):
    """The files of the library that the root file reaches, the root first."""
    root = root_module(formal)
    imports = re.compile(r"^import\s+(" + root + r"(?:\.\S+)?)\s*$", re.M)
    todo, seen = [root], []
    while todo:
        module = todo.pop(0)
        if module in seen:
            continue
        seen.append(module)
        text = (formal / (module.replace(".", "/") + ".lean")).read_text(encoding="utf-8")
        todo += imports.findall(text)
    return [formal / (m.replace(".", "/") + ".lean") for m in seen]


def strip_comments(text: str) -> str:
    """Remove block comments (nested) and line comments, keeping line structure."""
    out, depth, i = [], 0, 0
    while i < len(text):
        two = text[i:i + 2]
        if two == "/-":
            depth += 1
            i += 2
        elif two == "-/" and depth:
            depth -= 1
            i += 2
        elif depth:
            out.append("\n" if text[i] == "\n" else " ")
            i += 1
        elif two == "--":
            while i < len(text) and text[i] != "\n":
                i += 1
        else:
            out.append(text[i])
            i += 1
    return "".join(out)


def declared_theorems(formal: pathlib.Path):
    """Full names of every theorem and lemma in the library that can be named from outside."""
    names = []
    for f in sources(formal):
        stack = []
        for line in strip_comments(f.read_text(encoding="utf-8")).splitlines():
            m = NAMESPACE.match(line)
            if m:
                stack.append(m.group(1))
                continue
            m = END.match(line)
            if m and stack and stack[-1] == m.group(1):
                stack.pop()
                continue
            if PRIVATE.match(line):
                continue
            m = DECL.match(line)
            if m:
                names.append(".".join(stack + [m.group(1)]))
    return names


def listed_theorems(formal: pathlib.Path):
    text = (formal / "Audit.lean").read_text(encoding="utf-8")
    return re.findall(r"^#print axioms\s+(\S+)\s*$", text, re.M)


def cmd_gen(formal: pathlib.Path) -> int:
    names = declared_theorems(formal)
    text = (f"import {root_module(formal)}\n\n"
            "/-! Lists the axioms behind every theorem. Run: `lake env lean Audit.lean`. Expected: only\n"
            "`propext`, `Classical.choice` and `Quot.sound`, the standard axioms of Lean and Mathlib. -/\n\n")
    (formal / "Audit.lean").write_text(text + "".join(f"#print axioms {n}\n" for n in names), encoding="utf-8")
    print(f"wrote Audit.lean with {len(names)} theorems")
    return 0


def cmd_check(formal: pathlib.Path) -> int:
    declared, listed = declared_theorems(formal), listed_theorems(formal)
    missing, extra = sorted(set(declared) - set(listed)), sorted(set(listed) - set(declared))
    if missing or extra or len(listed) != len(set(listed)):
        print(f"Audit.lean does not fit the library. Not listed: {missing[:5]}. Listed but not declared: {extra[:5]}.")
        return 1
    print(f"Audit.lean lists every theorem of the library ({len(listed)})")
    return 0


def cmd_audit(formal: pathlib.Path, log_path: pathlib.Path) -> int:
    log = log_path.read_text(encoding="utf-8", errors="replace").replace("\r\n", "\n")
    problems = []
    files = sources(formal)
    for f in files:
        code = strip_comments(f.read_text(encoding="utf-8"))
        for word in ("sorry", "admit", "native_decide"):
            if re.search(rf"\b{word}\b", code):
                problems.append(f"{f.name} contains `{word}`")
        if re.search(r"^\s*(?:private\s+|protected\s+)?axiom\s+\S+", code, re.M):
            problems.append(f"{f.name} declares an axiom")

    lines = log.splitlines()
    errors = [ln for ln in lines if re.search(r"(^\s*|: )error[:(]", ln)]
    if errors:
        problems.append(f"{len(errors)} error line(s), first: {errors[0][:200]}")
    warnings = [ln for ln in lines if re.search(r"(^\s*|: )warning[:(]", ln) and ADVISORY not in ln]
    style = {kind: [ln for ln in warnings if rx.search(ln) and "sorry" not in ln] for kind, rx in STYLE.items()}
    other = [ln for ln in warnings if not any(ln in found for found in style.values())]
    if other:
        problems.append(f"{len(other)} warning(s) that are not about style, first: {other[0][:200]}")

    reports = {}
    pattern = re.compile(
        r"'(\S+)'\s+(?:depends on axioms:\s*\[([^\]]*)\]|(does not depend on any axioms))")
    for name, axioms, none in pattern.findall(log):
        found = set() if none else {a.strip() for a in axioms.replace("\n", " ").split(",") if a.strip()}
        reports.setdefault(name, set()).update(found)
    wanted = declared_theorems(formal)
    missing = [n for n in wanted if n not in reports]
    if missing:
        problems.append(f"{len(missing)} of {len(wanted)} theorems have no report in the log, first: {missing[:5]}")
    outside = {n: sorted(reports[n] - ALLOWED_AXIOMS) for n in wanted if n in reports and reports[n] - ALLOWED_AXIOMS}
    if outside:
        problems.append(f"{len(outside)} theorem(s) rest on axioms outside the standard three, first: {next(iter(outside.items()))}")
    if cmd_check(formal) != 0:
        problems.append("Audit.lean does not list every theorem")

    checked = [n for n in wanted if n in reports and not (reports[n] - ALLOWED_AXIOMS)]
    used = sorted(set().union(*[reports[n] for n in checked])) if checked else []
    print(f"files read                    : {len(files)}")
    print(f"theorems declared             : {len(wanted)}")
    print(f"reports found in the log      : {len([n for n in wanted if n in reports])}")
    print(f"axioms used anywhere          : {used}")
    print(f"notes on style               : {sum(map(len, style.values()))}", {kind: len(found) for kind, found in style.items()})
    out = log_path.with_name("one-law-theorems.json" if root_module(formal) == "InsideKernel" else "from-inside-theorems.json")
    out.write_text(json.dumps({"checked": checked, "passed": not problems}, indent=1), encoding="utf-8")
    if problems:
        print("\nAUDIT FAILED")
        for p in problems:
            print(" -", p)
        return 1
    print("\nAUDIT PASSED")
    return 0


if __name__ == "__main__":
    args = sys.argv[1:]
    if len(args) == 2 and args[0] == "gen":
        sys.exit(cmd_gen(pathlib.Path(args[1])))
    if len(args) == 2 and args[0] == "check":
        sys.exit(cmd_check(pathlib.Path(args[1])))
    if len(args) == 3 and args[0] == "audit":
        sys.exit(cmd_audit(pathlib.Path(args[1]), pathlib.Path(args[2])))
    print(__doc__)
    sys.exit(2)
