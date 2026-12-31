"""Build the R452–R500 research directory and its self-contained demonstrations.

The dated sources and the study index are inputs only. Run from a full checkout
with Python 3.11+ and pass --check to compare every generated page without writing.
"""
from __future__ import annotations
import argparse
import html
import json
from pathlib import Path
import posixpath
import re
import sys
from urllib.parse import quote, urlsplit

sys.dont_write_bytecode = True

import discovery as d
from navigation import PROGRAMME

INDEX = "registry/studies-R412-R500.json"
PAGE = "records500.html"
GROUPS = (
    (499, 500, "Feedback after a decision"),
    (496, 498, "Returning a quantum reference"),
    (490, 495, "One qubit and a stream of messages"),
    (483, 489, "Reading a hidden device"),
    (476, 482, "What remains when a clock goes missing?"),
    (470, 475, "What does a second visit reveal?"),
    (464, 469, "Waves, direction and unseen paths"),
    (459, 463, "What can an observer establish locally?"),
    (452, 458, "Memory and energy behind a record"),
)
# Short routes into the actual questions, kept separate from the indexed titles.
NOTES = {
    452: "Start a signal source and two detectors together. What does agreement between the detectors tell us about the source?",
    453: "How large must a closed device be to imitate fresh quantum noise for a finite time?",
    454: "Restrict every interaction with the source to one contact. Which memory costs can an experiment still detect?",
    455: "Reverse the energy ordering of a biased stream. Can the same passive device still supply it?",
    456: "Compare the energy carried by a biased stream with the cost of producing it in a local device.",
    457: "A source can have enough memory in total while too little lies within reach of a particular reading.",
    458: "Count the inputs that must reach distant parts of the device when private memory is scarce.",
    459: "Different hidden systems can give identical answers to one probe. Changing the preparation can separate them.",
    460: "Exchange two systems and ask what that comparison adds to separate local observations.",
    461: "Replace independent launches by a finite supply with shared history. How many randomized comparisons are enough?",
    462: "The observer records which signal came first but loses the elapsed time. Can it still test a law of motion?",
    463: "Estimate the cost of keeping a random stop effective for many ticks without resetting the apparatus.",
    464: "Six comparisons test a common long-wave geometry in a specified network. Short waves can still differ.",
    465: "A faint path around the room can change the inferred wave speed while barely affecting a finite experiment.",
    466: "Use bounds on unseen paths to decide when measurements can settle a disagreement between polarizations.",
    467: "Compare continuous propagation with a sequence of controlled shifts that agrees at long wavelengths.",
    468: "Vary three dials. Agreement on separate turns can conceal a difference in the global winding.",
    469: "Find what a pulse must reveal about distant arrivals before the observer can establish a twist.",
    470: "Recover the number of active directions from return identities in a reciprocal device.",
    471: "Ask two detectors to distinguish perturbations. Which return identities follow from their performance?",
    472: "Test whether a second visit improves the reader’s decision when it sees only a pattern of returns.",
    473: "Two fields give the same unsigned increments. Change the experimental budget from 105 to 106.",
    474: "Can the material guiding a wave also retain a record of its passage without outside intervention?",
    475: "Restore the source and mirror. A relative phase can still carry evidence of the journey.",
    476: "Use prepared probes to copy an otherwise hidden relation onto two ordinary displays.",
    477: "A relative sign reaches both displays. Hiding the read time can erase all the accessible information.",
    478: "Two readers share answers taken at unknown times. The timing relation can matter more than either reading alone.",
    479: "Remove scheduled delays and the supplied source sign. Which combined readings still determine a relation?",
    480: "Change the number of comparisons and see when the relative motion of two hidden systems becomes visible.",
    481: "A six-step return probes whether two relative motions commute and how well a qubit survives.",
    482: "Let the measuring apparatus move too. Remove one output and check which comparisons survive.",
    483: "Compare separated readings of a phase. Explore which extra observations establish a common answer.",
    484: "Ask what a full set of limited observations can determine about the dynamics behind them.",
    485: "Distinguish a second visit to the same device from an experiment with a fresh device.",
    486: "Four observations probe a hidden clock. A discarded extra visit can expose more of its dynamics.",
    487: "Compare three observations, then ask what the clock supplying those observations must contribute.",
    488: "Count the resources needed to share a clock between comparisons in a given visit order.",
    489: "Compare two instruments reading the endpoints of a four-site clock. How quickly can a correct answer change?",
    490: "Distinguish orthogonal messages while reader and signal must conserve their combined energy.",
    491: "Group energies using the gaps present in the average message. This determines the comparison tables possible under exact average return, up to closure.",
    492: "Allow a small loss in a pure reference. Changing the number and weights of occupied levels changes how the advantage scales.",
    493: "For one qubit and one message, trade accuracy against the trace distance between the initial and returned states.",
    494: "Reuse one qubit without learning the true signs. Even with past guesses available, mean accuracy tends to chance.",
    495: "Reveal the true sign after each guess. In this model the best long-run mean accuracy lies between 68.88208% and 68.88216%.",
    496: "At fixed dimensions, bound how much previously absent coherence can appear. A short timing test alone can mislead.",
    497: "An average return guarantee can conceal a strong effect on a rare message. Trace the distinction to individual rows of the decision table.",
    498: "A three-level signal rules out a single positive power valid for every reference size. A 48-state example shows sixth-order disturbance.",
    499: "Even when the reader chooses when to ask, sustaining a fixed advantage requires a number of true answers proportional to the number of trials.",
    500: "Let a noisy report arrive after each guess. In the fixed one-qubit model, the mean square of the estimated sign under a fair input determines how the advantage scales.",
}

