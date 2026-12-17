"""Writes THEOREMS.md: every theorem of this library, with the words that stand above it in the Lean file.

  python list_theorems.py            write THEOREMS.md
  python list_theorems.py --check    write nothing, and fail if THEOREMS.md is out of date
"""
import pathlib
import re
import sys

HERE = pathlib.Path(__file__).parent
DECL = re.compile(r"^\s*(?:@\[[^\]]*\]\s*)?(?:(?:protected|noncomputable)\s+)*(?:theorem|lemma)\s+([^\s:({\[]+)")


def plain(text):
    """The words of a comment on one line, safe inside a Markdown list."""
    return re.sub(r"\s+", " ", text).strip().replace("|", "\\|").replace("<", "&lt;")


def read(path):
    """The heading and the words at the top of a file, and its theorems: (name, line, words)."""
    lines = path.read_text(encoding="utf-8").splitlines()
    top = re.search(r"/-!\s*(.*?)-/", "\n".join(lines), re.S)
    head = top.group(1).strip() if top else ""
    found, words, inside = [], "", None
    for n, line in enumerate(lines, 1):
        if inside is not None:
            inside.append(line)
            if "-/" in line:
                words, inside = " ".join(inside).split("-/")[0], None
            continue
        start = re.match(r"\s*/--(.*)", line)
        if start:
            if "-/" in start.group(1):
                words = start.group(1).split("-/")[0]
            else:
                inside = [start.group(1)]
            continue
        m = DECL.match(line)
        if m:
            found.append((m.group(1), n, plain(words)))
        if line.strip() and not line.startswith(("@[", "open ", "omit ", "include ", "set_option", "variable")):
            words = ""
    return head, found


def page():
    order = re.findall(r"^import FromInside\.(\w+)", (HERE / "FromInside.lean").read_text(encoding="utf-8"), re.M)
    parts, total, said = [], 0, 0
    for name in order:
        head, found = read(HERE / "FromInside" / f"{name}.lean")
        told = [f for f in found if f[2]]
        total, said = total + len(found), said + len(told)
        title, _, rest = head.partition("\n")
        parts.append(f"## {name}: {title.lstrip('# ').strip()}\n\n{plain(rest)}\n\n[`{name}.lean`](FromInside/{name}.lean), {len(found)} theorems.\n\n"
                     + "\n".join(f"- [`{n}`](FromInside/{name}.lean#L{line}) {w}" for n, line, w in told)
                     + (f"\n\nSmall steps, with no words of their own: {', '.join(f'`{n}`' for n, _, w in found if not w)}." if len(told) < len(found) else "") + "\n")
    top = (f"# Every theorem, in words\n\nWritten by [`list_theorems.py`](list_theorems.py) from the Lean files. {total} theorems, {said} of them with words.\n\n"
           "The words are ours, and only the Lean statement is what is proved. If the two differ, the Lean is right and the words are wrong. "
           "[Tell us](../../../CONTRIBUTING.md), since no machine can check that.\n\n")
    return top + "\n".join(parts)


if __name__ == "__main__":
    text, target = page(), HERE / "THEOREMS.md"
    if "--check" in sys.argv:
        ok = target.exists() and target.read_text(encoding="utf-8") == text
        print("THEOREMS.md is up to date" if ok else "THEOREMS.md is out of date: run python list_theorems.py")
        sys.exit(0 if ok else 1)
    target.write_text(text, encoding="utf-8", newline="\n")
    print("wrote THEOREMS.md:", text.split("\n")[2])
