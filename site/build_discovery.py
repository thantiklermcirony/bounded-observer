"""Make the site easy to find and easy to read for search engines, link previews, language models and reference managers.

    python site/build_discovery.py            writes what is out of date, and says what is wrong
    python site/build_discovery.py --check    writes nothing, and fails if something is out of date or wrong

It writes
  - the tags in the head of every page in site/ that is written by hand, between the two markers (see discovery.py),
  - site/sitemap.xml, site/robots.txt, site/llms.txt and site/llms-full.txt,
and it looks
  - whether every address of this repository and this site that stands in llms.txt, in the documents of llms-full.txt, in
    the heads of the pages and in the records for citation leads to something that is here, spelled in just that way,
  - whether CITATION.cff, codemeta.json and .zenodo.json can be read and agree.

It leaves alone, and only lists:
  - project.html, papers.html, labs.html and evidence.html. Their builders put the same tags in, so run those first,
  - site/read/, written by build_reading.py with tags of its own,
  - site/philosophy/, a dated edition whose bytes are hashed.
Standard library only. No clock: the same sources give the same files on any day.
"""
import functools
import json
import posixpath
import re
import sys
from urllib.parse import quote, unquote

sys.dont_write_bytecode = True  # no __pycache__ in the folder that goes online
import discovery as d
from formulas import with_dollars

BUILT_BY = {p+".html":"build_programme.py" for p in ("index","project","labs","papers","history","claims","proofs","perspective","echo")}
BUILT_BY["evidence.html"]="build_evidence.py"
# Read current limits before the original release. Keep model context concise.
WHOLE = [
    ("Current orientation", "README.md"),
    ("Premises and limits", "docs/assumptions.md"),
    ("What was corrected", "papers/from-inside-2026-12-17/CORRECTIONS.md"),
    ("Open problems", "papers/from-inside-2026-12-17/WHAT_IS_LEFT.md"),
    ("Proof locations", "proofs/README.md"),
    ("Observatory", "observatory/README.md"),
    ("Boundary experiment", "observatory/echo/README.md"),
    ("IDA research programme", "branches/ida/README.md"),
    ("IDA everyday decisions", "branches/ida/headband.md"),
    ("IDA transfer model", "branches/ida/transfer.md"),
    ("IDA clinical hypotheses", "branches/ida/clinical.md"),
    ("IDA follow-up bounds", "branches/ida/horizon.md"),
    ("IDA mathematical questions", "branches/ida/replicate.md"),
    ("Registered claims", "docs/claims.md"),
]
STUB = 400  # characters
# What llms.txt names and what may still be missing. Nothing may.
MAY_BE_ABSENT = set()
RECORDS = ["CITATION.cff", "codemeta.json", ".zenodo.json"]


def read(path):
    """A text of the repository, with plain line ends."""
    return (d.ROOT / path).read_text(encoding="utf-8-sig")


# ---------------------------------------------------------------- links

@functools.lru_cache(None)
def names(folder):
    return {p.name for p in folder.iterdir()} if folder.is_dir() else set()


def there(path):
    """Whether the repository has this file or folder, spelled in just this way. Windows forgives a wrong capital letter,
    GitHub does not."""
    here = d.ROOT
    for part in path.split("/"):
        if part in ("", "."):
            continue
        if part not in names(here):
            return False
        here = here / part
    return True


def full(link, folder="", page=""):
    """A link inside the repository as a full address that a machine can fetch. Anything else stays as it is."""
    path, mark, part = link.partition("#")
    if re.match(r"[a-z][a-z0-9+.-]*:|//", link, re.I) or not (path or part):
        return link
    if not path:
        return d.PAGE_OF + page + mark + part
    path = posixpath.normpath(posixpath.join(folder, path))
    if path.startswith("../") or not (there(path) or path in MAY_BE_ABSENT or path in MAKES):
        return link  # not a link of this repository, for example brackets in a formula
    if path == "site" or path.startswith("site/") and path.endswith(".html"):
        return d.address(path[len("site/"):]) + mark + part
    if (d.ROOT / path).is_dir():
        return (d.REPO if path == "." else d.FOLDER_OF + path) + mark + part
    return (d.PAGE_OF if part else d.RAW) + path + mark + part