def esc(s):
    return html.escape(str(s), quote=True)


def gh(path):
    return d.PAGE_OF + quote(path, safe="/")


def link(url, label):
    return f'<a href="{esc(url)}">{esc(label)}</a>'


def title(row):
    return re.sub(r"^R\d+\s*·\s*", "", row["title"])


def load():
    entries = json.loads((d.ROOT / INDEX).read_text(encoding="utf-8"))
    ids = [f"R{i}" for i in range(412, 501)]
    if entries["schema"] != 1 or [r["id"] for r in entries["studies"]] != ids:
        raise ValueError("Expected the R412–R500 source index in sequence")
    studies = {int(r["id"][1:]):r for r in entries["studies"][40:]}
    if set(studies) != set(NOTES):
        raise ValueError("Missing or duplicate study")
    for i, row in studies.items():
        base = row["working_directory"]
        if not base.endswith("/Draft-R"+str(i)) or not base.startswith("papers/"):
            raise ValueError(base)
        if len(row["visualizations"]) > 1:
            raise ValueError(f"Multiple demonstrations in R{i}. Assign unique routes.")
        paths = [row[k] for k in ("guide","overview","receipt")]
        paths += [f"{base}/{p['paper']}" for p in row["papers"]]
        paths += [f"{base}/{p[k]}" for p in row["formal"] for k in ("source","axiom_report")]
        paths += [f"{base}/{p[k]}" for p in row["calculations"] for k in ("source","expected")]
        paths += [f"{base}/{name}" for name in row["visualizations"]]
        for path in paths:
            if not (d.ROOT / path).is_file():
                raise FileNotFoundError(path)
    return studies


def demo(i, row, text):
    """Preserve the archived calculation and rewrite its page furniture only."""
    name = f"records500/R{i}.html"
    where = row["working_directory"]

    def rewrite(match):
        url = html.unescape(match[2])
        target = urlsplit(url)
        if not target.path or target.scheme:
            return match[0]
        path = posixpath.normpath(posixpath.join(where, target.path))
        if not path.startswith("papers/") or not (d.ROOT / path).is_file():
            raise ValueError(f"Missing link in R{i} to {path}")
        return 'href="' + esc(gh(path) + url[len(target.path):]) + '"'

    # A few archived CSS blocks contain space-only lines. Keep scripts unchanged.
    text = re.sub(r"<style>.*?</style>", lambda m:re.sub(r"(?m)^[ \t]+$", "", m[0]), text, flags=re.S)
    original = re.findall(r"<script\b.*?</script>",text,re.S|re.I)
    text = re.sub(r"""href=(["'])([^'"]*)\1""", rewrite, text, flags=re.I)
    if "</head>" not in text.lower():
        text = re.sub(r"(<html\b[^>]*>)",r"\1<head>",text,count=1,flags=re.I)
        text = re.sub(r"(</style>)",r"\1\n</head>",text,count=1,flags=re.I)
    if not re.search(r"<body\b",text,re.I):
        text = text.replace("</head>","</head>\n<body>",1)
    if "</body>" not in text.lower():
        text = text.replace("</html>","</body></html>",1)
    if not re.search(r"""<meta\b[^>]*name=["']description["']""",text,re.I):
        desc = f'<meta name="description" content="{esc(NOTES[i])}">'
        text = text.replace("</head>",desc+"\n</head>",1)
    back = f"../{PAGE}#R{i}"
    source = gh(where+"/"+row["visualizations"][0])
    links = ((back, f"← R{i} in the directory"),(gh(row["guide"]), "Study guide"),(source, "Original code"))
    nav = ('<div role="navigation" aria-label="Study links" style="box-sizing:border-box;'
           'display:flex;gap:6px 22px;flex-wrap:wrap;align-items:center;padding:11px 4%;'
           'background:#123f38;font:500 15px/1.55 system-ui;margin:0 auto 12px">'
           + "".join(f'<a href="{esc(u)}" style="color:#fff;text-decoration:underline;text-underline-offset:3px">{esc(t)}</a>' for u,t in links)
           + "</div>")
    text = re.sub(r"<body\b[^>]*>",lambda m:m[0]+"\n"+nav+"\n",text,count=1,flags=re.I)
    if not original or original != re.findall(r"<script\b.*?</script>", text, re.S|re.I) or nav not in text:
        raise ValueError(f"Check the interactive calculation R{i}")
    return name, d.put(text,name).rstrip()+"\n"

