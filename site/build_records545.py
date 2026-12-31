"""Generate the R501–R545 directory and linked model pages. Standard library, Python 3.11+."""
from __future__ import annotations

import argparse
import html
import json
from pathlib import Path
import posixpath
import re
import sys
from urllib.parse import quote, unquote, urlsplit

sys.dont_write_bytecode = True
COLLECTION = "papers/relay-2027-01-01"
GROUPS = (
    (542, 545, "Which parts can keep a record, and what can it predict?"),
    (536, 541, "How long can a reader trust a clock or a sample?"),
    (532, 535, "Who chose the questions and kept the answers?"),
    (525, 531, "When does agreement prove a shared past?"),
    (519, 524, "How can an observer identify a system or a clock?"),
    (513, 518, "Can another reader reuse the comparison?"),
    (507, 512, "How can a reader test its own instruments?"),
    (501, 506, "What can separate readings miss?"),
)
NOTES = {
    501: "A spin and three classical bits agree in the specified two-read tests. Insert a reading, discard the result and compare again.",
    502: "Separate what can be learned from the order of events from what needs an independent clock in a quantum Markov model.",
    503: "Two laboratories agree on their local comparisons. Check whether a shared reference settles a question about the pair.",
    504: "A copier and a reversible device can give identical bit histories. Test whether a second, incompatible distinction survives.",
    505: "A single real two-level system can hide a coefficient of the motion. Bring in a second system and repeat the sign readings.",
    506: "Add a moving reference. Which laws for real matrices remain consistent when the old records must keep their predictions?",
    507: "Test the part of a memory occupied by the available preparations. An unused level can change the conclusion.",
    508: "Determine what calibration fixes about the two branches of a comparison that keeps just one output. This short note has a numerical check.",
    509: "Compare two inputs, keep the sign and one survivor, then put that survivor through the same procedure again.",
    510: "Under the paper’s assumptions, one normalized reference gives the same mean sign against every input. Find it by comparing a record with itself.",
    511: "Ask whether independently prepared pairs span the joint space accessible to a specified family of measurements.",
    512: "A motion or the comparison itself could leave information outside the familiar probes. Test both possibilities with further readings.",
    513: "On a four-site network, ask whether a pairwise comparison keeps its meaning when either partner changes.",
    514: "A repeated test can miss a change to the surviving record. Introduce a third independently prepared input.",
    515: "Distinguish the number of answers on a screen from the number of classical labels needed to simulate later answers.",
    516: "Change the instrument and regroup the same records. Which future comparisons still have a fixed answer?",
    517: "Compare three copies after zero, one and two steps. How often do the two successive signs differ?",
    518: "A device can reflect a direction that earlier comparisons missed. Test how a common reference constrains that freedom.",
    519: "Averages for every sequence of two operations can agree. Track which trials shared the same starting label.",
    520: "Two links can agree indefinitely if their settings change every five uses. A sixth use in one setting can separate them.",
    521: "Two readers have different views of one apparatus. Which conclusions persist if the apparatus itself can change?",
    522: "Split a tick into three steps. In the stated model, increasing the partner from two to three levels makes room for a hidden counter.",
    523: "Put preparations, comparisons and memory inside the same finite model and ask what the observer can say about its clock.",
    524: "Does the display show the answer or does a change in the display give it? Keep the questions alongside the readings.",
    525: "Hold one route fixed and vary the other outcomes. Test when the same flash must have the same probability.",
    526: "A single win rate can hide different error patterns. Optimize a cycle of binary measurements on a fixed pair of qubits.",
    527: "Two isolated readers see fresh questions after a source makes a choice. Could either reader have forgotten that choice?",
    528: "Compare a stored answer with direct access to quantum memory when two readers must coordinate without conferring.",
    529: "Three answers can look fair separately even if they are copies of one coin. Change which combinations the readers must report.",
    530: "Choose the message after preparing the readers, remove the writer and count the memory used by the verifier too.",
    531: "Only one of three readers sees a question about a given bit. Determine when their answers imply a common answer sheet.",
    532: "Let the source preparing the record influence the choice of questions. How much can perfect agreement then establish?",
    533: "Compare a model for generating fair questions with public single-ion data. The exact fairness check and two controls missed their targets.",
    534: "Quantify how much advance knowledge of the questions can imitate success, then compare a final interference test.",
    535: "A reader may copy the question and erase the evidence before comparison. Which records must survive for the test to work?",
    536: "A finite cycle can reproduce a specified finite tree of tests. Examine which observations can support a lasting distinction between before and after.",
    537: "In an eight-stage reversible model, let a separate reader keep the verdict and watch what it costs to return to the start.",
    538: "Count two kinds of excitation without knowing their energy gaps. Access to an earlier unmeasured record can make the ratio identifiable.",
    539: "Follow a record from its source into a reader. Then ask what the reader’s answers reveal about its own limits.",
    540: "Thirteen reports can inherit one common limitation. How much can checking only a sample establish about the whole set?",
    541: "Ask a reversible selector to support a fair test for every stationary state. At minimum connectivity its inspection lists must form a cycle in this model.",
    542: "Three readers can hold a joint message even when every pair has the same state for every message. Try recovering it without a shared clock.",
    543: "A storage requirement can force a common local spectrum under specified assumptions. See how interactions can spoil the inference.",
    544: "Two 27-level devices agree on fifteen complex readings. Four additional comparisons distinguish whether three parts can work together.",
    545: "The exact comparison table fixes every future rate precisely when each order’s latest path lies in the real span of its earlier paths. One example fixes the third rate at 50% while allowing any fourth rate.",
}


