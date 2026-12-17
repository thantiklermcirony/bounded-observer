#!/usr/bin/env python3
"""Validate registry/claims.json and write docs/claims.md from it.

  python registry/validate_claims.py                  validate, and rewrite docs/claims.md
  python registry/validate_claims.py --check          validate, and fail if docs/claims.md is stale
  python registry/validate_claims.py --checked FILE   also require every Lean name to be in FILE,
                                                      the list of theorems the Lean audit passed
  python registry/validate_claims.py --checked-one-law FILE
                                                      the same for the names of the One Law library,
                                                      from its workflow
  python registry/validate_claims.py --checked-from-inside FILE
                                                      the same for the second library, From inside

The ledger passes when every claim carries what its mark requires:

  [P]  how it is proved: "machine" (every part is a Lean theorem), "machine-part" (some of it is,
       and "gap" says what is not) or "paper" (with where the proof is). Lean names must exist in
       formal/, or, if they begin with InsideKernel., in the library of The One Law or of From inside.
  [D]  what check it is waiting for.
  [H]  a test, a way to lose, and its present state.
  [F]  the result, the date, and where the record is kept.

and when every Lean name and every repository path it cites exists.
"""
import argparse
import importlib.util
import json
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
LEDGER = ROOT / "registry" / "claims.json"
PAGE = ROOT / "docs" / "claims.md"
ONE_LAW = ROOT / "papers" / "one-law-2026-12-17" / "formal"
FROM_INSIDE = ROOT / "papers" / "from-inside-2026-12-17" / "formal"
MARKS = {"P": "Proved", "D": "Derived, awaiting a check", "H": "Open bet", "F": "Falsified extension"}
REQUIRED = {
    "P": ["proof"],
    "D": ["awaits"],
    "H": ["test", "lose", "state"],
    "F": ["result", "date", "receipt"],
}
PROOFS = {"machine", "machine-part", "paper"}


def lean_names():
    """The theorems declared in each of the three libraries (read from the sources): {folder: names}."""
    spec = importlib.util.spec_from_file_location(
        "lean_audit", ROOT / ".github" / "scripts" / "lean_audit.py")
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    formal = ROOT / "formal"
    rescue = re.findall(r"^#print axioms\s+(\S+)\s*$",
                        (formal / "RescueWindow.lean").read_text(encoding="utf-8"), re.M)
    spec = importlib.util.spec_from_file_location(
        "one_law_audit", ROOT / ".github" / "scripts" / "one_law_audit.py")
    one_law = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(one_law)
    return {formal: set(mod.declared_theorems(formal)) | {"RescueWindow." + n for n in rescue},
            ONE_LAW: set(one_law.declared_theorems(ONE_LAW)), FROM_INSIDE: set(one_law.declared_theorems(FROM_INSIDE))}


def validate(data, checked=None, checked_one_law=None, checked_from_inside=None):
    problems = []
    known = lean_names()
    seen = set()
    for c in data.get("claims", []):
        cid = c.get("id", "?")
        if cid in seen:
            problems.append(f"{cid}: id used twice")
        seen.add(cid)
        mark = c.get("mark")
        if mark not in MARKS:
            problems.append(f"{cid}: mark {mark!r} is not one of P, D, H, F")
            continue
        for key in ["title", "statement", "source"] + REQUIRED[mark]:
            if not str(c.get(key, "")).strip():
                problems.append(f"{cid}: [{mark}] needs '{key}'")
        if mark == "P":
            proof = c.get("proof")
            lean = c.get("lean", [])
            if proof not in PROOFS:
                problems.append(f"{cid}: proof must be one of {sorted(PROOFS)}")
            if proof in ("machine", "machine-part") and not lean:
                problems.append(f"{cid}: proof is {proof} but no Lean theorem is named")
            if proof == "machine" and c.get("gap"):
                problems.append(f"{cid}: proof is machine but a gap is stated; use machine-part")
            if proof == "machine-part" and not c.get("gap"):
                problems.append(f"{cid}: proof is machine-part but no gap is stated")
            if proof == "paper" and (lean or not c.get("paper")):
                problems.append(f"{cid}: proof is paper: name where the proof is, and no Lean theorem")
            for name in lean:
                home = next((folder for folder, names in known.items() if name in names), None)
                passed = {ONE_LAW: checked_one_law, FROM_INSIDE: checked_from_inside}.get(home, checked)
                if home is None:
                    problems.append(f"{cid}: Lean theorem {name} is not declared in any of the three libraries")
                elif passed is not None and name not in passed:
                    problems.append(f"{cid}: Lean theorem {name} did not pass the audit")
        elif c.get("lean"):
            problems.append(f"{cid}: only a [P] claim may cite Lean theorems as its proof")
        receipt = str(c.get("receipt", ""))
        if receipt and re.match(r"^(experiments|registry|papers|docs|formal|branches)/", receipt):
            if not (ROOT / receipt).exists():
                problems.append(f"{cid}: receipt path {receipt} does not exist")
    return problems


