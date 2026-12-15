#!/usr/bin/env python3
"""Audit the log of `lake build` for formal/RescueWindow.lean.

Usage: audit_lean_build.py <build-log> <lean-source>

The build itself must already have exited with status 0. This script then
fails (exit status 1) unless all of the following hold.

1. The Lean source is byte-for-byte the checked file: its SHA-256 equals the
   checksum recorded in formal/README.md.
2. The source contains no `sorry`, no `native_decide`, and declares no axiom.
3. The log has no line that begins `error:`.
4. Every line that begins `warning:` is the one known Lake packaging advisory
   (a note that Mathlib is built for the module system). That advisory is
   printed by the build tool, carries no line number, and concerns no proof.
   Any other warning fails the audit.
5. Every `#print axioms` line in the source produced a report in the log, and
   each report lists no axiom outside Lean's three standard ones.
"""
import hashlib
import pathlib
import re
import sys

EXPECTED_SHA256 = "53c3c9300ecce08831222679b13ae149135c3f6bdbdf06661e264de938c61223"
ALLOWED_AXIOMS = {"propext", "Classical.choice", "Quot.sound"}
NAMESPACE = "RescueWindow"
ADVISORY = ("imports `Mathlib` from package `mathlib`, "
            "which is designed for use with the module system")


def main(log_path: str, lean_path: str) -> int:
    log = pathlib.Path(log_path).read_text(encoding="utf-8", errors="replace")
    source_bytes = pathlib.Path(lean_path).read_bytes()
    source = source_bytes.decode("utf-8")
    problems = []

    # 1. checksum
    digest = hashlib.sha256(source_bytes).hexdigest()
    if digest != EXPECTED_SHA256:
        problems.append(f"source checksum {digest} differs from the recorded {EXPECTED_SHA256}")

    # 2. forbidden constructs in the source
    for word in ("sorry", "native_decide"):
        hits = len(re.findall(rf"\b{word}\b", source))
        if hits:
            problems.append(f"source contains `{word}` ({hits} time(s))")
    declared = re.findall(r"^\s*(?:private\s+|protected\s+)?axiom\s+\S+", source, re.M)
    if declared:
        problems.append(f"source declares axioms: {declared}")

    # 3. errors
    errors = [ln for ln in log.splitlines() if ln.lstrip().startswith("error:")]
    if errors:
        problems.append(f"{len(errors)} error line(s), first: {errors[0][:160]}")

    # 4. warnings
    warnings = [ln for ln in log.splitlines() if ln.lstrip().startswith("warning:")]
    advisory = [ln for ln in warnings if ADVISORY in ln]
    other = [ln for ln in warnings if ADVISORY not in ln]
    if other:
        problems.append(f"{len(other)} warning(s) other than the packaging advisory, "
                        f"first: {other[0][:160]}")

    # 5. axiom audit
    wanted = re.findall(r"^#print axioms\s+(\S+)\s*$", source, re.M)
    reports = {}
    pattern = re.compile(
        rf"'{NAMESPACE}\.([^']+)'\s+(?:depends on axioms:\s*\[([^\]]*)\]|(does not depend on any axioms))")
    for name, listed, none in pattern.findall(log):
        axioms = set() if none else {a.strip() for a in listed.replace("\n", " ").split(",") if a.strip()}
        reports.setdefault(name, set()).update(axioms)
    missing = [n for n in wanted if n not in reports]
    if missing:
        problems.append(f"{len(missing)} of {len(wanted)} audited theorems have no report in the log, "
                        f"first: {missing[:5]}")
    outside = {n: sorted(a - ALLOWED_AXIOMS) for n, a in reports.items() if a - ALLOWED_AXIOMS}
    if outside:
        first = next(iter(outside.items()))
        problems.append(f"{len(outside)} theorem(s) depend on axioms outside the standard three, "
                        f"first: {first}")
    if len(set(wanted)) != len(wanted):
        problems.append("the source audits some theorem twice")

    print(f"source checksum          : {digest}")
    print(f"theorems audited in file : {len(wanted)}")
    print(f"audit reports in the log : {len([n for n in wanted if n in reports])}")
    print(f"axioms used anywhere     : {sorted(set().union(*reports.values())) if reports else []}")
    print(f"error lines              : {len(errors)}")
    print(f"warnings from the file   : {len(other)}")
    print(f"packaging advisory lines : {len(advisory)} (allowed; printed by the build tool, about no proof)")
    if problems:
        print("\nAUDIT FAILED")
        for p in problems:
            print(" -", p)
        return 1
    print("\nAUDIT PASSED")
    return 0


if __name__ == "__main__":
    if len(sys.argv) != 3:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1], sys.argv[2]))
