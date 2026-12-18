"""Check links in the dictionary, questions and assumptions.

These pages point at lines of the Lean libraries and at sections of the papers. When a library or a
paper changes, lines move. From any folder:

    python docs/link_theorems.py            point every link at the line where its name stands now
    python docs/link_theorems.py --check    change nothing, and fail if a link is out of date

A declaration link uses its name, as in [`start_is_free`](../.../Law.lean#L230).
An unanchored link labelled with the file name or module name points to the file itself.
If the name has moved to another file of the same library, the link follows it. A link to a numbered
section finds that section again by its number. Whatever cannot be found is listed, and the script fails.
Other pages can be named as arguments. It uses the standard library only.
"""
from functools import lru_cache
from pathlib import Path
from urllib.parse import unquote
import argparse
import os
import re
import sys
import unicodedata

DOCS = Path(__file__).resolve().parent
ROOT = DOCS.parent
PAGES = [DOCS / "dictionary.md", DOCS / "faq.md", DOCS / "assumptions.md"]

LINK = re.compile(r"(!?\[[^\]]*\])\(([^\s()]+)\)")
DECLARATION = re.compile(
    r"^(?:@\[[^\]]*\]\s*)?(?:(?:noncomputable|protected|private|nonrec|scoped|unsafe|partial)\s+)*"
    r"(?:theorem|lemma|def|abbrev|structure|inductive|instance|class)\s+([^\s:({\[]+)"
)


@lru_cache(maxsize=None)
def declarations(path):
    """Every name that a Lean file declares, with the lines where it does."""
    found = {}
    for number, line in enumerate(path.read_text(encoding="utf-8").split("\n"), 1):
        match = DECLARATION.match(line)
        if match:
            found.setdefault(match.group(1), []).append(number)
    return found


@lru_cache(maxsize=None)
def library(path):
    """The Lean files of the library that a path belongs to: everything below its folder `formal`."""
    root = next((p for p in path.parents if p.name == "formal" and p.is_dir()), None)
    return sorted(p for p in root.rglob("*.lean") if ".lake" not in p.parts) if root else []


def slug(heading):
    """The name that GitHub gives to a heading: small letters, digits and hyphens."""
    words = re.sub(r"!?\[([^\]]*)\]\([^)]*\)", r"\1", heading).lower()
    kinds = ((c, unicodedata.category(c)) for c in words)
    return "".join(c for c, kind in kinds if c in " -" or kind[0] in "LM" or kind in ("Nd", "Pc")).replace(" ", "-")


@lru_cache(maxsize=None)
def anchors(path):
    """The names of all headings of a Markdown page. A name that comes again gets a number."""
    found, fenced = [], False
    for line in path.read_text(encoding="utf-8").splitlines():
        if re.match(r"\s{0,3}(```|~~~)", line):
            fenced = not fenced
        heading = None if fenced else re.match(r" {0,3}#{1,6}\s+(.*?)\s*#*\s*$", line)
        if not heading:
            continue
        name = base = slug(heading.group(1))
        count = 0
        while name in found:
            count += 1
            name = f"{base}-{count}"
        found.append(name)
    return found


def relative(path, page):
    return Path(os.path.relpath(path, page.parent)).as_posix()


def theorem(page, name, target, path, anchor):
    """The link to a declaration, or a sentence that says what is wrong."""
    lines = declarations(path).get(name, []) if path.is_file() else []
    if lines:
        if anchor in [f"L{n}" for n in lines]:
            return f"{target}#{anchor}", None
        if len(lines) == 1:
            return f"{target}#L{lines[0]}", None
        return None, f"{name} stands on several lines of {target}: {lines}"
    places = [(p, n) for p in library(path) for n in declarations(p).get(name, [])]
    if len(places) == 1:
        return f"{relative(places[0][0], page)}#L{places[0][1]}", None
    return None, f"{name} is declared {len(places)} times in the library of {target}"


def follow(page, text, link):
    """Where a link should point now, or what is wrong with it."""
    if re.match(r"[a-z][a-z0-9+.-]*:", link):
        return link, None
    target, _, anchor = link.partition("#")
    path = Path(os.path.normpath(page.parent / unquote(target))) if target else page
    if not path.is_relative_to(ROOT):
        return None, f"{link} leads out of the repository"
    name = re.fullmatch(r"\[`([^`]+)`\]", text)
    module_link = name and not anchor and name.group(1) in (path.name, path.stem)
    if name and path.suffix == ".lean" and not module_link:
        return theorem(page, name.group(1), target, path, anchor)
    if not path.exists():
        return None, f"{link} does not exist"
    if path.resolve().as_posix() != path.as_posix():
        return None, f"{link} has capitals that differ from the file's"
    if not anchor or path.suffix != ".md" or anchor in anchors(path):
        return link, None
    number = re.match(r"\d+-", anchor)
    same = [a for a in anchors(path) if number and a.startswith(number.group())]
    if len(same) == 1:
        return f"{target}#{same[0]}", None
    return None, f"{link}: no such heading"


def main():
    parser = argparse.ArgumentParser(description=__doc__.split("\n")[0])
    parser.add_argument("--check", action="store_true", help="change nothing, and fail if a link is out of date")
    parser.add_argument("pages", nargs="*", type=Path, help="defaults to the dictionary, questions and assumptions")
    options = parser.parse_args()
    failed = False
    for page in [p.resolve() for p in options.pages] or PAGES:
        text = page.read_bytes().decode("utf-8")
        seen, moved, wrong = 0, [], []

        def mend(match):
            nonlocal seen
            seen += 1
            link, trouble = follow(page, match.group(1), match.group(2))
            if trouble:
                wrong.append(trouble)
                return match.group()
            if link != match.group(2):
                moved.append(f"{match.group(2)} -> {link}")
            return f"{match.group(1)}({link})"

        mended = LINK.sub(mend, text)
        if moved and not options.check:
            page.write_bytes(mended.encode("utf-8"))
        failed |= bool(wrong) or bool(moved and options.check)
        state = "out of date" if options.check else "moved"
        print(f"{relative(page, ROOT / 'x')}: {seen} links, {len(moved)} {state}, {len(wrong)} broken")
        for line in moved + wrong:
            print("  " + line)
    if failed:
        sys.exit("Run python docs/link_theorems.py, and mend by hand what it lists as broken.")


if __name__ == "__main__":
    main()