def counts(data):
    by = {m: 0 for m in MARKS}
    proofs = {p: 0 for p in PROOFS}
    lean = set()
    for c in data["claims"]:
        by[c["mark"]] += 1
        if c["mark"] == "P":
            proofs[c["proof"]] += 1
            lean.update(c.get("lean", []))
    return by, proofs, lean


def cell(text):
    return str(text).replace("|", "\\|").replace("\n", " ")


def render(data):
    by, proofs, lean = counts(data)
    out = []
    w = out.append
    w("# The claims ledger")
    w("")
    w("Every claim of the programme, with its mark, what checks it, and how it could be lost. "
      "This page is written by `registry/validate_claims.py` from "
      "[`registry/claims.json`](../registry/claims.json). Edit the ledger, not this page.")
    w("")
    w("## Pass or fail")
    w("")
    w("The ledger passes when every claim carries what its mark requires and every Lean theorem "
      "it cites exists in [`formal/`](../formal/), or, if its name begins with `InsideKernel.`, "
      "in the library of [The One Law](../papers/one-law-2026-12-17/formal/README.md) or of "
      "[From inside](../papers/from-inside-2026-12-17/formal/README.md), "
      "and passes the proof check there. One command decides it:")
    w("")
    w("```sh")
    w("python registry/validate_claims.py --check")
    w("```")
    w("")
    w("The proofs themselves pass or fail in the "
      "[Lean workflow](../.github/workflows/lean.yml), which rebuilds every proof, audits the "
      "axioms behind every theorem, and then runs this validator against the list of theorems "
      "that passed. The libraries of [The One Law](../.github/workflows/one-law.yml) and of "
      "[From inside](../.github/workflows/from-inside.yml) have workflows of their own, which do the same.")
    w("")
    w("| | Count |")
    w("| :--- | ---: |")
    w(f"| Claims | {len(data['claims'])} |")
    w(f"| **[P]** proved | {by['P']} |")
    w(f"| of which machine-checked in full | {proofs['machine']} |")
    w(f"| of which machine-checked in part, with the gap stated | {proofs['machine-part']} |")
    w(f"| of which proved on paper only | {proofs['paper']} |")
    w(f"| **[D]** derived, awaiting a check | {by['D']} |")
    w(f"| **[H]** open bets, including tested ones | {by['H']} |")
    w(f"| **[F]** falsified extensions | {by['F']} |")
    w(f"| Lean theorems cited | {len(lean)} |")
    w("")
    w("A machine-checked proof establishes that a statement follows from its premises. It says "
      "nothing about whether a physical system meets those premises. That is why no empirical "
      "claim below carries a [P].")
    w("")
    w(f"**Coverage.** {data['coverage']}")
    w("")
    sections = [
        ("P", "Proved", "| Claim | Statement | Proof | Lean theorems, or where the proof is | Not machine-checked |",
         "| :--- | :--- | :--- | :--- | :--- |"),
        ("D", "Derived, awaiting a check", "| Claim | Statement | Awaits |", "| :--- | :--- | :--- |"),
        ("H", "Open bets", "| Claim | Statement | Test | How to lose | State |",
         "| :--- | :--- | :--- | :--- | :--- |"),
        ("F", "Falsified extensions", "| Claim | What was proposed | Result | Date | Record |",
         "| :--- | :--- | :--- | :--- | :--- |"),
    ]
    for mark, title, head, rule in sections:
        w(f"## {title} `[{mark}]`")
        w("")
        w(head)
        w(rule)
        for c in data["claims"]:
            if c["mark"] != mark:
                continue
            name = f"**{cell(c['title'])}**<br>`{c['id']}`<br>{cell(c['source'])}"
            if mark == "P":
                proof = {"machine": "Machine", "machine-part": "Machine, in part", "paper": "Paper"}[c["proof"]]
                where = ", ".join(f"`{n}`" for n in c.get("lean", []))
                if c.get("paper"):
                    where = (where + "<br>" if where else "") + cell(c["paper"])
                w(f"| {name} | {cell(c['statement'])} | {proof} | {where} | {cell(c.get('gap', ''))} |")
            elif mark == "D":
                w(f"| {name} | {cell(c['statement'])} | {cell(c['awaits'])} |")
            elif mark == "H":
                state = cell(c["state"])
                if c.get("result"):
                    state += "<br>" + cell(c["result"])
                if c.get("receipt"):
                    state += "<br>Record: " + cell(c["receipt"])
                w(f"| {name} | {cell(c['statement'])} | {cell(c['test'])} | {cell(c['lose'])} | {state} |")
            else:
                w(f"| {name} | {cell(c['statement'])} | {cell(c['result'])} | {cell(c['date'])} | {cell(c['receipt'])} |")
        w("")
    return "\n".join(out)


