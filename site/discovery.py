"""The tags in the head of each page, for search engines, link previews and language models.

Pages written by hand get them from build_discovery.py. Pages written by a builder get them from that builder.
All of them call put(), so there is one place to change and nothing fights.

A tag that a page brings by its own hand is kept and never doubled. Only what is missing goes in, between two
markers. Every date comes from a registry or from a dated release, never from the clock. Standard library only.
"""
import html
import json
import re
from html.parser import HTMLParser
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
SITE = ROOT / "site"

NAME = "The Bounded Observer"
BASE = "https://thantiklermcirony.github.io/bounded-observer/"
PROFILE = "https://github.com/thantiklermcirony"
REPO = PROFILE + "/bounded-observer"
PAGE_OF = REPO + "/blob/main/"
FOLDER_OF = REPO + "/tree/main/"
RAW = "https://raw.githubusercontent.com/thantiklermcirony/bounded-observer/main/"

AUTHOR = "Daniel John Murray"
ORCID = "https://orcid.org/0009-0005-1794-5945"
MIT = "https://spdx.org/licenses/MIT"
CC_BY = "https://creativecommons.org/licenses/by/4.0/"

START, END = "<!-- discovery:start -->", "<!-- discovery:end -->"
BLOCK = re.compile(re.escape(START) + ".*?" + re.escape(END) + r"\r?\n?", re.S)

CARD = BASE + "media/share.png"
CARD_WORDS = "The Bounded Observer. An observer sends a signal across a night sky and receives its return."
PROGRAMME = ("A research programme about what a finite observer can infer from records. Its theorems have explicit "
             "premises. The connection between the motion of bodies and gravity remains open.")
MADE = ("Daniel John Murray set the questions and the framework. Claude assisted with the original proofs, code, "
        "illustrations and manuscripts. OpenAI Codex assisted with the later research, manuscripts, code, formal proofs, audit and presentation. "
        "The author is responsible for the claims. These are research materials awaiting independent review.")

# ---------------------------------------------------------------- dates, without a clock

DAY = r"20\d\d-\d\d-\d\d"
MONTHS = "January February March April May June July August September October November December".split()


def releases(prefix=""):
    """The dated folders in papers/ whose names begin like this, the newest last."""
    dated = [p for p in (ROOT / "papers").iterdir() if p.is_dir() and re.fullmatch(re.escape(prefix) + ".*-" + DAY, p.name)]
    return sorted(dated, key=lambda p: (p.name[-10:], p.name))


LAW = releases("one-law")[-1]           # the folder of the One Law release
RELAY_DAY = "2026-12-30"  # Keep the R363–R451 release date.
FEEDBACK_DAY = "2026-12-31"
FEEDBACK = "papers/relay-2026-12-31/"
STUDIES = "registry/studies-R412-R500.json"
PATHS_DAY = "2027-01-01"
PATHS = "papers/relay-2027-01-01/"
PATH_STUDIES = "registry/studies-R501-R545.json"
FLAGS_DAY = "2027-01-01"
FLAGS = "papers/relay-2027-01-01b/"
FLAG_STUDIES = "registry/studies-R546-R553.json"
CAPACITY = "papers/relay-2027-01-02/"
CAPACITY_DAY = "2027-01-02"
CAPACITY_STUDIES = "registry/studies-R554-R570.json"
SCALES = "papers/scales-2027-01-02/"
SCALES_DAY = "2027-01-02"
SCALES_DRAFT = SCALES + "Draft-R572/"
SCALES_PDF = SCALES_DRAFT + "paper/One-Scale-Per-Vertex.pdf"
SCALES_STUDIES = "registry/studies-R572.json"
SCALES_REVIEW = "papers/Bounded-Observer-R572-review.zip"
RETURNS = "papers/returns-2027-01-02/"
RETURNS_DAY = "2027-01-02"
RETURNS_DRAFT = RETURNS + "Draft-R574/"
ODDS_DRAFT = RETURNS + "Draft-R573/"
RETURNS_PDF = RETURNS_DRAFT + "paper/Five-Ticks.pdf"
ODDS_PDF = ODDS_DRAFT + "paper/Four-Bits-and-a-Ruler.pdf"
RETURNS_STUDIES = "registry/studies-R574.json"
RETURNS_REVIEW = "papers/Bounded-Observer-R574-review.zip"
ODDS_REVIEW = "papers/Bounded-Observer-R573-review.zip"
READER = "papers/reader-2027-01-03/"
READER_DAY = "2027-01-03"
ROOM_DRAFT = READER + "Draft-R600/"
SIGNS_DRAFT = READER + "Draft-R601/"
ROOM_PDF = READER + "R600-paper/A-Room-for-a-Record.pdf"
READER_STUDIES = "registry/studies-R601.json"
NEWEST = max(releases()[-1].name[-10:], PATHS_DAY, FLAGS_DAY, CAPACITY_DAY, SCALES_DAY, RETURNS_DAY, READER_DAY)


