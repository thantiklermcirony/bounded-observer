"""Build the offline file finder from the Git index. No third-party dependencies.

Run after proofs/build_index.py and after staging the release files.
The catalogue includes papers, guides, Lean sources, illustrations, labs,
typesetting sources and downloadable study archives. It does not unpack ZIPs.
"""
from __future__ import annotations

import argparse
import html
import json
import re
import subprocess
from collections import Counter
from pathlib import Path, PurePosixPath

ROOT = Path(__file__).resolve().parents[1]
OUT = ROOT / "docs/library.html"
SERIES = "papers/records-2026-12-20/"
INSIDE = "papers/inside-2026-12-20/"
CONTROL = "papers/clock-control-2026-12-20/"
OCT = "papers/library-2026-10-12/"
SHELVES = {
    "papers/reader-2027-01-03/": "3 January · R575–R601 · What the reader changes",
    "papers/relay-2026-12-29/": "29 December · R334–R362 · What can observers establish from inside?",
    "papers/relay-2026-12-28c/": "28 December · R327–R333 · What do we learn by comparing records?",
    "papers/relay-2026-12-28b/": "28 December · R309–R326 · What can observers learn from inside their world?",
    "papers/relay-2026-12-28/": "28 December · R252–R308 · What the reader can recover",
    "papers/relay-2026-12-27/": "27 December · R237–R251 · Detectors, records and hidden motion",
    "papers/relay-2026-12-26/": "26 December · R192–R236 · Clocks, gravity and the cost of a record",
    "papers/relay-2026-12-25/": "26 December · R141–R191 · From two marks to the law of a clock",
    "papers/signal-2026-12-25/": "25 December · R128–R140 · What a signal can tell us",
    "papers/records-2026-12-25/": "25 December · R117–R127 · Records and clocks",
    "papers/observation-2026-12-24/": "24 December · R102–R116 · Observation",
    "apps/ida-lab/": "IDA · Recoverability Lab",
    "papers/return-2026-12-24/": "24 December · R78–R101 · Can a record select a law of motion?",
    "papers/measure-2026-12-24/": "24 December · R41–R77 · What can an observer measure from inside?",
    "papers/motion-2026-12-23/": "23 December · R37–R40 · Shared motion",
    "papers/renewal-2026-12-23/": "23 December · R23–R36 · What must a reader give back?",
    "papers/memory-2026-12-23/": "23 December · R16–R22 · Memory, clocks and contact",
    "papers/window-2026-12-22/": "22 December · Can a memory tell what wrote it?",
    "papers/witness-2026-12-22/": "22 December · Testing a candidate interaction",
    "papers/records-2026-12-22/": "22 December · Records and dynamics",
    "papers/internal-record-2026-12-21/": "21 December · Internal references",
    CONTROL: "Boundary and balance",
    INSIDE: "Inside · 18 papers",
    SERIES: "Records · 21 papers and notes",
    "papers/one-law-2026-12-17/": "The One Law",
    "papers/from-inside-2026-12-17/": "From inside",
    "papers/for-experts-2026-12-17/": "Expert notes",
    OCT: "October library",
    "papers/capstone/": "Earlier capstone",
    "formal/": "Composition proofs",
    "proofs/": "Proof guides and examples",
    "experiments/": "Experiments and audits",
    "site/pictures/": "Moving pictures",
    "site/philosophy/": "Essays",
    "philosophy/": "Essays",
    "site/": "Observatory and media",
    "branches/ida/": "IDA studies",
    "apps/ida-live/": "IDA application",
    "compare/": "Comparisons",
}
LABS = {
    "ida-lab", "echo", "ida", "ida-return", "inside", "labs", "nobody-outside",
    "one-law", "one-loop", "perspective", "radiation", "what-a-loop-leaves",
}
TYPES = {
    ".pdf": "PDFs", ".md": "Text", ".lean": "Lean", ".zip": "Archives",
    ".png": "Media", ".webp": "Media", ".svg": "Media", ".mp3": "Media",
    ".html": "Interactive", ".tex": "TeX",
}


def load(relative):
    return (ROOT / relative).read_text(encoding="utf-8-sig")


