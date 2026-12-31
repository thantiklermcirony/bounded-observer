"""The same short reading order on the current site and the retained specialist pages."""
import html
import re
PROGRAMME = [("records553.html","R553"),("project.html","The idea"),("labs.html","Observatory"),("proofs.html","Proofs"),("claims.html","Evidence"),("papers.html","Reading")]
BY_HAND = ["inside.html","library.html","radiation.html","contribute.html","nobody-outside.html"]
PLACE = re.compile(r'(?:<button class="nav-open"[^>]*>[^<]*</button>\s*)?'
                   r'<nav\b[^>]*\baria-label="Primary"[^>]*>.*?</nav>', re.S)


def nav(current="", root=""):
    """The button and the links. `current` is the page that they stand on, written as in the lists above."""
    def link(url, label):
        there = url if url.startswith("https://") else root + (url[2:] if root and url.startswith("./") else url)
        here = ' aria-current="page"' if url == current else ""
        return f'<a href="{html.escape(there, quote=True)}"{here}>{html.escape(label)}</a>'
    return ('<button class="nav-open" type="button" popovertarget="nav">Menu</button>'
            '<nav id="nav" popover aria-label="Primary">'
            + "".join(link(*x) for x in PROGRAMME) + "</nav>")

def put(text, current="", root=""):
    """The same page, with the shared navigation in place of the one it has."""
    new, n = PLACE.subn(lambda _: nav(current, root), text, count=1)
    if n != 1:
        raise ValueError("this page has no primary navigation to write into")
    return new