def item(i, row):
    """Keep the article readable without scripting and give each study a stable anchor."""
    tag = row["id"]
    base = row["working_directory"] + "/"
    route = f"records500/{tag}.html"
    primary = [link(gh(row["overview"]), "Overview"),link(gh(row["guide"]),"Study guide")]
    if row["visualizations"]:
        primary.insert(0, '<a class="try" href="'+route+'">Try the model →</a>')
    primary.append(link(gh(row["receipt"]),"Replay log"))
    papers = "".join(f'<li>{link(gh(base+p["paper"]),p["title"])}</li>' for p in row["papers"])
    named = []
    for entry in row["formal"]:
        src, report = entry["source"], entry["axiom_report"]
        names = ", ".join(entry["targets"])
        named.append(f'<li>{link(gh(base+src),src)} · {link(gh(base+report),"Axioms")}'
                     f'<small>{esc(names)}</small></li>')
    calculations = "".join(
        f'<li>{link(gh(base+p["source"]),p["source"])} · {link(gh(base+p["expected"]),"Output")}</li>'
        for p in row["calculations"])
    if row["visualizations"]:
        filename = row["visualizations"][0]
        calculations += f'<li>{link(gh(base+filename),filename)}</li>'
    kind = "yes" if row["visualizations"] else "no"
    filenames = " ".join(p["paper"] for p in row["papers"])
    return f'''<article class="study" id="{tag}" data-model="{kind}" data-files="{esc(filenames)}">
<a class="num" href="#{tag}" aria-label="Link to {tag}">{tag}</a>
<div><h3>{link(gh(row["guide"]),title(row))}</h3>
<p>{esc(NOTES[i])}</p><div class="routes">{"".join(primary)}</div>
<details><summary>Read papers and inspect checks</summary>
<div class="sources"><div><h4>Study documents</h4><ul>{papers}</ul></div>
<div><h4>Lean and axiom reports</h4><ul>{"".join(named)}</ul></div>
<div><h4>Calculations and files</h4><ul>{calculations}</ul>
{link(d.FOLDER_OF+base,"All files on GitHub")}</div></div>
</details></div></article>'''