def links(text):
    """The targets of all Markdown links in a text."""
    return re.findall(r"\]\(([^()\s]+)\)", text)


def with_full_links(text, folder="", page=""):
    """The same Markdown with full addresses. What stands in code stays as it is."""
    pieces = re.split(r"(^```.*?^```[^\n]*$|`[^`\n]+`)", text, flags=re.S | re.M)
    for i in range(0, len(pieces), 2):
        pieces[i] = re.sub(r"\]\(([^()\s]+)((?:\s+\"[^\"]*\")?)\)",
                           lambda m: f"]({full(m.group(1), folder, page)}{m.group(2)})", pieces[i])
    return "".join(pieces)


def place(address):
    """The path in this repository that an address stands for, or None if it leads out of it."""
    address = unquote(re.split("[?#]", address)[0])
    for start in (d.RAW, d.PAGE_OF, d.FOLDER_OF):
        if address.startswith(start):
            return address[len(start):]
    if address.startswith(d.BASE):
        page = address[len(d.BASE):]
        return "site/" + page + ("index.html" if page.endswith("/") or not page else "")
    return None if re.match(r"[a-z][a-z0-9+.-]*:|//", address, re.I) else address


def absent(texts):
    """What the texts, given by name, lead to in this repository although it is not here: each path, and who names it."""
    missing = {}
    for name, text in texts.items():
        named = [a.rstrip(".,;:") for a in re.findall(r"https://[^\s\"'<>()\\`*|\]]+", text)]
        if name == "llms.txt":
            named += links(text)  # its short links too
        for path in sorted({place(a) for a in named} - {None}):
            if path not in MAKES and not there(path):
                missing.setdefault(path, []).append(name)
    return missing


# ---------------------------------------------------------------- the files

def llms():
    """llms.txt of the repository, with full addresses."""
    return with_full_links(re.sub(r"^Links without a host .*\n\n?", "", read("llms.txt"), flags=re.M))


def documents():
    """Title, path and text of each document of llms-full.txt that is here, with full addresses."""
    found = []
    for title, path in WHOLE:
        path = path.format(law=d.LAW.relative_to(d.ROOT).as_posix())
        if there(path) and len(text := with_dollars(read(path)).strip()) >= STUB:
            found.append((title, path, with_full_links(text, posixpath.dirname(path), path)))
    return found


def llms_full():
    """The key documents in full, one after the other."""
    found = documents()
    out = [f"# {d.NAME}: the key documents in one file", "",
           "> This file holds the key documents of The Bounded Observer in full, one after the other, as plain Markdown. It is for "
           "language models, and for anyone who wants to search all of it at once. "
           f"This is the 18 December 2026 editorial edition. The original scientific releases retain their own dates. Independent review remains open.", "",
           f"Author: {d.AUTHOR}, ORCID {d.ORCID.rsplit('/', 1)[1]}, Independent Researcher, Melbourne, Australia. "
           f"Repository: {d.REPO}. Site: {d.BASE}. A short guide with links: {d.BASE}llms.txt. Text: CC BY 4.0.", "",
           d.MADE, "",
           "Marks: [P] proved, by machine or on paper. [Lean] proved, and checked by machine. [D] worked out, awaiting a check. [H] a "
           "bet, with a test and a way to lose. [F] failed, and kept visible.", "",
           "In this file:", ""]
    out += [f"{n}. {title} ({path})" for n, (title, path, _) in enumerate(found, 1)]
    for n, (title, path, text) in enumerate(found, 1):
        out += ["", "=" * 100, "", f"# Document {n} of {len(found)}: {title}", "",
                f"Source: {d.PAGE_OF}{path}", f"As plain text: {d.RAW}{path}", "", "=" * 100, "", text]
    return "\n".join(out) + "\n"