def heading(path):
    text = load(path)[:10000]
    if path.endswith(".html"):
        m = re.search(r"<title[^>]*>(.*?)</title>", text, re.I | re.S)
    else:
        m = re.search(r'^(?:title: *|# +)(.+)$', text, re.M)
    if not m:
        return ""
    title = html.unescape(" ".join(m[1].split())).strip('"# ')
    title = re.sub(r"\[([^\]]+)\]\([^)]*\)", r"\1", title)
    return re.split(r" (?:·|\||—) (?:The )?Bounded [Oo]bserver", title)[0].replace("*", "")


def pretty(name):
    s = re.sub(r"[-_]+", " ", name).strip()
    if s.isupper() and len(s) > 6:
        s = s.lower()
    return s[:1].upper() + s[1:]


def kind_of(name, path):
    if name.startswith((".github/", "site/read/", "registry/legacy/")):
        return None
    if name in {"AGENTS.md", "CONTRIBUTING.md", "PUBLISH.md", "docs/library.html"}:
        return None
    if path.suffix == ".html":
        if name.startswith("site/") and not name.startswith("site/pictures/") and path.stem not in LABS:
            return None
        if name.startswith("apps/ida-lab/") and path.name == "index.html":
            return "Interactive"
        if name.startswith(("apps/", "papers/one-law-")) or path.name == "template.html":
            return None
    kind = TYPES.get(path.suffix.lower())
    if kind == "PDFs":
        # These PDFs are individual charts used by their parent manuscript.
        if (name.startswith(SERIES) and path.stem != "paper") or (
            name.startswith("experiments/2026-12-19-measurements/")
            and ("/manuscript/" in name or "/source/source/" in name
                 or path.stem in {"two-stations", "jobs", "rare"})
        ):
            return "Media"
    return kind


def catalogue():
    raw = subprocess.check_output(["git", "ls-files", "--cached", "-z"], cwd=ROOT)
    tracked = {p.decode("utf-8") for p in raw.split(b"\0") if p}
    series = json.loads(load(SERIES + "catalog.json"))
    proofs = json.loads(load("proofs/index.json"))
    titles = {row["path"]:row["title"] for row in proofs["files"]}
    counts = Counter(row["path"] for row in proofs["theorems"] if not row["private"])
    primary = {row["pdf"]:row["title"] for row in series}
    id_by_pdf = {row["pdf"]:row["id"] for row in series}
    contexts = {}
    for row in series:
        if row["pdf"] not in tracked:
            raise SystemExit("Missing paper " + row["pdf"])
        key = str(PurePosixPath(row["guide"]).parent) + "/"
        if key in contexts:
            contexts[key] = contexts[key].split(" · ")[0] + " / " + row["id"]
        else:
            contexts[key] = row["id"] + " · " + row["title"]
    for name in sorted(tracked):
        if re.fullmatch(INSIDE + r"\d\d-[^/]+/README.md", name):
            prefix = name[:-len("README.md")]
            contexts[prefix] = prefix[len(INSIDE):][:2] + " · " + heading(name)
        if name.endswith(".md") and name.startswith(OCT + "papers/"):
            primary[OCT + "pdf/" + PurePosixPath(name).stem + ".pdf"] = heading(name)
    contexts[CONTROL] = "Clock tests"
    primary[CONTROL + "When-the-Clocks-Cross.pdf"] = "When the clocks cross"
    primary[CONTROL + "One-Reference-Many-Readers.pdf"] = "One reference, many readers"
    primary[CONTROL + "A-Note-for-Tomorrow.pdf"] = "A note for tomorrow"
    primary[CONTROL + "Which-Question-Comes-Later.pdf"] = "Which question comes later?"
    primary[CONTROL + "A-Room-That-Measures.pdf"] = "A room that measures"
    primary[CONTROL + "Three-Carriers.pdf"] = "Three carriers and one rule for rest"
    primary[CONTROL + "What-an-Energy-Record-Misses.pdf"] = "What an energy record misses"
    entries = []
    for name in sorted(tracked):
        # Rendered mirrors share the originals in the offline catalogue.
        if name.startswith(("papers/records-2026-12-22/read/", "site/records/")):
            continue
        path = PurePosixPath(name)
        kind = kind_of(name, path)
        if not kind:
            continue
        if path.is_absolute() or ".." in path.parts or not (ROOT / name).is_file():
            raise SystemExit("Missing or invalid library path " + name)
        shelf = next((label for prefix,label in SHELVES.items() if name.startswith(prefix)), "Research guides")
        context = next((title for prefix,title in contexts.items() if name.startswith(prefix)), "")
        if context and name.startswith("experiments/"):
            shelf = SHELVES[SERIES]
        title = primary.get(name) or titles.get(name) or ""
        if path.suffix in (".md", ".html"):
            title = heading(name)
        elif path.suffix == ".pdf" and name.startswith(INSIDE) and context:
            title = context.split(" · ",1)[-1]
        elif path.name == "paper.tex" and context:
            title = context.split(" · ",1)[-1]
        title = title or pretty(path.stem)
        if name in id_by_pdf:
            context = id_by_pdf[name]
        elif context.endswith(" · " + title):
            context = context.split(" · ",1)[0]
        if kind == "Lean" and counts[name]:
            n = counts[name]
            context = " · ".join(x for x in [context, f"{n} indexed declaration" + ("s" if n>1 else "")] if x)
        entries.append([name, kind, shelf, title, context])
    # Keep the current correction within reach of readers of the historical papers.
    first = [CONTROL + "What-an-Energy-Record-Misses.pdf", INSIDE + "CORRECTION.md",
             INSIDE + "18-boundary/The-Cost-of-a-Boundary.pdf", "site/pictures/index.html"]
    order = list(dict.fromkeys(SHELVES.values())) + ["Research guides"]
    kinds = list(dict.fromkeys(TYPES.values()))
    def sort_key(row):
        name, kind, shelf, _, _ = row
        return (first.index(name) if name in first else len(first), kinds.index(kind),
                order.index(shelf), id_by_pdf.get(name, ""), name)
    return sorted(entries, key=sort_key)