def days_in(text):
    """Each day that a text names, as 2026-12-17 or as 17 December 2026."""
    days = set(re.findall(rf"\b{DAY}\b", text))
    for d, month, y in re.findall(rf"\b(\d{{1,2}}) ({'|'.join(MONTHS)}) (20\d\d)\b", text):
        days.add(f"{y}-{MONTHS.index(month) + 1:02}-{int(d):02}")
    return days


def newest_day(*texts):
    """The newest day that the texts name, but none after the newest release. None if they name no day."""
    return max((d for text in texts for d in days_in(text) if d <= NEWEST), default=None)


def in_words(day):
    """2026-12-17 as 17 December 2026."""
    y, m, d = day.split("-")
    return f"{int(d)} {MONTHS[int(m) - 1]} {y}"


# What each page shows, and so when it last changed. A page that is not here gets no date.
SHOWS = {
    "index.html": ["registry/claims.json", "registry/branches.json"],
    "project.html": ["registry/branches.json"],
    "labs.html": ["registry/branches.json"],
    "papers.html": ["registry/publications.json"],
    "evidence.html": ["registry/atlas.csv"],
}


def changed(page):
    """The day of the newest registry entry or release that the page shows, or None."""
    if re.match(r"^records/Inside-R(?:18[2-9]|19[0-9]|2[0-2][0-9]|23[0-6])/",page):
        return "2026-12-26"
    study = re.match(r"^records/(?:Inside|Draft|Three-observers|Source)-R(\d+)/", page)
    if study and 237 <= int(study[1]) <= 333:
        return "2026-12-28"
    if study and 334 <= int(study[1]) <= 362:
        return "2026-12-29"
    if page.startswith("records553/") or page == "records553.html":
        return FLAGS_DAY
    if page in {
        "index.html", "project.html", "proofs.html", "papers.html", "labs.html",
        "history.html", "records.html", "signs601.html", "room600.html",
    }:
        return READER_DAY
    if page in {"claims.html", "records570.html"}:
        return CAPACITY_DAY
    if page.startswith("records545/") or page == "records545.html":
        return PATHS_DAY
    if page.startswith("records500/") or page == "records500.html" or (study and 452 <= int(study[1]) <= 500):
        return FEEDBACK_DAY
    if (study and 363 <= int(study[1]) <= 451) or page == "rescue-window.html":
        return RELAY_DAY
    if re.match(r"^records/Inside-R(?:11[7-9]|1[2-5][0-9]|16[01])/",page) or page in {"ida.html","ida-lab.html","ida-return.html","ida-silence.html"}:
        return "2026-12-25"
    if re.match(r"^records/Inside-R[0-9]+/",page):
        return "2026-12-24"
    if re.match(r"^records/R(?:4[1-9]|[5-9][0-9]|10[01])/",page):
        return "2026-12-24"
    if page.startswith(("records/Inside-Store/","records/Inside-Pace/","records/Inside-Delay/","records/Inside-Absorption/")):
        return "2026-12-23"
    if page.startswith("records/"):
        return "2026-12-22"
    if page == "observer.html":
        return "2026-12-25"
    if page in {"echo.html","perspective.html"}:
        return "2026-12-18"
    if page in PAPERS:
        return LAW.name[-10:]
    return newest_day(*((ROOT / source).read_text(encoding="utf-8") for source in SHOWS.get(page, [])))