STYLE = """
#main{max-width:1090px;padding:36px 0 50px}
#main [hidden]{display:none!important}
#main a{text-underline-offset:4px}
#main :is(article,section,h2){scroll-margin-top:12px}
#main :is(.intro500,.choice,.sources,.study,.tools500){display:grid;gap:24px}
.intro500{grid-template-columns:1.22fr 1fr;align-items:center;padding:12px 0 44px}
.intro500 h1{font-size:clamp(2.6rem,5.8vw,4.7rem);line-height:1.04;max-width:14ch}
.intro500 .story{font-size:clamp(1.06rem,1.6vw,1.26rem);color:var(--sub);margin:22px 0 0;max-width:45ch}
#main .routes{display:flex;flex-wrap:wrap;align-items:center;gap:8px 22px;font-size:16px}
.intro500 .routes{margin-top:24px}
.explain500{margin-top:12px;padding:8px 0;font-size:16px;border:0}
.explain500 p{color:var(--sub);margin-top:8px;max-width:55ch}
.figure500{margin:0;background:#143f38;color:var(--paper);padding:clamp(20px,3vw,38px);border-radius:12px}
.figure500 figcaption{font:1.65rem/1.15 var(--serif);letter-spacing:-.025em;margin-bottom:10px}
.figure500 p,.figure500 small{font-size:15px;display:block;color:#dcebe4;line-height:1.48}
.figure500 .series{display:flex;align-items:baseline;gap:.5em;justify-content:space-between;margin-top:20px;font-size:16px}
.figure500 .series b{font-size:20px;font-weight:600;white-space:nowrap;font-variant-numeric:tabular-nums}
.figure500 a{color:#c4f9dc;display:inline-block;margin:14px 0 0;font-weight:600}
.figure500 a:focus-visible{outline-color:#fff}
#main .choice{grid-template-columns:repeat(3,minmax(0,1fr));padding:22px 0;border-block:1px solid var(--line)}
.choice h3{font-size:1.48rem;margin-bottom:9px}
.choice p{font-size:16px;color:var(--sub);margin:0 0 9px}
.choice a{font-size:16px;font-weight:600}
#browse{padding:38px 0 0}
#browse h2,.part h2{font-size:clamp(1.8rem,3.2vw,2.55rem);margin:0 0 12px}
#browse p{color:var(--sub);max-width:78ch}
#main .tools500{align-items:end;grid-template-columns:minmax(0,1.05fr) minmax(0,1fr) auto;gap:16px;padding:18px 0 12px}
.tools500 label{font-size:15px;font-weight:650;min-width:0}
.tools500 input,.tools500 select{font:16px system-ui;display:block;width:100%;border:1px solid #73918a;background:white;border-radius:4px;color:var(--ink);height:48px;padding:10px;margin-top:6px}
.tools500 button{cursor:pointer;font:600 16px system-ui;height:48px}
#search500 .routes{font-size:15px;justify-content:space-between}
#search500 [type="checkbox"]{height:17px;width:17px;vertical-align:middle;accent-color:var(--green)}
.part{padding:35px 0 10px}
.part .over{margin-bottom:10px}
#main .study{grid-template-columns:72px minmax(0,1fr);gap:16px;border-top:1px solid var(--line);padding:20px 10px 16px;overflow-wrap:anywhere}
.study:target{box-shadow:inset 4px 0 var(--warm);background:#f6eddc}
.study .num{font:650 17px/1.55 system-ui;text-decoration:none;align-self:start}
.study h3{font-size:clamp(1.4rem,2.45vw,1.85rem)}
.study h3 a{color:var(--ink);text-decoration:none}
.study h3 a:hover,.study .num:hover{text-decoration:underline}
.study p{font-size:16px;line-height:1.48;color:var(--sub);margin:8px 0 10px;max-width:82ch}
.study .routes{line-height:1.6}
.study .try{font-weight:700}
.study details{border:0;padding:0}.study summary{cursor:pointer;color:var(--sub);font-size:15px;padding:9px 0;width:fit-content}
.study details[open] summary{color:var(--ink);font-weight:600}
.sources{padding:16px 18px;background:var(--wash);grid-template-columns:1.2fr 1.1fr .8fr;font-size:15px}
.sources ul{list-style:none;padding:0;margin:0}
.sources h4{margin:0 0 10px;font-weight:650}
.sources li{margin-bottom:10px;line-height:1.45}
.sources small{display:block;font:13px/1.45 ui-monospace,monospace;margin-top:5px;color:var(--sub)}
.end500{padding:28px 0;border-top:1px solid var(--line);color:var(--sub);font-size:16px}
.end500 .routes{margin:14px 0}
@media(max-width:860px){.intro500{grid-template-columns:1fr;max-width:640px;margin:auto}.intro500 h1{max-width:18ch}
#main .choice,.sources{grid-template-columns:1fr}#main .tools500{grid-template-columns:1fr 1fr}.tools500 button{justify-content:center}}
@media(max-width:650px){#main{padding-top:18px}#main .study{grid-template-columns:minmax(0,1fr);gap:4px;padding-left:9px}
#main .tools500{grid-template-columns:1fr}#main .routes{gap:10px 16px}
.figure500 .series{font-size:14px}.figure500 .series b{font-size:17px}.figure500{padding:20px 16px}}
@media print{#search500{display:none}#main .study{break-inside:avoid}}
"""