def reading_order():
    """Render the guide's headings, links, emphasis and tables without a server."""
    source=(OUT.parent/"reading-order.md").read_text(encoding="utf8")
    slugs=set()
    anchors=set()
    def inline(value):
        def link(match):
            title,path=match.groups()
            public = "https://thantiklermcirony.github.io/bounded-observer/"
            if path.startswith(public):
                # Prefer the original, self-contained study to its hosted copy.
                local = path[len(public):]
                app = {"ida-invitation.html":"Invitation", "ida-pause.html":"Pause",
                       "ida-silence.html":"Silence"}.get(local)
                if app:
                    path = f"../apps/ida-lab/{app}/index.html"
                elif re.fullmatch(r"records/Inside-R[0-9]+/index.html",local):
                    study = local.split("/",1)[1]
                    found = list((ROOT/"papers").glob("*/"+study))
                    if len(found) != 1:
                        raise ValueError("No unique archived study for "+local)
                    path = "../"+found[0].relative_to(ROOT).as_posix()
                else:
                    path = "../site/"+local
            if path.startswith("#"):
                anchors.add(path[1:])
            else:
                target=(OUT.parent/path.split("#",1)[0]).resolve()
                if not target.is_relative_to(ROOT) or not target.is_file():
                    raise ValueError("Missing guide link "+path)
            return '<a href="'+path+'">'+title+'</a>'
        value=re.sub(r"\[([^\]]+)\]\(([^)]+)\)",link,html.escape(value))
        return re.sub(r"\*\*(.*?)\*\*",r"<strong>\1</strong>",value)
    out=[]
    for chunk in source.strip().split("\n\n"):
        lines=chunk.splitlines()
        if chunk.startswith("#"):
            marks,title=chunk.split(" ",1)
            n=len(marks)
            slug=re.sub(r"[^\w -]","",title.lower()).replace(" ","-")
            if slug in slugs or n not in (1,2,3):
                raise ValueError(title)
            slugs.add(slug)
            out.append(f'<h{n} id="{slug}">{inline(title)}</h{n}>')
        elif chunk.startswith("|"):
            headers=[x.strip() for x in lines[0][1:-1].split("|")]
            out.append("<table><thead><tr>"+"".join('<th scope="col">'+inline(x)+"</th>" for x in headers)+"</tr></thead><tbody>")
            for line in lines[2:]:
                cols=[x.strip() for x in line[1:-1].split("|")]
                if len(cols)!=len(headers):
                    raise ValueError(line)
                out.append("<tr>"+"".join('<td data-label="'+html.escape(k)+'">'+inline(x)+"</td>" for k,x in zip(headers,cols))+"</tr>")
            out.append("</tbody></table>")
        elif chunk.startswith("- "):
            out.extend("<p>"+inline(line[2:])+"</p>" for line in lines)
        else:
            out.append("<p>"+inline(chunk)+"</p>")
    if anchors-slugs:
        raise ValueError(anchors-slugs)
    return "\n".join(out)