# ---------------------------------------------------------------- what the pages are about

# The pages that move. They are copies from the release and bring no description of their own. Each belongs to a paper:
# "file" is its name in the release, and "read" its folder in site/read/, where build_reading.py makes a page of it.
# A search result shows about 160 characters of a description, so the caveat has to stand within them.
PAPERS = {
    "one-law.html": {
        "file": "THE_ONE_LAW", "read": "the-one-law",
        "paper": "The One Law: a candidate theory of everything, in form, from inside",
        "title": "The One Law: a candidate theory of everything, in form, from inside",
        "description": "A candidate theory of everything, in form, not peer reviewed. One sentence about round trips holds "
                       "exactly for finite quantum records, as Lean 4 has checked.",
        "keywords": ["quantum foundations", "reconstruction of quantum theory", "finite-dimensional quantum mechanics",
                     "positive-definite functions", "trace identities", "indistinguishable particles", "Born rule derivation",
                     "Tomita-Takesaki modular theory", "thermal time", "arrow of time", "linearised gravity",
                     "Einstein equation from entropy", "observer", "Lean 4", "machine-checked proof"],
    },
    "what-a-loop-leaves.html": {
        "file": "WHAT_A_LOOP_LEAVES", "read": "what-a-loop-leaves",
        "paper": "What a loop leaves over",
        "title": "What a loop leaves over · " + NAME,
        "description": "Go out, come back, compare. One number is left: its size is evidence, its angle is a turn. Tried on "
                       "yeast, water and music, failures shown. Not peer reviewed.",
        "keywords": ["arrow of time", "cross-ratio", "Moebius transformation", "trace-determinant plane", "tipping points",
                     "critical slowing down", "early warning signals", "saddle-node bifurcation"],
    },
    "one-loop.html": {
        "file": "ONE_LOOP", "read": "one-loop",
        "paper": "One loop",
        "title": "Is any run the first? · " + NAME,
        "description": "Does each run of a quantum computer start fresh? Not on the first 21 qubits checked. Seven blind "
                       "predictions: 3 failed, 2 passed, 2 untested. Not peer reviewed.",
        "keywords": ["quantum processors", "memory between runs", "defects beside a qubit", "blind test"],
    },
}


def person():
    return {"@type": "Person", "@id": ORCID, "name": AUTHOR, "sameAs": [ORCID, PROFILE]}


def file_at(address, kind):
    return {"@type": "MediaObject", "encodingFormat": kind, "contentUrl": address}


def paper(page):
    """The paper that a moving page belongs to. Its home is its reading page, or GitHub as long as there is none."""
    info, folder = PAPERS[page], LAW.relative_to(ROOT).as_posix()
    text, pdf, read = f"{folder}/{info['file']}.md", info["file"] + ".pdf", f"read/{info['read']}/"
    home = BASE + read if (SITE / read / "index.html").exists() else PAGE_OF + text
    pdf = BASE + read + pdf if (SITE / read / pdf).exists() else RAW + f"{folder}/{pdf}"
    return {
        "@type": "ScholarlyArticle",
        "@id": home,
        "headline": info["paper"],
        "author": person(),
        "datePublished": LAW.name[-10:],
        "creativeWorkStatus": "Working paper, not peer reviewed",
        "creditText": MADE,
        "license": CC_BY,
        "copyrightNotice": "Text and figures CC BY 4.0. What is made from the data of others keeps their licence: "
                           + PAGE_OF + folder + "/NOTICE.md",
        "isAccessibleForFree": True,
        "inLanguage": "en",
        "keywords": info["keywords"],
        "url": home,
        "encoding": [file_at(pdf, "application/pdf"), file_at(RAW + text, "text/markdown")],
    }


