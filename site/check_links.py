"""Offline check after building the pages. Run python site/check_links.py.

Resolve the deployed project URL, even when run on a case-insensitive disk.
Check static HTML links, local assets, anchors, canonical URLs and repository
paths on main. CSS and JavaScript scans cover simple literal references only.
No requests, script execution, GitHub heading simulation or checks of other refs.
"""
from collections import Counter
from functools import cache
from html.parser import HTMLParser
import json
import re
import sys
from urllib.parse import quote, unquote, urljoin, urlsplit

sys.dont_write_bytecode = True
import discovery as d


# The book is a frozen edition whose pages have no canonical tags.
FROZEN = "philosophy/"
HOST = urlsplit(d.BASE)
GITHUB = {urlsplit(url): kind for url, kind in (
    (d.PAGE_OF, "blob"), (d.FOLDER_OF, "tree"), (d.RAW, "raw"),
    (d.REPO + "/raw/refs/heads/main/", "raw")
)}
CSS = re.compile(r"""(?:url\(\s*['"]?|@import\s+['"])([^'")\s]+)""", re.I)
MODULE = re.compile(r"""(?:\bfrom\s*|\bimport\s*\(?\s*)['"]((?:\.\.?/|/|https?://)[^'"]+)['"]""")
REFRESH = re.compile(r"""(?:^|;)\s*url\s*=\s*['"]?([^'"]+)""", re.I)


class Page(HTMLParser):
    def __init__(self, *, search_page=False):
        super().__init__()
        self.search_page = search_page
        self.targets = set()
        self.canonical = []
        self.base = None
        self.links = []
        self.inline = None
        self.records = None

    def collect(self, url):
        self.links.append((self.getpos()[0], url.strip()))

    def handle_starttag(self, tag, attrs):
        a = {k: v or "" for k, v in attrs}
        if "id" in a:
            self.targets.add(a["id"])
        if tag == "a" and "name" in a:
            self.targets.add(a["name"])
        if tag == "base":
            if self.base is None:
                self.base = a.get("href")
            return
        if tag == "link" and "canonical" in a.get("rel", "").lower().split():
            self.canonical.append(a.get("href"))
        for attr in ("href", "src", "poster", "action", "xlink:href"):
            if attr in a:
                self.collect(a[attr])
        if tag == "object" and "data" in a:
            self.collect(a["data"])
        for key in ("srcset", "imagesrcset"):
            # A URL can contain commas (e.g. a data URI). Descriptors follow whitespace.
            for match in re.finditer(r"(?:^|,)\s*(\S+?)(?=\s|,(\s|$)|$)[^,]*", a.get(key, "")):
                self.collect(match[1])
        for url in CSS.findall(a.get("style", "")):
            self.collect(url)
        if tag == "meta" and "content" in a:
            name = (a.get("property") or a.get("name", "")).lower()
            if name in ("og:image", "og:url", "twitter:image", "citation_pdf_url"):
                self.collect(a["content"])
            if a.get("http-equiv", "").lower() == "refresh":
                if match := REFRESH.search(a["content"]):
                    self.collect(match[1])
        # R227 and R228 also use id="records" for their own numerical data.
        if self.search_page and tag == "script" and a.get("type") == "application/json" and a.get("id") == "records":
            self.inline = "records"
        elif tag in ("style", "script"):
            self.inline = CSS if tag == "style" else MODULE

    def handle_endtag(self, tag):
        if tag in ("style", "script"):
            self.inline = None

    def handle_data(self, data):
        if self.inline == "records":
            # search.js renders these links on demand, fifteen at a time.
            self.records = json.loads(data)["items"]
            for item in self.records:
                if "url" in item:
                    self.collect(item["url"])
        elif self.inline:
            for match in self.inline.finditer(data):
                self.links.append((self.getpos()[0] + data.count("\n", 0, match.start()), match[1]))


@cache
def children(folder):
    return {path.name for path in folder.iterdir()} if folder.is_dir() else set()


@cache
def exact(root, path):
    """Resolve each decoded component with exact case, without leaving root."""
    here = root
    for part in path.strip("/").split("/"):
        if not part:
            continue
        if part not in children(here):
            return None
        here = here / part
        if here.is_symlink():
            return None
    return here


