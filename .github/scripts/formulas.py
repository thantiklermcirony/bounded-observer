#!/usr/bin/env python3
r"""Find formulas that GitHub would spoil, and write them in the form that it shows whole.

  python .github/scripts/formulas.py --check    fails if a live page holds such a formula
  python .github/scripts/formulas.py --write    mends them

GitHub runs Markdown before it looks for formulas. What was found by trying it out, in December 2026:
  - between plain dollars it takes the backslash off \, and \{ and \|, and reads stars and some low lines as italics
  - \operatorname is refused everywhere
  - a formula between plain dollars is not seen in italics, in the text of a link, right after a hyphen, a dash,
    a quotation mark or a letter, or right before a letter
  - the form $`...`$ is seen in all these places, but not if italics or a link end right after it
  - a block that opens with ```math is shown as code inside a fold or a list
Frozen editions are not touched: their bytes are hashed. Standard library only.
"""
import pathlib
import re
import runpy
import sys

ROOT = pathlib.Path(__file__).resolve().parents[2]
# The source bundle retains the dated checksums. catalogue.py separately generates
# and verifies a live GitHub math edition of every Markdown source in read/.
# R56 pins its original R55 dependency. The standalone R55 directory is the live reading copy.
FROZEN = ("papers/measure-2026-12-24/R56/Base/", "papers/records-2026-12-22/collection/", "papers/library-2026-10-12/", "papers/capstone/", "philosophy/editions/", "site/")
RISK = re.compile(r"\\[^A-Za-z\s]|\*|[!-/:-@\[\]^`{-~]_|<[A-Za-z/!?]|~|\]\(|&")
INLINE = re.compile(r"(?<![\\$`])\$(?![\s$`])((?:\\\$|[^$\n])+?)(?<![\s\\`])\$(?![\d$`])")
CODE = re.compile(r"(`+)(?!`).+?(?<!`)\1(?!`)")
FENCE = re.compile(r"^[ \t]*(?:>[ \t]*)*(```+|~~~+)[^\n]*\n.*?^[ \t]*(?:>[ \t]*)*\1[ \t]*$", re.S | re.M)
SAFE = re.compile(r"\$`[^`\n]+`\$")
LINK = re.compile(r"(?<!\\)\[((?:[^\[\]\\\n]|\\.|\[[^\[\]\n]*\])*)\](?=\()")
ITALIC = re.compile(r"(?<![\\*\w])\*(?![\s*])((?:[^*\\\n]|\\.|\n(?!\s*(?:\n|[-+*#>|]|\d+\.\s))|\*\*(?:[^*\\\n]|\\.)+\*\*)+?)(?<![\s\\*])\*(?![*\w])")
UP = str.maketrans("0123456789-", "\u2070\u00b9\u00b2\u00b3\u2074\u2075\u2076\u2077\u2078\u2079\u207b")
END = "&#8203;"                                                            # takes no room, and lets GitHub see the formula before it


def mild(x):
    """\\operatorname{Tr} X as \\mathrm{Tr}\\, X, with the small gap where something follows directly."""
    x = re.sub(r"\\operatorname\*?\{([^{}]*)\}(?=\s*(?:[A-Za-z0-9]|\\(?!(?:left|bigl?|Bigl?|quad|qquad|in|to|le|ge|cdot|circ|otimes|subset|text|right|bigr|Bigr|le|leq|geq)\b)[A-Za-z]))", r"\\mathrm{\1}\\,", x)
    return re.sub(r"\\operatorname\*?\{([^{}]*)\}", r"\\mathrm{\1}", x)


def number(x):
    """A formula that is only a number, such as 10^{12} or 1.65\\pm0.14, in plain signs. None if it is more."""
    x = re.sub(r"\^\{(-?\d+)\}|\^(\d)", lambda m: (m[1] or m[2]).translate(UP), x.replace("{,}", ",").replace("\\pm", " \u00b1 ").replace("\\times", " \u00d7 "))
    return re.sub(r" +", " ", x).strip() if re.fullmatch("[0-9., \u00b1\u00d7\u2070\u00b9\u00b2\u00b3\u2074-\u2079\u207b]+", x) else None