def registry(name):
    return json.loads((ROOT / "registry" / name).read_text(encoding="utf-8"))


def special(page):
    """What a page says about itself beyond the plain things."""
    if page in PAPERS:
        return {"mainEntity": paper(page)}
    if page == "project.html":
        return {"@type": "CollectionPage", "hasPart": [
            {"@type": "CreativeWork", "name": b["title"], "abstract": b["question"], "url": PAGE_OF + b["landing"]}
            for b in registry("branches.json")["branches"]]}
    if page in {"room600.html", "signs601.html"}:
        study = ROOM_DRAFT if page == "room600.html" else SIGNS_DRAFT
        return {"isBasedOn": PAGE_OF + study + "README.md",
                "citation": [PAGE_OF + READER + "README.md", PAGE_OF + "proofs/relay601.md"]}
    if page == "papers.html":
        return {"@type": "CollectionPage", "hasPart": [
            {"@type": "ScholarlyArticle", "headline": p["title"], "author": {"@type": "Person", "@id": ORCID, "name": AUTHOR},
             "datePublished": p["submitted_on"], "creativeWorkStatus": "Working preprint, not peer reviewed", "license": CC_BY,
             "url": PAGE_OF + p["pdf_path"] if p["submission_status"] == "REMOVED" else p["ssrn_url"], "encoding": file_at(RAW + p["pdf_path"], "application/pdf")}
            for p in registry("publications.json")["publications"]]}
    if page == "evidence.html":
        return {"@type": "CollectionPage", "mainEntity": {
            "@type": "Dataset", "name": "The atlas of earlier claims", "creator": person(), "license": CC_BY, "isAccessibleForFree": True,
            "description": "The earlier claims of The Bounded Observer, one row for each work: what is bounded, which chart applies, "
                           "how the claim stands, what would move it, and the last result.",
            "distribution": {"@type": "DataDownload", "encodingFormat": "text/csv", "contentUrl": RAW + "registry/atlas.csv"}}}
    if page == "library.html":
        return {"@type": "CollectionPage", "mainEntity": {
            "@type": "Dataset", "name": "Inventory of earlier research, 13 September 2026", "creator": person(), "isAccessibleForFree": True,
            "description": "Titles, identifiers, standing, tests and source links of the earlier manuscripts and predictions of the "
                           "programme, as they were on 13 September 2026. The works themselves keep their own licences.",
            "distribution": {"@type": "DataDownload", "encodingFormat": "application/json", "contentUrl": BASE + "library-data.json"}}}
    if page == "records570.html":
        return {"@type": "CollectionPage", "hasPart": [
            {"@type": "DigitalDocument", "name": "R554–R570 study file index",
             "encodingFormat": "application/json", "url": RAW + CAPACITY_STUDIES},
            {"@type": "DigitalDocument", "name": "R570 · Collective records and initialized memory",
             "creativeWorkStatus": "Research draft", "url": PAGE_OF + CAPACITY + "Draft-R570/Scale.md"},
            {"@type": "DigitalDocument", "name": "R554–R570 study guide",
             "url": PAGE_OF + CAPACITY + "R554-R570.md"},
            {"@type": "DigitalDocument", "name": "R554–R570 Lean coverage",
             "url": PAGE_OF + "proofs/relay554.md"}]}
    if page == "records553.html":
        return {"@type": "CollectionPage", "hasPart": [
            {"@type": "DigitalDocument", "name": "R546–R553 study file index",
             "encodingFormat": "application/json", "url": RAW + FLAG_STUDIES},
            {"@type": "DigitalDocument", "name": "R553 · What survives when a label is erased?",
             "creativeWorkStatus": "Research draft", "url": PAGE_OF + FLAGS + "Draft-R553/Flags.md"},
            {"@type": "DigitalDocument", "name": "R546–R553 · Study guide",
             "creativeWorkStatus": "Research draft", "url": PAGE_OF + FLAGS + "R546-R553.md"},
            {"@type": "DigitalDocument", "name": "R546–R553 · Lean proof guide",
             "url": PAGE_OF + "proofs/relay546.md"}]}
    if page == "records545.html":
        return {"@type": "CollectionPage", "hasPart": [
            {"@type": "DigitalDocument", "name": "R501–R545 study file index",
             "encodingFormat": "application/json", "url": RAW + PATH_STUDIES},
            {"@type": "DigitalDocument", "name": "R545 · Which futures have the records already decided?",
             "creativeWorkStatus": "Research draft", "url": PAGE_OF + PATHS + "Draft-R545/Paths.md"}]}
    if page == "records500.html":
        return {"@type": "CollectionPage", "hasPart": [
            {"@type": "DigitalDocument", "name": "R412–R500 study file index",
             "encodingFormat": "application/json", "url": RAW + STUDIES},
            {"@type": "DigitalDocument", "name": "R500 · Feedback after the guess",
             "creativeWorkStatus": "Research draft", "url": PAGE_OF + FEEDBACK + "Draft-R500/Feedback.md"}]}
    if page == "labs.html":
        return {"@type": "CollectionPage"}
    if page == "ida-lab.html":
        return {"@type":"WebPage", "mainEntity":{
            "@type":"WebApplication", "name":"IDA · Recoverability Lab",
            "applicationCategory":"EducationalApplication", "operatingSystem":"Web browser",
            "description":"Compare an independent visual task with the signal history. A separate archived EEG check tests the signal calculation. No clinical benefit is established.",
            "url":BASE+"ida-lab.html", "author":person()}}
    if page == "ida.html":
        return {"@type":"CollectionPage", "mainEntity":{
            "@type":"ResearchProject", "name":"IDA · I Develop Awareness",
            "description":"Open hypotheses about optional support, lasting function and the limits of finite follow-up. Synthetic examples only. No clinical benefit has been established.",
            "url":BASE+"ida.html", "founder":person(),
            "subjectOf":[{"@type":"WebApplication","name":"IDA · Recoverability Lab","url":BASE+"ida-lab.html"},
                         {"@type":"DigitalDocument","name":"IDA questions and tests","url":BASE+"ida-research.json"},
                         {"@type":"DigitalDocument","name":"IDA research brief","url":BASE+"ida-brief.pdf"}]}}
    return {}