SEARCH = """
const field = document.querySelector('#q500'), select = document.querySelector('#area500');
const only = document.querySelector('#only500'), out = document.querySelector('#status500');
const groups = Array.from(document.querySelectorAll('section.part'));
const entries = Array.from(document.querySelectorAll('article.study')).map(el => ({
 el, key: (el.textContent + ' ' + el.dataset.files).toLowerCase(), area: el.closest('.part').id,
 detail: el.querySelector('details'), label: [el.id,el.querySelector('h3').textContent,el.querySelector('p').textContent].join(' ').toLowerCase()
}));
function filterStudies(){
 const words=field.value.toLowerCase().trim().split(/\\s+/);
 let count=0;
 for(const {el,key,area,detail,label} of entries){
  el.hidden = !words.every(w=>key.includes(w)) ||
   (select.value && area!==select.value) || (only.checked && el.dataset.model!=='yes');
  if(!el.hidden) count++;
  const matchedSource = !el.hidden && !words.every(w=>label.includes(w));
  if(matchedSource && !detail.open){
   detail.open=true;
   detail.dataset.expandedByFilter='yes';
  }else if(!matchedSource && detail.dataset.expandedByFilter){
   detail.open=false;
   delete detail.dataset.expandedByFilter;
  }
 }
 for (const section of groups) section.hidden=!section.querySelector('.study:not([hidden])');
 out.textContent=count ? count+' of '+entries.length+' studies' : 'No matches. Try fewer words or reset the filters.';
}
function clearFilters(){
 field.value='';select.value='';only.checked=false;filterStudies();
}
function route(){
 const target=document.getElementById(location.hash.slice(1));
 if(target && target.matches('article.study') && target.hidden){
  clearFilters();
  target.scrollIntoView();
 }
}
document.querySelector('#search500').hidden=false;
document.querySelector('#reset500').onclick=()=>{clearFilters();field.focus()};
field.oninput=select.onchange=only.onchange=filterStudies;
window.addEventListener('hashchange',route);
window.addEventListener('pageshow',()=>{filterStudies();route()});
filterStudies();route();
"""

def front(rows):
    """Two feedback channels with the same squared posterior under a fair sign."""
    def tiles(count, color):
        cells = []
        for j in range(100):
            fill = color if j < count else "#53776c"
            cells.append(f'<rect x="{(j%20)*18}" y="{(j//20)*13}" width="15" height="10" rx="2" fill="{fill}"/>')
        return '<svg viewBox="0 0 357 62" aria-hidden="true" style="display:block;width:100%;margin:10px 0">'+"".join(cells)+"</svg>"

    r500 = gh(rows[500]["working_directory"]+"/Feedback.md")
    return f'''<div class="intro500"><div>
<p class="over">Research directory · R452–R500</p>
<h1>Can a late answer still help?</h1>
<p class="story">Each new quantum signal carries an independent, equally likely plus or minus sign. You measure it and lock in a guess. Only one qubit and your notes survive. A report about the answer can help you correct the qubit for the next signal.</p>
<div class="routes"><a class="button" href="records500/R500.html">Compare the reports →</a>
{link(r500,"Read the argument")}</div>
<details class="explain500"><summary>Why do both reports score 0.01?</summary>
<p>Start with equally likely signs. For each report, square the difference between the two sign probabilities and take the average across reports. A rare true answer gives 1 on 1% of turns and silence gives 0 otherwise. A symmetric hint gives (0.55 − 0.45)² = 0.01 every turn. The paper calls this average τ (tau).</p></details>
</div>
<figure class="figure500">
<figcaption>Which report helps more?</figcaption>
<p>Expected frequencies per 100 guesses</p>
<div class="series"><span>True answer or silence</span><b>1% answered</b></div>
{tiles(1,"#f5c292")}
<div class="series"><span>A report every turn</span><b>55% correct</b></div>
{tiles(55,"#9ee4bd")}
<small>For the four-site signal model, both reports score 0.01 on the feedback measure. They sustain the same order of advantage over chance. Their exact accuracy can differ.</small>
<a href="#R500">See the assumptions and checks ↓</a>
</figure></div>
<section aria-label="Suggested starting points" class="choice">
<div><h3>One bit changes the limit</h3>
<p>With hidden answers and independent signals, optimal mean accuracy tends to 50%. Reveal the answer after each guess and the limit is about 68.88%.</p>
<a href="records500/R495.html">R495 · Change the number of trials →</a></div>
<div><h3>A convincing imitation</h3>
<p>A short timing test can miss a broken symmetry. Change the observation window and see when the imitation fails.</p>
<a href="records500/R496.html">R496 · Test a short window →</a></div>
<div><h3>A trace left behind</h3>
<p>In a 48-state example, the signal changes linearly at weak coupling while the disturbance scales as the sixth power.</p>
<a href="records500/R498.html">R498 · Vary the coupling →</a></div>
</section>'''


