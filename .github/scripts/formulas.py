#!/usr/bin/env python3
r"""Find formulas that GitHub would spoil, and write them in the form that it shows whole.

  python .github/scripts/formulas.py --check    fails if a live page holds such a formula
  python .github/scripts/formulas.py --write    mends them

GitHub runs Markdown before it looks for formulas. Between plain dollars it takes the backslash off
\, and \{ and \|, it reads stars and some low lines as italics, and it refuses \operatorname. The
forms $`...`$ and ```math are left alone. Frozen editions are not touched: their bytes are hashed.
Standard library only.
"""
import pathlib
import re
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
FROZEN = ("papers/library-2026-10-12/", "papers/capstone/", "philosophy/editions/", "site/")
RISK = re.compile(r"\\[^A-Za-z\s]|\*|[!-/:-@\[\]^`{-~]_|<[A-Za-z/!?]|~|\]\(|&")
INLINE = re.compile(r"(?<![\\$`])\$(?![\s$`])((?:\\\$|[^$\n])+?)(?<![\s\\`])\$(?![\d$`])")
CODE = re.compile(r"(`+)(?!`).+?(?<!`)\1(?!`)")


def mild(x):
    """\\operatorname{Tr} X as \\mathrm{Tr}\\, X, with the small gap where something follows directly."""
    x = re.sub(r"\\operatorname\*?\{([^{}]*)\}(?=\s*(?:[A-Za-z0-9]|\\(?!(?:left|bigl?|Bigl?|quad|qquad|in|to|le|ge|cdot|circ|otimes|subset|text|right|bigr|Bigr|le|leq|geq)\b)[A-Za-z]))", r"\\mathrm{\1}\\,", x)
    return re.sub(r"\\operatorname\*?\{([^{}]*)\}", r"\\mathrm{\1}", x)


def line(t):
    """One line outside of code: the formulas in it."""
    out, at = [], 0
    for m in list(CODE.finditer(t)) + [None]:
        piece = t[at:m.start()] if m else t[at:]
        piece = re.sub(r"(?<!\\)\$\$(.+?)\$\$", lambda q: "$`\\displaystyle " + mild(q[1]).strip() + "`$" if RISK.search(mild(q[1])) else "$$" + mild(q[1]) + "$$", piece)
        piece = INLINE.sub(lambda q: ("$`" + mild(q[1]) + "`$") if RISK.search(mild(q[1])) else "$" + mild(q[1]) + "$", piece)
        out.append(piece)
        if m: out.append(m[0]); at = m.end()
    return "".join(out)


def to_github(text):
    out, fence, lines, i = [], None, text.split("\n"), 0
    while i < len(lines):
        l = lines[i]; f = re.match(r"\s*(```+|~~~+)", l)
        if fence:
            out.append(l); i += 1
            if f and l.strip().startswith(fence) and not l.strip().strip("`~"): fence = None
            continue
        if f: fence = f[1][:3]; out.append(l); i += 1; continue
        if l.startswith("$$"):                                             # a formula on lines of its own
            j = i; body = l[2:]
            while "$$" not in body:
                j += 1; assert j < len(lines), "a formula without an end: " + l[:60]
                body += "\n" + lines[j]
            x, rest = body.split("$$", 1)
            if not rest.strip(" .,;"):
                x = mild(x.strip("\n")) + rest.strip()
                alone = (i == 0 or not lines[i - 1].strip()) and (j + 1 >= len(lines) or not lines[j + 1].strip())
                if RISK.search(x): out += ([] if alone or (out and not out[-1].strip()) else [""]) + ["```math", x, "```"] + ([] if j + 1 >= len(lines) or not lines[j + 1].strip() else [""])
                else: out.append("$$" + mild(body.split("$$", 1)[0]) + "$$" + rest)
                i = j + 1; continue
        out.append(line(l)); i += 1
    return "\n".join(out)


def pages():
    """Every Markdown page that may be changed."""
    for path in sorted(ROOT.rglob("*.md")):
        name = path.relative_to(ROOT).as_posix()
        if not name.startswith(FROZEN) and not any(part.startswith(".") and part != ".github" or part in ("node_modules", ".lake") for part in path.parts[len(ROOT.parts):]):
            yield name, path


def main():
    write, found = "--write" in sys.argv[1:], 0
    for name, path in pages():
        raw = path.read_bytes().decode("utf-8")
        text = raw.replace("\r\n", "\n")
        new = to_github(text)
        if new == text:
            continue
        found += 1
        print(("mended: " if write else "GitHub would spoil a formula in ") + name)
        if write:
            path.write_bytes((new.replace("\n", "\r\n") if "\r\n" in raw else new).encode("utf-8"))
    print(f"{found} pages" + (" mended." if write else " to mend. Run this with --write." if found else ": every formula is in a form that GitHub shows."))
    return 0 if write or not found else 1


if __name__ == "__main__":
    sys.exit(main())