def esc(text):
    return html.escape(str(text), quote=True)


def link(url, label, style=""):
    klass = f' class="{style}"' if style else ""
    return f'<a{klass} href="{esc(url)}">{esc(label)}</a>'


class Edition:
    def __init__(self, root, end, discovery, nav):
        self.root = root
        self.end = end
        self.d = discovery
        self.nav = nav
        self.index = f"registry/studies-R501-R{end}.json"
        self.folder = f"records{end}"
        self.page = self.folder + ".html"

    def file(self, name):
        path = self.root / name
        if not path.is_file() or not path.resolve().is_relative_to(self.root):
            raise ValueError(f"Missing or invalid release file {name}")
        return path

    def gh(self, path):
        self.file(path)
        return self.d.PAGE_OF + quote(path, safe="/")

    def rows(self):
        data = json.loads(self.file(self.index).read_text(encoding="utf-8-sig"))
        ids = [f"R{i}" for i in range(501, self.end+1)]
        if data["schema"] != 1 or [row["id"] for row in data["studies"]] != ids:
            raise ValueError("Expected a complete chronological study index")
        return {int(r["id"][1:]): r for r in data["studies"]}

    def assets(self, i, row):
        where = row["working_directory"]
        if where != f"{COLLECTION}/Draft-R{i}":
            raise ValueError(f"Unexpected study path {where}")
        models = [self.file(posixpath.normpath(posixpath.join(where, name)))
                  for name in row["visualizations"]]
        for page in models:
            rel = page.relative_to(self.root).as_posix()
            if not (rel.startswith(where+"/") or rel.startswith(COLLECTION+f"/R{i}-")):
                raise ValueError(f"Unexpected visualization path {rel}")
        pdfs = [self.file(name) for name in row["pdfs"]]
        if any(not p.relative_to(self.root).as_posix().startswith(COLLECTION+f"/R{i}-") for p in pdfs):
            raise ValueError(f"Unexpected PDF path for R{i}")
        if len(models) > 1 or len(pdfs) > 1 or any("private" in p.name.lower() for p in models+pdfs):
            raise ValueError(f"Choose between multiple files for R{i}")
        return tuple(seq[0].relative_to(self.root).as_posix() if seq else None for seq in (models, pdfs))

    def model(self, i, row, path):
        """Keep the calculation intact. Only change navigation, metadata and local file links."""
        text = self.file(path).read_text(encoding="utf-8-sig")
        scripts = re.compile(r"<script\b.*?</script\s*>", re.I | re.S)
        # This one model switches paper links when its case selector changes.
        if i == 512:
            for paper in ("Clocks.md", "Spectator.md"):
                self.file(row["working_directory"]+"/"+paper)
            prefix = "el('link').href='Draft-R512/'+link"
            if text.count(prefix) != 1:
                raise ValueError("Review dynamic paper links in R512")
            text = text.replace(prefix, prefix.replace("Draft-R512/", self.d.PAGE_OF+row["working_directory"]+"/"))
        original = scripts.findall(text)

        def rewrite(m):
            url = html.unescape(m[2])
            u = urlsplit(url)
            if not u.path or u.scheme or u.netloc:
                return m[0]
            target = posixpath.normpath(posixpath.join(posixpath.dirname(path), unquote(u.path)))
            if not target.startswith("papers/"):
                raise ValueError(f"Unexpected relative link in {path} to {target}")
            new = (self.d.FOLDER_OF + quote(target, safe="/")
                   if (self.root / target).is_dir() else self.gh(target))
            return 'href="' + esc(new + url[len(u.path):]) + '"'

        text = re.sub(r"""href=(["'])([^'"]*)\1""", rewrite, text, flags=re.I)
        if not re.search(r"</head\s*>", text, re.I):
            text = re.sub(r"<html\b[^>]*>", r"\g<0>\n<head>", text, count=1, flags=re.I)
            text = re.sub(r"</style>", r"</style>\n</head>", text, count=1, flags=re.I)
        if not re.search(r"<body\b", text, re.I):
            text = text.replace("</head>", "</head>\n<body>", 1)
        if not re.search(r"</body\s*>", text, re.I):
            text = re.sub(r"</html>\s*$", "", text, flags=re.I).rstrip() + "\n</body></html>"
        if not re.search(r"""<meta\b[^>]*name=["']description["']""", text, re.I):
            text = text.replace("</head>", f'<meta name="description" content="{esc(NOTES[i])}">\n</head>', 1)
        links = [(f"../{self.page}#R{i}", f"← R{i} in the directory"),
                 (self.gh(row["guide"]), "Study guide"), (self.gh(path), "Original code")]
        menu = ('<div role="navigation" aria-label="Study links" style="display:flex;flex-wrap:wrap;'
                'gap:4px 20px;padding:10px 4%;background:#123f38;margin-bottom:12px;font:500 15px/1.6 system-ui">'
                + "".join(f'<a style="color:white;text-decoration:underline;text-underline-offset:3px" '
                          f'href="{esc(u)}">{esc(label)}</a>' for u, label in links) + "</div>")
        text = re.sub(r"<body\b[^>]*>", lambda m: m[0]+"\n"+menu+"\n", text, count=1, flags=re.I)
        if not original or scripts.findall(text) != original or menu not in text:
            raise ValueError(f"Check scripts and navigation for R{i}")
        name = f"{self.folder}/R{i}.html"
        return name, self.d.put(text, name).rstrip()+"\n"

    def article(self, i, row, model, pdf):
        ident = row["id"]
        base = row["working_directory"] + "/"
        title = self.file(row["guide"]).read_text("utf-8-sig").splitlines()[0].lstrip("# ").strip()
        title = re.sub(r"^R\d+\s*·\s*", "", title)
        menu = []
        if i == 545:
            menu.append(link(self.gh(base+"Paths.md"), "Main theorem"))
        if model:
            menu.append(link(f"{self.folder}/{ident}.html", "Try the model →", "try"))
        if pdf:
            menu.append(link(self.gh(pdf), "Short paper (PDF)"))
        if row["overview"] != row["guide"]:
            menu.append(link(self.gh(row["overview"]), "Overview"))
        menu.append(link(self.gh(row["receipt"]), "Calculation output" if i == 508 else "Replay log"))
        for receipt in row.get("additional_receipts", []):
            menu.append(link(self.gh(receipt), "Data replay" if i == 533 else "Additional checks"))
        papers = sorted(row["papers"], key=lambda p: i == 545 and p["paper"] != "Paths.md")
        docs = "".join(f'<li>{link(self.gh(base+p["paper"]), p["title"])}</li>' for p in papers)
        proofs = []
        for p in row["formal"]:
            names = ", ".join(p["targets"])
            proofs.append(f'<li>{link(self.gh(base+p["source"]),p["source"])} · '
                          f'{link(self.gh(base+p["axiom_report"]),"Report")}<small>{esc(names)}</small></li>')
        checks = "".join(f'<li>{link(self.gh(base+p["source"]),p["source"])} · '
                         f'{link(self.gh(base+p["expected"]),"Output")}</li>' for p in row["calculations"])
        if model:
            checks += f'<li>{link(self.gh(model),"Model source")}</li>'
        return f'''<article id="{ident}" data-kind="{"model" if model else ""} {"pdf" if pdf else ""}">
<a class="serial" href="#{ident}" aria-label="Link to study {ident}">{ident}</a>
<div><h3>{link(self.gh(row["guide"]),title)}</h3><p>{esc(NOTES[i])}</p>
<div class="go">{"".join(menu)}</div>
<details><summary>Read the papers and check the work</summary>
<div class="files"><div><h4>Study documents</h4><ul><li>{link(self.gh(row["guide"]),"Study guide")}</li>{docs}</ul></div>
<div><h4>Lean components</h4>{'<ul>'+"".join(proofs)+'</ul>' if proofs else '<p>No named components listed.</p>'}</div>
<div><h4>Calculations</h4><ul>{checks}</ul>{link(self.d.FOLDER_OF+base,"All study files")}</div></div>
</details></div></article>'''

    def render(self, rows):
        groups, shortcuts, cards, pages = [], [], {}, {}
        for i, row in rows.items():
            model, pdf = self.assets(i, row)
            if model:
                name, content = self.model(i, row, model)
                pages[name] = content
            cards[i] = self.article(i, row, model, pdf)
        for start, stop, question in GROUPS:
            stop = min(stop, self.end)
            target = f"topic{start}"
            span = f"R{start}–R{stop}"
            shortcuts.append(f'<a href="#{target}"><span>{span}</span>{esc(question)}</a>')
            items = "\n".join(cards[i] for i in range(stop, start-1, -1))
            groups.append(f'''<section class="part" id="{target}"><p class="over">{span}</p>
<h2>{esc(question)}</h2>{items}<a href="#browse">↑ Return to search</a></section>''')
        links = "".join(link(url, label) for url, label in self.nav)
        intro = PARTS
        if self.end == 545:
            proof = self.gh(rows[545]["working_directory"]+"/Paths.md")
            intro = FORECAST.replace("PROOF_LINK", link(proof,"Read the theorem →","button"))
        count = len(rows)
        archive = f"papers/Bounded-Observer-R501-R{self.end}-review.zip"
        resources = [link("records500.html", "R452–R500"), link("records.html", "Studies through R451"),
                     link(self.gh(self.index),"Study index (JSON)"), link(self.d.FOLDER_OF+COLLECTION,"All files")]
        if (self.root / archive).is_file():
            resources.append(link(self.d.RAW + archive, "Review archive (ZIP)"))
        text = f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>What can records tell us? · R501–R{self.end} · The Bounded Observer</title>