@cache
def line_count(file):
    return len(file.read_bytes().splitlines())


def resolve(base, url, pages, counts):
    location = urlsplit(urljoin(base, url))
    if location.scheme not in ("http", "https"):
        return
    path = unquote(location.path, errors="strict")
    fragment = unquote(location.fragment, errors="strict")
    if location.hostname == HOST.hostname:
        counts["site"] += 1
        if not (path + "/").startswith(HOST.path):
            return "outside the project URL"
        name = path[len(HOST.path):]
        file = exact(d.SITE, name)
        if file and file.is_dir():
            file = exact(file, "index.html")
        elif name.endswith("/"):
            file = None
        if not file or not file.is_file():
            return "missing site file or wrong case"
        fragment = fragment.partition(":~:")[0]
        if file in pages and fragment and fragment.lower() != "top":
            counts["anchors"] += 1
            if fragment not in pages[file].targets:
                return "missing HTML anchor"
    for prefix, kind in GITHUB.items():
        if location.hostname != prefix.hostname or not (path + "/").startswith(prefix.path):
            continue
        counts["repository"] += 1
        file = exact(d.ROOT, path[len(prefix.path):])
        if kind == "tree":
            if not file or not file.is_dir():
                return "missing main directory or wrong case"
        elif not file or not file.is_file() or path.endswith("/"):
            return "missing main file or wrong case"
        elif kind == "blob" and (span := re.fullmatch(r"L(\d+)(?:-L?(\d+))?", fragment)):
            if not 1 <= int(span[1]) <= int(span[2] or span[1]) <= line_count(file):
                return "line range outside file"
        break


def main():
    pages, sources, errors = {}, {}, []
    counts = Counter()
    for file in sorted(d.SITE.rglob("*")):
        name = file.relative_to(d.SITE).as_posix()
        if any(part.startswith(".") for part in name.split("/")) or not file.is_file():
            continue
        if file.suffix.lower() == ".html":
            page = pages[file] = Page(search_page=name in {"proofs.html", "claims.html"})
            page.feed(file.read_text(encoding="utf-8-sig"))
            page.close()
            expected = quote(d.address(name), safe=":/")
            if (page.canonical or not name.startswith(FROZEN)) and page.canonical != [expected]:
                errors.append(f"{name} expected one canonical URL {expected}, found {page.canonical}")
            sources[name] = urljoin(expected, page.base or ""), page.links
        elif file.suffix in (".css", ".mjs", ".js"):
            code = file.read_text(encoding="utf-8-sig")
            pattern = CSS if file.suffix == ".css" else MODULE
            links = [(code.count("\n", 0, m.start()) + 1, m[1]) for m in pattern.finditer(code)]
            sources[name] = d.BASE + quote(name), links

    # Check the names used in both directions by search.js.
    proofs = pages.get(d.SITE / "proofs.html")
    claims = pages.get(d.SITE / "claims.html")
    if not (proofs and claims and proofs.records and claims.records):
        errors.append("Missing proof or claim search records")
    else:
        names = {p["name"] for p in proofs.records}
        ids = {c["id"] for c in claims.records}
        for proof in proofs.records:
            if not proof.get("url"):
                errors.append(f"proofs.html {proof['name']} has no source URL")
            for claim in proof["claims"]:
                if claim not in ids:
                    errors.append(f"proofs.html {proof['name']} links to unknown claim {claim}")
        for claim in claims.records:
            for name in claim.get("lean", []):
                if name not in names:
                    errors.append(f"claims.html {claim['id']} links to unknown proof {name}")

    for name, (base, links) in sources.items():
        for line, url in links:
            try:
                error = resolve(base, url, pages, counts)
            except ValueError as exc:
                error = f"malformed URL ({exc})"
            if error:
                errors.append(f"{name}:{line} {error}  {url}")
    for error in errors:
        print(error, file=sys.stderr)
    print(f"{len(pages)} pages, {counts['site']} site references, "
          f"{counts['anchors']} HTML anchors, {counts['repository']} main references, "
          f"{len(errors)} errors")
    return int(bool(errors) or not pages)


if __name__ == "__main__":
    sys.exit(main())