def places(text):
    """Italics, the text of links, and formulas with a neighbour that hides them."""
    blank = lambda m: re.sub(r"[^\n]", "\0", m[0])
    mask = CODE.sub(lambda m: m[0] if m.string[m.start() - 1:m.start()] == "$" and m.string[m.end():m.end() + 1] == "$" else blank(m), FENCE.sub(blank, text))
    plain = [(m.start(), m.end(), m[1], False) for m in INLINE.finditer(SAFE.sub(blank, mask))]
    safe = [(m.start(), m.end(), m[0][2:-2], True) for m in SAFE.finditer(mask)]
    for a, b, _, _ in plain + safe:
        mask = mask[:a] + "\0" * (b - a) + mask[b:]
    links, italics = ([(m.start(1), m.end(1)) for m in rx.finditer(mask)] for rx in (LINK, ITALIC))
    out, at = [], 0
    for a, b, x, done in sorted(plain + safe):
        link, slant = any(p <= a and b <= q for p, q in links), any(p <= a and b <= q for p, q in italics)
        last = any(b == q for _, q in links + italics)
        before, after = text[max(0, a - 2):a], text[b:b + 1]
        hidden = not re.search(r"(?:^|[\s(|]|\*\*)$", before) or after.isalnum()
        new = text[a:b]
        if link and number(x): new = number(x)
        elif done and last: new += END
        elif not done and (link or slant or hidden): new = "$`" + mild(x) + "`$" + (END if last else "")
        out += [text[at:a], new]; at = b
    return "".join(out) + text[at:]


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
    out, fence, lines, i, fold = [], None, places(text).split("\n"), 0, 0
    while i < len(lines):
        l = lines[i]; f = re.match(r"\s*(```+|~~~+)", l); fold += l.count("<details") - l.count("</details")
        m = None if fence else re.match(r"(\s*)```math\s*$", l)
        if m and (m[1] or fold > 0):                                       # in a fold or a list GitHub shows such a block as code
            j = next(k for k in range(i + 1, len(lines)) if lines[k].strip() == "```")
            out.append(m[1] + "$`\\displaystyle " + " ".join(x.strip() for x in lines[i + 1:j]) + "`$"); i = j + 1; continue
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
            if not rest.strip(" .,;") and not fold > 0:
                x = mild(x.strip("\n")) + rest.strip()
                alone = (i == 0 or not lines[i - 1].strip()) and (j + 1 >= len(lines) or not lines[j + 1].strip())
                if RISK.search(x): out += ([] if alone or (out and not out[-1].strip()) else [""]) + ["```math", x, "```"] + ([] if j + 1 >= len(lines) or not lines[j + 1].strip() else [""])
                else: out.append("$$" + mild(body.split("$$", 1)[0]) + "$$" + rest)
                i = j + 1; continue
        out.append(line(l)); i += 1
    return "\n".join(out)


def pages(write=False):
    """Check the exact live rendering of each covered immutable source."""
    # Rendering validates the 111 archived Markdown digests and rejects any
    # stale or missing reading page. --write updates only their reading copies.
    build = runpy.run_path(str(ROOT / "docs/relay252/build.py"))["build"]
    routes = build(to_github, write=write)
    waves = runpy.run_path(str(ROOT / "docs/relay327/build.py"))["build"]
    routes.update(waves(to_github, write=write))
    drafts = runpy.run_path(str(ROOT / "docs/relay334/build.py"))["build"]
    routes.update(drafts(to_github, write=write))
    rendered = set(routes.values())
    for path in sorted(ROOT.rglob("*.md")):
        name = path.relative_to(ROOT).as_posix()
        if name in routes:
            yield routes[name], ROOT / routes[name]
            continue
        if name in rendered:
            continue  # Already routed from its specific checksummed source.
        # These copies are byte-identical to the archived kits. Shell variables
        # in the original build notes must stay literal. Check the live guides.
        if name.startswith(("papers/records-2026-12-20/", "experiments/2026-12-19-measurements/")) and "/source/" in name:
            continue
        # R102 onward. Source Markdown matches the checksummed ZIP byte for byte.
        # site/build_observation.py renders and checks the live docs/observation/
        # copies. Check these copies and the two public wrapper guides as usual.
        if name.startswith(("papers/observation-2026-12-24/","papers/records-2026-12-25/","papers/signal-2026-12-25/")) and name.split("/",2)[2] not in {"README.md","CHECKS.md"}:
            continue
        if not name.startswith(FROZEN) and not any(part.startswith(".") and part != ".github" or part in ("node_modules", ".lake") for part in path.parts[len(ROOT.parts):]):
            yield name, path


def main():
    write, found = "--write" in sys.argv[1:], 0
    for name, path in pages(write=write):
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