def sitemap():
    """Every page of the site, and the papers as PDF in site/read/."""
    front, pages, reading, philosophy = [], [], [], []
    found = [*d.SITE.rglob("*.html"), *d.SITE.rglob("*.pdf")]
    # Sorted as plain text, because paths sort in another way on Windows than on Linux.
    for page in sorted((file.relative_to(d.SITE).as_posix() for file in found), key=lambda p: (p.endswith(".pdf"), p)):
        file = d.SITE / page
        address = d.BASE + quote(d.address(page)[len(d.BASE):])
        head = ""
        if file.suffix == ".html":
            head = re.split(r"</head\s*>", file.read_text(encoding="utf-8"), maxsplit=1, flags=re.I)[0]
            own = d.Own(head)
            if "noindex" in own.meta.get("robots", "") or not (own.canonical or address).startswith(d.BASE):
                continue
        if page.startswith("pictures/") or page in ("library.html","evidence.html","nobody-outside.html"):
            continue
        if page.startswith("philosophy/"):
            day, group = d.newest_day(*(p.name for p in (d.ROOT / "philosophy/editions").iterdir())), philosophy
        elif page.startswith("read/"):
            day, group = d.newest_day(page, re.sub(r"(20\d\d)/(\d\d)/(\d\d)", r"\1-\2-\3", head)) or d.NEWEST, reading
        else:
            day, group = d.changed(page), front if page == "index.html" else pages
        group.append(f"  <url>\n    <loc>{address}</loc>\n" + (f"    <lastmod>{day}</lastmod>\n" if day else "") + "  </url>\n")
    return ('<?xml version="1.0" encoding="UTF-8"?>\n<urlset xmlns="http://www.sitemaps.org/schemas/sitemap/0.9">\n'
            + "".join(front + pages + reading + philosophy) + "</urlset>\n")


def robots():
    return f"""# The Bounded Observer. Everything here may be read, indexed, quoted and used to answer questions.
#
# This is the site of a project, and it lives in a folder of its host. Crawlers ask for robots.txt only at the
# root of a host, and only there does it count. This copy tells whoever looks that nothing is closed, and where
# the map of the site is.
#
# A guide for language models: {d.BASE}llms.txt
# The key documents in one file: {d.BASE}llms-full.txt

User-agent: *
Allow: /

Sitemap: {d.BASE}sitemap.xml
"""


MAKES = {"site/robots.txt": robots, "site/llms.txt": llms, "site/llms-full.txt": llms_full, "site/sitemap.xml": sitemap}


# ---------------------------------------------------------------- the records for reference managers

def slips(text):
    """The numbers of the lines of a CFF file that leave the simple YAML which ours keeps to: keys, lists, plain or quoted
    values, and folded text. Python brings no YAML reader, and a file that cannot be read loses its button on GitHub."""
    wrong, folded = [], None
    for n, line in enumerate(text.splitlines(), 1):
        depth = len(line) - len(line.lstrip(" "))
        if folded is not None and (depth > folded or not line.strip()):
            continue  # folded text may hold anything
        form = re.fullmatch(r' *(?:- )?(?:[a-z][a-z-]*:(?: |$))?("(?:[^"\\]|\\.)*"|>-|[A-Za-z0-9](?:(?!:(?: |$)| #).)*)?', line)
        folded = depth if form and form.group(1) == ">-" else None
        if not form or depth % 2:
            wrong.append(n)
    return wrong