<meta name="description" content="Explore {count} studies of memory, clocks and shared evidence in finite models. Try the calculations and follow each argument to its assumptions, proofs and tests.">
<link rel="icon" href="media/mark.svg" type="image/svg+xml">
<link rel="stylesheet" href="edition.css">
<link rel="related" type="application/json" href="{self.d.RAW+self.index}" title="R501–R{self.end} study files and checks">
<style>{STYLE}</style>
</head><body>
<a class="skip" href="#browse">Skip to the study directory</a>
<header class="mast"><div class="wrap bar">
<a class="brand" href="index.html"><img src="media/mark.svg" alt="" width="38" height="38">The Bounded Observer</a>
<nav class="links" aria-label="Primary">{links}<a class="git" href="{self.d.REPO}">GitHub ↗</a></nav></div></header>
<main class="wrap" id="main">
<div class="opening"><div><p class="over">Research directory · R501–R{self.end}</p>{intro}</div>
<nav aria-label="Browse by research question" class="topics">{"".join(shortcuts)}</nav>
<div id="browse">
<h2>Browse {count} studies</h2>
<p>Each title opens a study guide. Expand a study for its papers, proof files and calculations. The results depend on the assumptions in each guide. Lean checks selected statements. The interactive examples illustrate models.</p>
<div class="go">{"".join(resources)}</div>
<div role="search" id="finder" hidden>
<div class="filters"><label>Find a topic, study or proof<input id="query" type="search" placeholder="Try clock, R519 or a Lean name"></label>
<label>Show studies with<select id="kind"><option value="">All formats</option>
<option value="model">Interactive model ({len(pages)})</option><option value="pdf">Short PDF</option></select></label>
<button type="button" id="clear">Clear filters</button></div>
<p id="matches" role="status"></p></div>
</div>
{"".join(groups)}
<footer><p>Daniel John Murray · 1 January 2027 · Research awaiting independent review</p>
<p>OpenAI Codex assisted with the research, writing, code and checks. See each study for the limits of its results and instructions for reproducing the work.</p>
<div class="go">{link("#main","Opening question")}{link("index.html","Programme home")}{link("proofs.html","Proof directory")}{link("claims.html","Evidence register")}</div></footer>
</main><script>{SEARCH}</script></body></html>
'''
        pages[self.page] = self.d.put(text, self.page)
        return pages


FORECAST = '''<h1>When is the future fixed?</h1>
<p class="lead">Try a probe before a wait, then after it. Disagreement rates alone allow any finite continuation. Compare paths across different waits and you can tell exactly when every later rate is fixed.</p>
<p class="premise">R545 assumes a fixed preparation, repeatable unitary steps and calibrated path comparisons. The device is finite with no size cap.</p>
<div class="go">PROOF_LINK<a href="#browse">Browse all studies</a></div>
</div><figure class="example">
<figcaption>Possible failure at step four</figcaption>
<p>Both orders agree with certainty through three steps. Compare the four paths starting at step zero. Give each distinct pair the same real overlap.</p>
<div class="scale"><span>Allowed range</span><output id="range" for="overlap">0 to 62.5%</output></div>
<div class="ruler" aria-hidden="true"><div id="extent" style="width:62.5%"></div></div>
<div class="ticks" aria-hidden="true"><span>0%</span><span>50%</span><span>100%</span></div>
<div id="adjust" hidden><label for="overlap">Pairwise overlap <span id="current">0.50</span></label>
<input type="range" min="0" max="100" step="1" value="50" id="overlap" aria-describedby="meaning"></div>
<p id="meaning">At zero overlap the paths are orthogonal. At one they coincide. The band spans every compatible probability in this example.</p>
<p><a href="records545/R545.html">Change the number of steps →</a></p>
</figure>'''

PARTS = '''<h1>Do three parts really work together?</h1>
<p class="lead">Two devices give the same answers to fifteen questions. One supports three operations together. The other supports only pairs. Four extra comparisons tell them apart.</p>
<div class="go"><a class="button" href="records544/R544.html">Try the two devices →</a><a href="#browse">Browse all studies</a></div>
</div><figure class="example"><figcaption>A test of the whole</figcaption>
<p>Each device has 27 levels. R544 compares a product measured before averaging. A positive value has a precise meaning under the stated commutation and preparation assumptions.</p>
<div class="scale"><span>Three together</span><strong>8 / 729</strong></div>
<div class="scale"><span>Pairs only</span><strong>0</strong></div></figure>'''

STYLE = """
#main{max-width:1120px;overflow-wrap:anywhere}
#main [hidden]{display:none!important}
#main :is(article,section,#browse){scroll-margin-top:1rem}
#main :is(.opening,.topics,article,.files,.filters){display:grid;gap:24px}
#main .opening{grid-template-columns:1.05fr 1fr;align-items:center;gap:5%;padding:clamp(36px,5vw,65px) 0}
.opening h1{font-size:clamp(2.85rem,5.7vw,4.95rem);line-height:1.03;letter-spacing:-.048em;max-width:14ch}
.lead{font-size:clamp(1.1rem,1.65vw,1.28rem);margin-block:1.2rem 1.65rem;color:var(--sub);max-width:40ch}
.opening .premise{font-size:15px;color:var(--sub);margin:-.7rem 0 1.3rem;max-width:49ch}
.go{display:flex;flex-wrap:wrap;align-items:center;gap:5px 23px;font-size:16px}
.go a{padding-block:6px}
.go a.button{padding:13px 20px}
.example{padding:clamp(20px,2.5vw,36px);margin:0;background:#113e3c;color:#fffdf4;border-radius:10px;font-variant-numeric:tabular-nums}
.example figcaption{font:normal clamp(1.55rem,2.6vw,2rem)/1.12 var(--serif);letter-spacing:-.025em}
.example p{color:#dcebe4;font-size:15px;line-height:1.5;margin-top:.75rem}
.example a{color:#fffdf4}
.example a:focus-visible{outline-color:#ffda93}
.scale,.ticks,.example label{display:flex;align-items:baseline;justify-content:space-between;gap:3px 16px;flex-wrap:wrap;font-size:16px}
.scale{margin-top:1rem}
.scale output,.scale strong{font-size:22px;color:#ffda93;font-weight:650}
.ruler{height:17px;background:#41625e;margin-top:9px}
#extent{height:100%;background:#ffcd80}
.ticks{font-size:13px;color:#dcebe4}
#adjust{margin-top:15px}
.example label{font-weight:650}
#overlap{width:100%;margin:0;display:block;min-height:34px;accent-color:#a5e6d0;cursor:pointer}
#overlap:focus-visible{outline-color:#ffda93}
#main .topics{grid-template-columns:repeat(2,minmax(0,1fr));gap:0 4%}
.topics a{display:grid;grid-template-columns:102px 1fr;align-items:baseline;gap:10px;padding:16px 0;border-top:1px solid var(--line);font:1.25rem/1.23 var(--serif);text-decoration:none}
.topics a:hover{text-decoration:underline}
.topics span,.serial{font:650 14px/1.6 system-ui;font-variant-numeric:tabular-nums;color:var(--warm)}
#browse{margin:36px 0 0;padding:34px 0 0;border-block-start:1px solid var(--ink)}
#browse p{color:var(--sub)}
#browse .go{margin-block:10px 22px}
#main .filters{grid-template-columns:1fr minmax(230px,.55fr) auto;align-items:end;gap:14px}
#finder{padding:22px;background:var(--wash);border-radius:6px}
#finder label{font-size:15px;font-weight:600;display:grid;gap:5px;min-width:0}
#finder input,#finder select{background:white;color:var(--ink);font-size:16px;min-width:0;width:100%;padding:10px;border:1px solid #678682;border-radius:4px}
#finder input{cursor:text}
#finder button{justify-content:center}
#matches{font-size:15px;margin:10px 0 0}
.part{padding:48px 0 15px}
.part .over{margin-bottom:12px}
.part h2{max-width:33ch}
#main article{grid-template-columns:75px minmax(0,1fr);gap:18px;padding:24px 0;border-top:1px solid var(--line);align-items:start}
article:target{border-left:4px solid var(--warm);padding-left:12px!important;background:var(--wash)}
article .serial{font-size:18px}
article h3 a{color:var(--ink);text-decoration-thickness:1px}
article h3 a:hover{color:var(--warm)}
article p{margin:.8rem 0 .5rem;color:var(--sub)}
.try{font-weight:650}
article details{border:none;padding:9px 0 0;font-size:15px}
.files{grid-template-columns:1.25fr 1fr 1fr}
.files h4{margin:18px 0 7px}
.files ul{padding-left:18px;margin:0}
.files li{margin-bottom:7px}
.files small{display:block;color:var(--sub);font-size:14px}
#main footer{border-top:1px solid var(--ink);margin-top:42px;padding:28px 0 48px;font-size:15px}
#main footer .go{margin-top:16px}
@media(max-width:890px){
#main .opening{gap:3%}
.topics a{grid-template-columns:1fr;gap:5px}
.files{grid-template-columns:1fr 1fr}
}
@media(max-width:760px){
#main .opening,#main .filters,#main .files{grid-template-columns:minmax(0,1fr);gap:18px}
#main .opening{gap:28px;padding-block:28px}
.opening h1{max-width:17ch}
#main article{grid-template-columns:minmax(0,1fr);gap:6px}
#main .files{gap:4px}
.part{padding-top:34px}
}
@media(max-width:540px){
#main .topics{grid-template-columns:minmax(0,1fr)}
.topics a{padding:12px 0}
.go{gap:3px 17px}
.opening h1{font-size:clamp(2.34rem,10vw,3.1rem)}
.example{padding:18px}
.example p{font-size:14px}
#finder{padding:16px}
.scale output{font-size:19px}
}
@media print{
#finder,#adjust,.mast,.go .button{display:none}
.example,.example p,.scale output,.ticks{background:white;color:black}
.example{border:1px solid currentColor}
}
"""


SEARCH = """
(() => {
  const byId = id => document.getElementById(id);
  const query = byId('query'), kind = byId('kind');
  const sections = Array.from(document.querySelectorAll('.part'));
  const studies = Array.from(document.querySelectorAll('#main article'), el =>
    ({el, text:(el.textContent+' '+el.closest('section').querySelector('h2').textContent).toLowerCase()}));
  function filter(){
    const terms = query.value.toLowerCase().trim().split(/\\s+/);
    let count = 0;
    for (const {el, text} of studies) {
      el.hidden = !el.dataset.kind.includes(kind.value) || !terms.every(term =>
        /^r\\d{3}$/.test(term) ? el.id.toLowerCase()===term : text.includes(term));
      if (!el.hidden) count++;
    }
    for (const group of sections) group.hidden = !group.querySelector('article:not([hidden])');
    byId('matches').textContent = count ? count+' of '+studies.length+' studies' : 'No matches. Clear a filter or try a shorter search.';
  }
  function reset(){query.value=''; kind.value=''; filter();}
  query.addEventListener('input',filter);
  kind.addEventListener('change',filter);
  byId('clear').addEventListener('click',()=>{reset();query.focus();});
  function follow(hash) {
    const target = byId(hash.slice(1));
    if (target && (target.hidden || target.closest('.part[hidden]'))) {
      reset();
      target.scrollIntoView();
    }
  }
  document.addEventListener('click',event=>{
    const anchor=event.target.closest('a[href^="#"]');
    if(anchor)follow(anchor.hash);
  });
  window.addEventListener('hashchange',()=>follow(location.hash));
  byId('finder').hidden=false;
  filter();
  follow(location.hash);
  const slider=byId('overlap');
  if (!slider) return;
  function update(){
    const c=Number(slider.value)/100;
    const limit=100*(1-c)*(1+3*c)/(1+2*c);
    const answer=limit===0?'0% only':'0 to '+Number(limit.toFixed(2))+'%';
    byId('range').textContent=answer;
    byId('current').textContent=c.toFixed(2);
    byId('extent').style.width=limit+'%';
    slider.setAttribute('aria-valuetext',c.toFixed(2)+' overlap');
  }
  slider.addEventListener('input',update);
  byId('adjust').hidden=false;
  update();
})();
"""


def write(pages, output, check):
    changed = []
    for name, text in pages.items():
        dest = output / name
        if dest.is_file() and dest.read_text(encoding="utf-8") == text:
            continue
        changed.append(name)
        if not check:
            dest.parent.mkdir(parents=True, exist_ok=True)
            dest.write_text(text, encoding="utf-8", newline="\n")
    if changed and check:
        raise SystemExit("Regenerate " + ", ".join(changed))
    print(f"Directory and {len(pages)-1} model pages. {len(changed)} changed.")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--site", type=Path, default=Path(__file__).resolve().parent,
                        help="Existing site directory containing discovery.py and navigation.py")
    parser.add_argument("--root", type=Path, help="Source tree containing papers/ and registry/")
    parser.add_argument("--out", type=Path, help="Write the new page and models here")
    parser.add_argument("--end", type=int, choices=[544, 545], default=545)
    parser.add_argument("--check", action="store_true")
    args = parser.parse_args()
    site = args.site.resolve()
    sys.path.insert(0, str(site))
    import discovery
    from navigation import PROGRAMME
    root = (args.root or site.parent).resolve()
    edition = Edition(root, args.end, discovery, PROGRAMME)
    pages = edition.render(edition.rows())
    output = (args.out or site).resolve()
    stale = {p.relative_to(output).as_posix() for p in (output / edition.folder).glob("*.html")} - pages.keys()
    if stale:
        raise SystemExit("Unexpected pages " + ", ".join(sorted(stale)))
    write(pages, output, args.check)


if __name__ == "__main__":
    main()