# ---------------------------------------------------------------- the tags

class Own(HTMLParser):
    """The tags that a head brings by its own hand."""

    def __init__(self, head):
        super().__init__(convert_charrefs=True)
        self.title, self.meta, self.canonical, self.data, self.inside = "", {}, None, False, None
        self.feed(head)

    def handle_starttag(self, tag, attrs):
        a = {k: v or "" for k, v in attrs}
        self.inside = tag
        if tag == "meta":
            self.meta[(a.get("property") or a.get("name") or "").lower()] = a.get("content", "")
        elif tag == "link" and a.get("rel", "").lower() == "canonical":
            self.canonical = a.get("href")
        elif tag == "script" and a.get("type", "").lower() == "application/ld+json":
            self.data = True

    def handle_endtag(self, tag):
        self.inside = None

    def handle_data(self, data):
        if self.inside == "title":
            self.title += data


def halves(text, page):
    """The page without its block, in two parts: up to the end of the head, and the rest."""
    bare = BLOCK.sub("", text)
    end = re.search(r"</head\s*>", bare, re.I)
    if START in bare or END in bare or not end:
        raise SystemExit(f"{page}: there is no </head>, or one of the two markers has lost the other.")
    return bare[:end.start()], bare[end.start():]


def address(page):
    """The address of a page, given as a path inside site/. An index page is named by its folder."""
    return BASE + re.sub(r"(^|/)index\.html$", r"\1", page)