def main():
    ap = argparse.ArgumentParser()
    ap.add_argument("--check", action="store_true")
    ap.add_argument("--checked")
    ap.add_argument("--checked-one-law")
    ap.add_argument("--checked-from-inside")
    args = ap.parse_args()
    data = json.loads(LEDGER.read_text(encoding="utf-8"))
    lists = []
    for path in (args.checked, args.checked_one_law, args.checked_from_inside):
        if not path:
            lists.append(None)
            continue
        audit = json.loads(pathlib.Path(path).read_text(encoding="utf-8"))
        if not audit.get("passed"):
            print("LEDGER FAILED\n - the Lean audit did not pass")
            return 1
        lists.append(set(audit["checked"]))
    checked, checked_one_law, checked_from_inside = lists
    problems = validate(data, *lists)
    page = render(data) if not problems else ""
    if not problems:
        if args.check:
            if not PAGE.exists() or PAGE.read_text(encoding="utf-8") != page:
                problems.append("docs/claims.md is out of date: run python registry/validate_claims.py")
        else:
            PAGE.write_text(page, encoding="utf-8")
    by, proofs, lean = counts(data) if not validate(data) else ({}, {}, set())
    if problems:
        print("LEDGER FAILED")
        for p in problems:
            print(" -", p)
        return 1
    print(f"claims {len(data['claims'])}: P {by['P']} (machine {proofs['machine']}, "
          f"in part {proofs['machine-part']}, paper {proofs['paper']}), D {by['D']}, H {by['H']}, F {by['F']}; "
          f"{len(lean)} Lean theorems cited"
          + (", those of formal/ passed the audit" if checked is not None else "")
          + (", those of the One Law library passed the audit" if checked_one_law is not None else "")
          + (", those of From inside passed the audit" if checked_from_inside is not None else ""))
    print("LEDGER PASSED")
    return 0


if __name__ == "__main__":
    sys.exit(main())