def disagreements():
    """Whether CITATION.cff, codemeta.json and .zenodo.json can be read, have what they need, and say the same."""
    wrong, orcid = [], d.ORCID.rsplit("/", 1)[1]
    title, day = d.PAPERS["one-law.html"]["paper"], d.LAW.name[-10:]
    cff = read("CITATION.cff")
    wrong += [f"CITATION.cff, line {n}, may not be readable: look at its quotes, colons, tabs and indentation" for n in slips(cff)]
    cited = re.search(r"^preferred-citation:\n((?: .*\n|\n)+)", cff + "\n", re.M)
    cited = cited.group(1) if cited else ""
    if not re.search(r"^cff-version: 1\.2\.0$", cff, re.M):
        wrong.append("CITATION.cff is not in version 1.2.0 of its format")
    wrong += [f"CITATION.cff lacks {key}" for key in ("message", "title", "authors") if not re.search(f"^{key}:", cff, re.M)]
    wrong += [f"CITATION.cff lacks {key} under preferred-citation" for key in ("type", "title", "authors")
              if not re.search(f"^  {key}:", cited, re.M)]
    if not re.search(f'^date-released: "{d.NEWEST}"$', cff, re.M):
        wrong.append(f"CITATION.cff does not carry the day of the newest release, {d.NEWEST}")
    if not re.search(f'^  date-released: "{day}"$', cited, re.M):
        wrong.append(f"CITATION.cff does not date the main paper {day}")
    texts = {"CITATION.cff": cff}
    for name, keys in (("codemeta.json", ("@context", "@type", "name", "description", "author", "license", "codeRepository")),
                       (".zenodo.json", ("title", "description", "creators", "keywords", "license", "upload_type",
                                         "related_identifiers"))):
        texts[name] = read(name)
        try:
            data = json.loads(texts[name])
        except ValueError as error:
            wrong.append(f"{name} cannot be read: {error}")
            continue
        wrong += [f"{name} lacks {key}" for key in keys if not data.get(key)]
        if data.get("dateModified", d.NEWEST) != d.NEWEST:
            wrong.append(f"{name} does not carry the day of the newest release, {d.NEWEST}")
    for name, text in texts.items():
        wrong += [f"{name} does not name {what}" for what in (orcid, title) if what not in text]
    return wrong


# ---------------------------------------------------------------- run

def main(check):
    old, wrong = [], []

    def settle(path, new):
        file = d.ROOT / path
        now = file.read_bytes().decode("utf-8") if file.exists() else None
        if now is not None and now.replace("\r\n", "\n") == new.replace("\r\n", "\n"):
            return
        old.append(path)
        if not check:
            file.write_bytes(new.encode("utf-8"))

    texts = {name: read(name) for name in ["llms.txt", *RECORDS]} | {path: text for _, path, text in documents()}
    for file in sorted(d.SITE.glob("*.html")):
        text = file.read_bytes().decode("utf-8")
        new = d.put(text, file.name)
        texts[f"site/{file.name}"] = re.split(r"</head\s*>", new, maxsplit=1, flags=re.I)[0]
        if file.name not in BUILT_BY:
            settle(f"site/{file.name}", new)
        elif new != text:
            wrong.append(f"site/{file.name} does not carry its present tags. Run site/{BUILT_BY[file.name]} first.")
        if 'name="description"' not in new:
            print(f"Note: site/{file.name} has no description. Give it one in its head.")
    for path, namers in absent(texts).items():
        if path in MAY_BE_ABSENT:
            print(f"Note: {path} is not here yet, though it is named in {', '.join(namers)}.")
        else:
            wrong.append(f"{path} is not here, though it is named in {', '.join(namers)}.")
    wrong += disagreements()
    for path, make in MAKES.items():
        settle(path, make())

    if old:
        print(("Out of date: {}. Run site/build_discovery.py." if check else "Written: {}.").format(", ".join(old)))
    for line in wrong:
        print(line)
    if not old and not wrong:
        print("Nothing to change.")
    # A slip fails the tests (--check). It does not keep the site from going online.
    return 1 if check and (old or wrong) else 0


if __name__ == "__main__":
    sys.exit(main("--check" in sys.argv[1:]))