def tags(page, head):
    own, lines = Own(head), []

    def meta(kind, key, value):
        """Add the tag if the page has none of its own. Give back what holds."""
        if key in own.meta:
            return own.meta[key]
        if value:
            lines.append(f'<meta {kind}="{key}" content="{html.escape(value, quote=True)}">')
        return value

    info = PAPERS.get(page, {})
    description = meta("name", "description", info.get("description"))
    meta("name", "author", AUTHOR)
    url = own.canonical or address(page)
    if not own.canonical:
        lines.append(f'<link rel="canonical" href="{url}">')
    if page == "index.html":
        lines.append(f'<link rel="alternate" type="text/plain" title="A guide for language models" href="{BASE}llms.txt">')

    if page in {"index.html", "proofs.html", "papers.html", "labs.html", "signs601.html", "room600.html"}:
        lines.append(f'<link rel="related" type="application/json" title="Study files and checks for R575–R601" href="{RAW}{READER_STUDIES}">')
    if page in {"index.html", "proofs.html", "papers.html", "records570.html"}:
        lines.append(f'<link rel="related" type="application/json" title="Study files and checks for R554–R570" href="{RAW}{CAPACITY_STUDIES}">')
    if page in {"index.html", "proofs.html", "papers.html"}:
        lines.append(f'<link rel="related" type="application/json" title="Study files and checks for R573–R574" href="{RAW}{RETURNS_STUDIES}">')
        lines.append(f'<link rel="related" type="application/json" title="Study files and checks for R572" href="{RAW}{SCALES_STUDIES}">')
        lines.append(f'<link rel="related" type="application/json" title="Study files and checks for R571" href="{RAW}registry/studies-R571.json">')
        lines.append(f'<link rel="related" type="application/json" title="Study files and checks for R546–R553" href="{RAW}{FLAG_STUDIES}">')
        lines.append(f'<link rel="related" type="application/json" title="Study files and checks for R501–R545" href="{RAW}{PATH_STUDIES}">')
    if page in {"index.html", "records500.html", "proofs.html", "papers.html"}:
        lines.append(f'<link rel="related" type="application/json" title="Study files and checks for R412–R500" href="{RAW}{STUDIES}">')

    meta("property", "og:site_name", NAME)
    meta("property", "og:type", "website")
    meta("property", "og:locale", "en_GB")
    meta("property", "og:url", url)
    title = meta("property", "og:title", info.get("title") or own.title.strip())
    short = meta("property", "og:description", description)
    image = meta("property", "og:image", CARD)
    words = None
    if image == CARD:
        meta("property", "og:image:width", "1200")
        meta("property", "og:image:height", "630")
        words = meta("property", "og:image:alt", CARD_WORDS)
    meta("name", "twitter:card", "summary_large_image")
    meta("name", "twitter:title", title)
    meta("name", "twitter:description", short)
    meta("name", "twitter:image", image)
    meta("name", "twitter:image:alt", words)

    if not own.data:
        data = front(description) if page == "index.html" else {
            "@type": "WebPage", "@id": url, "url": url, "name": title, "description": description, "inLanguage": "en",
            "author": person(), "isPartOf": {"@type": "WebSite", "@id": BASE + "#website", "name": NAME, "url": BASE},
            "dateModified": changed(page), **special(page)}
        data = {"@context": "https://schema.org", **{key: value for key, value in data.items() if value}}
        data = json.dumps(data, ensure_ascii=False, indent=1).replace("<", "\\u003c")
        lines += ['<script type="application/ld+json">', data, "</script>"]
    return "\n".join(lines)