PAGE = r"""<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width, initial-scale=1">
<title>Offline file finder · The Bounded Observer</title>
<style>
:root{--ink:#0c3237;--muted:#425e60;--paper:#fbf8ef;--green:#006659;--warm:#a43b21;--line:#c7d5cc;--wash:#e5efe7}
*{box-sizing:border-box}
body{margin:0;color:var(--ink);background:var(--paper);font:16px/1.55 "Segoe UI",system-ui,sans-serif}
a{color:var(--green);text-underline-offset:.19em}
a:hover{color:var(--warm)}
:focus-visible{outline:3px solid #b3481c;outline-offset:3px}
.wrap{max-width:1150px;margin:auto;padding:0 clamp(18px,4vw,50px)}
header{border-bottom:1px solid var(--line)}
nav,nav div,.row,#filters,.meta{display:flex;align-items:center;gap:10px;flex-wrap:wrap}
nav{justify-content:space-between;padding:19px 0;font-size:.91rem}
nav div{column-gap:21px}
.brand{text-transform:uppercase;letter-spacing:.13em;font-weight:750;color:var(--ink);text-decoration:none;font-size:.85rem}
.intro{display:grid;grid-template-columns:1.7fr 1fr;align-items:center;gap:34px;margin:36px 0 27px}
h1{margin:0 0 .18em;font:normal clamp(2.45rem,5vw,4rem)/1.12 Georgia,serif;letter-spacing:-.03em}
p{margin:0;color:var(--muted)}
.intro p{max-width:62ch}
aside{padding:13px 18px;background:var(--wash);border-left:3px solid var(--green);font-size:.92rem}
.row{align-items:end}
label{display:grid;font-size:.86rem;font-weight:650;gap:5px;flex:1 1 230px;min-width:0}
label:first-child{flex:2 1 310px}
input,select,button{color:inherit;background:#fffef9;border:1px solid #98aea4;font:400 1rem/1.4 "Segoe UI",system-ui,sans-serif;padding:11px 13px;border-radius:6px;min-width:0}
input,select{height:49px;width:100%}
button{cursor:pointer;font-size:.93rem;font-weight:600}
#filters{margin:16px 0;gap:7px}
#filters button{border-radius:2em;padding:7px 13px;font-size:.9rem}
button:hover{background:var(--wash)}
button[aria-pressed=true]{background:var(--ink);color:white;border-color:var(--ink)}
.count{font-size:.8rem;font-weight:400;opacity:.88;margin-left:6px;font-variant-numeric:tabular-nums}
.meta{justify-content:space-between;margin-top:22px;font-size:.92rem}
#clear{border:0;background:none;color:var(--green);text-decoration:underline;text-underline-offset:.2em;padding:8px 2px}
ul{list-style:none;margin:7px 0 18px;padding:0;border-top:1px solid var(--line)}
li{display:grid;grid-template-columns:66px 1fr auto;gap:17px;align-items:center;border-bottom:1px solid var(--line);padding:16px 2px}
li>div{min-width:0;overflow-wrap:anywhere}
.title{font-size:1.08rem;font-weight:650;text-decoration:none;line-height:1.28}
.title:hover{text-decoration:underline}
.file{color:var(--muted);font-size:.81rem;margin-top:3px;font-family:Consolas,monospace;overflow-wrap:anywhere}
.shelf{font-size:.82rem;font-weight:600;line-height:1.4;color:var(--muted);margin-bottom:4px}
.tile{height:50px;width:66px;object-fit:contain;border-radius:5px;background:var(--wash);font-size:.82rem;display:grid;place-items:center;color:var(--green);font-weight:bold;letter-spacing:.045em}
li[data-type=PDFs] .tile{background:#f3e7db;color:#87341a}
li[data-type=Lean] .tile{background:#e6eaf2;color:#354d79}
.kind{font-size:.8rem;color:var(--muted);text-align:right;max-width:115px}
#more{display:block;margin:23px auto 0;padding-inline:26px}
[hidden]{display:none!important}
footer{margin:35px 0;color:var(--muted);font-size:.9rem;border-top:1px solid var(--line);padding-top:16px}
@media(max-width:730px){.intro{display:block;margin:25px 0}aside{margin-top:17px}.kind{display:none}li{grid-template-columns:48px 1fr;gap:12px}.tile{width:48px;height:43px;font-size:.74rem}.row{display:grid;grid-template-columns:1fr}nav div{column-gap:14px}.title{font-size:1rem}}
article{display:none;margin:32px 0 60px;overflow-wrap:anywhere}
article:target,article:has(:target){display:block}
main:has(article:target) #search,main:has(article :target) #search{display:none}
article p{margin:14px 0;max-width:91ch}
article h2{margin:40px 0 14px;font:normal clamp(1.5rem,3vw,2.2rem)/1.15 Georgia,serif}
article h3{margin:25px 0 9px}
article table{width:100%;border-collapse:collapse;font-size:.94rem;line-height:1.5}
article :is(th,td){padding:14px;text-align:left;vertical-align:top;border-bottom:1px solid var(--line)}
article th{color:white;background:var(--ink)}
article td:first-child{width:28%;font-weight:600}
article td:nth-child(2){background:var(--wash)}
article h2,article h3{scroll-margin-top:20px}
.return{display:inline-block;margin:18px 0;font-weight:bold}
@media(max-width:730px){
article :is(table,tbody,tr,td){display:block}
article thead{position:absolute;clip-path:inset(100%);width:1px;height:1px;overflow:hidden}
article td:first-child{width:100%}
article td:before{content:attr(data-label);display:block;text-transform:uppercase;color:var(--muted);font-size:.73rem;letter-spacing:.06em;font-weight:bold;margin-bottom:4px}
article tr{border:1px solid var(--line);border-radius:8px;overflow:hidden;margin:14px 0}
}
</style>
</head>
<body id="finder">
<header><div class="wrap"><nav aria-label="Primary">
<a class="brand" href="../README.md">The Bounded Observer</a>
<div><a href="#finder">Find a file</a><a href="#order">Reading order</a><a href="../proofs/README.md">Proof guide</a><a href="claims.md">Claims</a></div>
</nav></div></header>
<main class="wrap">
<article id="order">
<a class="return" href="#finder">← Find a file</a>
__ORDER__
<a class="return" href="#finder">← Find a file</a>
</article>
<div id="search">
<div class="intro"><div><h1>Offline file finder</h1>
<p>Find a paper, follow a proof or open an illustration. The <a href="#order">reading order</a> explains what each result establishes and where its assumptions enter.</p></div>
<aside><strong>Keep the folders together.</strong> Extract the entire repository before opening this page. Source files may open as text or download. Some demos need a local server.</aside></div>
<noscript>Turn on JavaScript for local search or follow the reading order above.</noscript>
<section aria-label="Find a file">
<div class="row">
<label>Search titles, collections and paths<input type="search" id="term" placeholder="Try gravity, clock, emotion or a file name" autocomplete="off"></label>
<label>Collection<select id="shelf"><option value="">All collections</option></select></label>
</div>
<div id="filters" role="group" aria-label="Format"></div>
<div class="meta"><p id="total" role="status"></p><button id="clear" type="button">Reset filters</button></div>
<ul id="list" aria-label="Matching files"></ul>
<button id="more" type="button" hidden>Show more files</button>
</section>
<footer><p>Counts refer to files. A paper can have several formats. Individual files inside ZIPs are listed separately only when also unpacked in the repository. Check the <a href="../papers/inside-2026-12-20/PROOFS.md">Inside proof guide</a> for archived proofs and the <a href="../papers/inside-2026-12-20/CORRECTION.md">area correction</a> before using the original area argument.</p></footer>
</div></main>
<script type="application/json" id="catalog">__DATA__</script>
<script>
'use strict';
const el = id => document.getElementById(id);
const files = JSON.parse(el('catalog').textContent);
const labels = {PDFs:'PDF documents',Text:'Markdown',Lean:'Lean source',Media:'Media',Interactive:'HTML',Archives:'ZIP archive',TeX:'TeX source'};
const normal = s => s.toLowerCase().normalize('NFD').replace(/[\u0300-\u036f]/g,'');
const corpus = files.map(r => normal(r.join(' ')+' '+labels[r[1]]));
const batch=32;
let kind='All', limit=batch;
const buttons=new Map();
for(const name of [...new Set(files.map(r=>r[2]))].sort()){
  el('shelf').add(new Option(name,name));
}
function node(tag,text,cls){
  const element=document.createElement(tag);
  if(text!==undefined) element.textContent=text;
  if(cls) element.className=cls;
  return element;
}
for(const name of ['All',...Object.keys(labels)]){
  const button=node('button',name);
  button.type='button';
  const count=node('span','','count');
  button.append(count);
  button.onclick=()=>{kind=name;update()};
  buttons.set(name,{button,count});
  el('filters').append(button);
}
function render([path,type,group,title,context]){
  const item=node('li'), url='../'+path.split('/').map(encodeURIComponent).join('/');
  item.dataset.type=type;
  const ext=path.split('.').pop().toUpperCase();
  const picture=/^(PNG|SVG|WEBP)$/.test(ext);
  const tile=node(picture?'img':'span',picture?undefined:ext,'tile');
  if(picture){tile.alt='';tile.loading='lazy';tile.src=url}
  const entry=node('div'), link=node('a',title,'title');
  link.href=path==='docs/reading-order.md'?'#order':url;
  entry.append(node('div',[group,context].filter(Boolean).join('  /  '),'shelf'),link,node('div',path,'file'));
  item.append(tile,entry,node('span',type==='PDFs'?'Document':labels[type],'kind'));
  return item;
}
function update(more=false){
  const terms=normal(el('term').value).trim().split(/\s+/);
  const shelf=el('shelf').value;
  const selected=files.filter((r,i)=>(!shelf||r[2]===shelf)&&terms.every(q=>corpus[i].includes(q)));
  for(const [name,{button,count}] of buttons){
    button.setAttribute('aria-pressed',String(name===kind));
    count.textContent=String(name==='All'?selected.length:selected.filter(r=>r[1]===name).length);
  }
  const hits=selected.filter(r=>kind==='All'||r[1]===kind);
  const start=more?limit:0;
  if(!more){el('list').replaceChildren();limit=batch}else{limit+=batch}
  const rows=hits.slice(start,limit).map(render);
  el('list').append(...rows);
  const n=hits.length;
  el('total').textContent=n?'Showing '+Math.min(n,limit)+' of '+n+(n===1?' file':' files'):'No matching files. Try a different term or clear the filters.';
  el('more').hidden=n<=limit;
  if(more&&rows.length) rows[0].querySelector('a').focus({preventScroll:true});
}
el('more').onclick=()=>update(true);
el('clear').onclick=()=>{kind='All';el('term').value='';el('shelf').value='';update();el('term').focus()};
el('term').oninput=el('shelf').onchange=()=>update();
update();
</script>
</body>
</html>
"""


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--check", action="store_true", help="Detect stale output without writing files.")
    args = parser.parse_args()
    rows = catalogue()
    data = json.dumps(rows, ensure_ascii=False, separators=(",", ":")).replace("<", r"\u003c")
    result = PAGE.replace("__DATA__", data).replace("__ORDER__",reading_order())
    # Keep generated HTML readable in diffs.
    result = result.replace('],["', '],\n["')
    if args.check:
        if not OUT.exists() or OUT.read_text(encoding="utf-8") != result:
            raise SystemExit("Stale library. Run python docs/build_library.py.")
        for link in re.findall(r'href="([^"]+)"', PAGE):
            if link.startswith("#"):
                continue
            path = (OUT.parent / link).resolve()
            if not path.is_relative_to(ROOT) or not path.is_file():
                raise SystemExit("Broken navigation link " + link)
    else:
        OUT.write_bytes(result.encode("utf-8"))
    print(len(rows), "files", dict(Counter(row[1] for row in rows)))


if __name__ == "__main__":
    main()
