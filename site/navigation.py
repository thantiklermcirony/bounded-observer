"""The navigation that the pages of this site share, kept in one place.

build_programme.py and build_evidence.py put it on the pages that they write. build_programme.py also
writes it into the pages that are written by hand (BY_HAND). So a link that is added here turns up
everywhere. A page in a folder of its own says how to get back to the top: nav(root="../../").

On a wide screen the links stand in the header, and the button "The One Law" opens its own links. On a
narrow one the button "Menu" opens them all. Both use the browser's own popovers, so no script is needed,
and Escape closes them. A browser without popovers shows every link. Two links, "./#walk" and "./#failed", lead to
places on the entrance. On the entrance itself a few lines of script close the menu after such a jump.
"""
import html
import re

GITHUB = "https://github.com/thantiklermcirony/bounded-observer/blob/main/"

ONE_LAW = [
    ("Read", [("read/the-whole-understanding/", "The whole in one sitting"),
              ("read/the-one-law/", "The paper, The One Law"),
              (GITHUB + "papers/from-inside-2026-12-17/THE_FOREST.md", "The forest, on one page"),
              (GITHUB + "compare/README.md", "Held against the others")]),
    ("Move", [("nobody-outside.html", "Nobody stands outside"),
              ("pictures/", "Eleven pictures that move"),
              ("one-law.html", "The law in pictures"),
              ("what-a-loop-leaves.html", "What a loop leaves over"),
              ("one-loop.html", "One loop")]),
    ("Check", [(GITHUB + "papers/one-law-2026-12-17/formal/README.md", "The proofs"),
               (GITHUB + "papers/from-inside-2026-12-17/formal/README.md", "The proofs, second library"),
               (GITHUB + "docs/claims.md", "The claims ledger"),
               ("./#failed", "What failed")]),
]
PROGRAMME = [("project.html", "Project"), ("./#walk", "Walk"), ("inside.html", "Inside"), ("evidence.html", "Atlas"),
             ("library.html", "Library"), ("labs.html", "Labs"), ("ida.html", "IDA"), ("radiation.html", "Radiation"),
             ("papers.html", "Papers"), ("contribute.html", "Contribute")]
BY_HAND = ["index.html", "inside.html", "library.html", "labs.html", "ida.html", "radiation.html", "contribute.html",
           "nobody-outside.html"]

PLACE = re.compile(r'(?:<button class="nav-open"[^>]*>[^<]*</button>\s*)?'
                   r'<nav\b[^>]*\baria-label="Primary"[^>]*>.*?</nav>', re.S)


def nav(current="", root=""):
    """The button and the links. `current` is the page that they stand on, written as in the lists above."""
    def link(url, label):
        there = url if url.startswith("https://") else root + (url[2:] if root and url.startswith("./") else url)
        here = ' aria-current="page"' if url == current else ""
        return f'<a href="{html.escape(there, quote=True)}"{here}>{html.escape(label)}</a>'
    groups = "".join(f"<div><b>{name}</b>" + "".join(link(*x) for x in links) + "</div>" for name, links in ONE_LAW)
    return ('<button class="nav-open" type="button" popovertarget="nav">Menu</button>'
            '<nav id="nav" popover aria-label="Primary">'
            '<button class="nav-law-open" type="button" popovertarget="nav-law">The One Law</button>'
            f'<div id="nav-law" class="nav-law" popover>{groups}</div>'
            + "".join(link(*x) for x in PROGRAMME) + "</nav>")


def put(text, current="", root=""):
    """The same page, with the shared navigation in place of the one it has."""
    new, n = PLACE.subn(lambda _: nav(current, root), text, count=1)
    if n != 1:
        raise ValueError("this page has no primary navigation to write into")
    return new