def front(description):
    """The front page stands for the site, the programme and the person who founded it."""
    main = paper("one-law.html")
    return {"@graph": [
        {"@type": "WebSite", "@id": BASE + "#website", "url": BASE, "name": NAME, "description": description, "inLanguage": "en",
         "dateModified": changed("index.html"), "author": {"@id": ORCID}, "about": {"@id": BASE + "#project"}, "license": CC_BY},
        {"@type": "ResearchProject", "@id": BASE + "#project", "name": NAME, "url": BASE, "description": PROGRAMME,
         "founder": {"@id": ORCID}, "sameAs": [REPO],
         "knowsAbout": ["quantum foundations", "reconstruction of quantum theory", "observer", "arrow of time", "emergent gravity",
                        "tipping points", "critical slowing down", "formal verification", "Lean 4"],
         "subjectOf": [
             {key: main[key] for key in ("@type", "@id", "headline", "datePublished", "creativeWorkStatus", "url")}
             | {"author": {"@id": ORCID}},
             {"@type": "DigitalDocument", "name": "Six gas histories and three sign comparisons · R601",
              "creativeWorkStatus": "Numerical study for review", "dateModified": READER_DAY,
              "url": PAGE_OF + SIGNS_DRAFT + "README.md", "subjectOf": BASE + "signs601.html"},
             {"@type": "DigitalDocument", "name": "A Room for a Record · R600",
              "creativeWorkStatus": "Research draft for review", "dateModified": READER_DAY,
              "url": PAGE_OF + ROOM_DRAFT + "README.md", "subjectOf": BASE + "room600.html",
              "encoding": file_at(RAW + ROOM_PDF, "application/pdf")},
             {"@type": "DigitalDocument", "name": "Five ticks · R574",
              "creativeWorkStatus": "Research draft for review", "dateModified": RETURNS_DAY,
              "url": PAGE_OF + RETURNS_DRAFT + "Monitor.md", "encoding": file_at(RAW + RETURNS_PDF, "application/pdf")},
             {"@type": "DigitalDocument", "name": "Four bits and a ruler · R573",
              "creativeWorkStatus": "Research draft for review", "dateModified": RETURNS_DAY,
              "url": PAGE_OF + ODDS_DRAFT + "README.md", "encoding": file_at(RAW + ODDS_PDF, "application/pdf")},
             {"@type": "DigitalDocument", "name": "One scale per vertex · R572",
              "creativeWorkStatus": "Research draft for review", "dateModified": SCALES_DAY,
              "url": PAGE_OF + SCALES + "README.md", "encoding": file_at(RAW + SCALES_PDF, "application/pdf")},
             {"@type": "DigitalDocument", "name": "The Missing Record · R571",
              "creativeWorkStatus": "Research draft for review", "url": PAGE_OF + "papers/marks-2027-01-02/README.md"},
             {"@type": "CollectionPage", "name": "What can one sample remember? · R554–R570",
              "url": BASE + "records570.html", "dateModified": CAPACITY_DAY},
             {"@type": "CollectionPage", "name": "What survives when a label is erased? · R546–R553",
              "url": BASE + "records553.html", "dateModified": FLAGS_DAY},
             {"@type": "DigitalDocument", "name": "Upstream software contributions",
              "url": PAGE_OF + "branches/computing/Contributions.md"},
             {"@type": "CollectionPage", "name": "Comparisons and prediction · R501–R545",
              "url": BASE + "records545.html", "dateModified": PATHS_DAY},
             {"@type": "CollectionPage", "name": "Finite quantum records and feedback · R452–R500",
              "url": BASE + "records500.html", "dateModified": FEEDBACK_DAY},
             {"@type": "ScholarlyArticle", "author": {"@id": ORCID}, "url": BASE + "rescue-window.html",
              "headline": "Finite rescue windows in NRF2-active cancer: an exact relation between recovery and commitment",
              "creativeWorkStatus": "Article accepted for publication in Advances in Redox Research",
              "description": "The prediction about recovery in cells awaits testing."}]},
        person() | {"givenName": "Daniel John", "familyName": "Murray", "jobTitle": "Independent Researcher",
                    "workLocation": {"@type": "Place", "name": "Melbourne, Australia"},
                    "identifier": {"@type": "PropertyValue", "propertyID": "ORCID", "value": ORCID.rsplit("/", 1)[1]}},
    ]}


def put(text, page):
    """The page with its block of tags just before </head>. Doing it twice changes nothing."""
    before, after = halves(text, page)
    line = "\r\n" if "\r\n" in text else "\n"
    if not before.endswith("\n"):
        before += line
    return before + f"{START}\n{tags(page, before)}\n{END}\n".replace("\n", line) + after