def directory(rows):
    nav = "".join(link(url,label) for url,label in PROGRAMME)
    groups = []
    options = []
    for start, end, label in GROUPS:
        group = f"topic{start}"
        options.append(f'<option value="{group}">R{start}–{end} · {esc(label)}</option>')
        cards = "\n".join(item(i,rows[i]) for i in range(end,start-1,-1))
        groups.append(f'''<section class="part" id="{group}">
<p class="over">R{start}–R{end}</p>
<h2>{esc(label)}</h2>
{cards}<a href="#browse">↑ Back to filters</a></section>''')
    count = sum(bool(r["visualizations"]) for r in rows.values())
    output = f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>Quantum records, clocks and feedback · R452–R500 · The Bounded Observer</title>
<meta name="description" content="Browse 49 Bounded Observer studies on finite quantum devices. Compare feedback, test clock readings and trace written arguments to Lean components and calculations.">
<link rel="icon" href="media/mark.svg" type="image/svg+xml">
<link rel="stylesheet" href="edition.css">
<style>{STYLE}</style>
</head>
<body>
<a class="skip" href="#browse">Skip to study directory</a>
<header class="mast"><div class="wrap bar">
<a class="brand" href="index.html"><img src="media/mark.svg" width="38" height="38" alt="">The Bounded Observer</a>
<nav class="links" aria-label="Primary">{nav}<a class="git" href="{d.REPO}">GitHub ↗</a></nav></div></header>
<main id="main" class="wrap">
{front(rows)}
<div id="browse">
<h2>Browse 49 studies</h2>
<p>These are mathematical models under stated assumptions. Open an overview for the question in plain language, or unfold a study to find its papers, Lean statements and calculations. The examples use synthetic data. Lean checks the named components only.</p>
<div class="routes" style="margin-top:14px">{link("records.html","Earlier studies through R451")}{link(gh(INDEX),"Machine-readable index")}{link(d.FOLDER_OF+posixpath.dirname(rows[500]["working_directory"]),"Full collection")}</div>
<div id="search500" role="search" hidden>
<div class="tools500"><label>Search studies and proof names<input type="search" id="q500" placeholder="e.g. qubit, R486, Bellman495"></label>
<label>Choose a topic<select id="area500"><option value="">All topics</option>{"".join(options)}</select></label>
<button type="button" id="reset500">Reset</button></div>
<div class="routes"><label><input type="checkbox" id="only500"> Only interactive studies ({count})</label>
<span id="status500" role="status"></span></div></div>
</div>
{"".join(groups)}
<footer class="end500"><p>Daniel John Murray · Research edition · 31 December 2026</p>
<p>OpenAI Codex assisted with the research, code, formal checks and presentation. These studies await independent review. Use a disposable copy for reproduction and check the guide in each study for assumptions and dependencies.</p>
<div class="routes">{link("#main","Back to the opening question")}{link("index.html","Programme home")}{link("proofs.html","Proof directory")}{link("claims.html","Evidence register")}</div>
</footer>
</main><script>{SEARCH}</script>
</body></html>
'''
    return d.put(output,PAGE)


def pages(rows):
    for n in (495,496,498,500):
        if not rows[n]["visualizations"]:
            raise ValueError(f"Missing featured demonstration R{n}")
    yield PAGE,directory(rows)
    for i, row in rows.items():
        if row["visualizations"]:
            path = d.ROOT / row["working_directory"] / row["visualizations"][0]
            yield demo(i,row,path.read_text(encoding="utf-8"))


def main(check):
    results = dict(pages(load()))
    folder = d.SITE / "records500"
    unexpected = {p.relative_to(d.SITE).as_posix() for p in folder.glob("*.html")} - set(results)
    if unexpected:
        raise SystemExit("Unexpected interactive pages " + ", ".join(sorted(unexpected)))
    changed = []
    for name, content in results.items():
        target = d.SITE / name
        if target.is_file() and target.read_text(encoding="utf-8") == content:
            continue
        changed.append(name)
        if not check:
            target.parent.mkdir(parents=True,exist_ok=True)
            target.write_text(content,encoding="utf-8",newline="\n")
    if check and changed:
        raise SystemExit("Run site/build_records500.py to update " + ", ".join(changed))
    print(f"R452–R500 directory and {len(results)-1} interactive pages. {len(changed)} changed.")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check",action="store_true",help="compare the generated pages without changing them")
    main(parser.parse_args().check)
