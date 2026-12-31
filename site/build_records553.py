"""Build the interactive label comparison and the R546–R553 study index."""
import html
import json
import sys
from pathlib import Path

import discovery as d
from navigation import PROGRAMME

here = Path(__file__).resolve().parent
data = json.loads((here.parent / d.FLAG_STUDIES).read_text("utf8"))["studies"]
assert [r["id"] for r in data] == [f"R{i}" for i in range(546, 554)]
def nav_link(url, label):
    active = ' aria-current="page"' if url == 'records553.html' else ''
    return f'<a href="{url}"{active}>{html.escape(label)}</a>'

nav = "".join(nav_link(u, t) for u, t in PROGRAMME)
studies = "".join(f'<li id="{r["id"]}"><span>{r["id"]}</span><h3><a href="{d.PAGE_OF+r["overview"]}">{html.escape(r["title"].removeprefix("R553 · "))}</a></h3><a href="{d.PAGE_OF+r["guide"]}">Evidence ↗</a></li>' for r in reversed(data))
page = """<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>R553 · What survives when a label is erased? · The Bounded Observer</title>
<meta name="description" content="Move four tokens between two labels. See how a rejected signal measures a difference, then inspect the Lean proof and eight studies of quantum records.">
<link rel="icon" href="media/mark.svg" type="image/svg+xml">
<link rel="stylesheet" href="edition.css">
<link rel="related" type="application/json" href="__DATA__" title="Study files and checks for R546–R553">
<style>
.wrap{width:min(1140px,92%);margin:auto}.mast .bar{flex-wrap:wrap}.lab{max-width:990px;padding:clamp(26px,5vw,66px) 0 50px}
.lab h1{font:500 clamp(40px,6vw,74px)/1.04 Georgia,serif;max-width:800px;letter-spacing:-.04em;margin:.28em 0}
.lab h2{font:500 clamp(28px,4vw,40px)/1.1 Georgia,serif;margin:1.35em 0 .5em}
.lab p{max-width:70ch;line-height:1.6}.lab .lead{font-size:clamp(17px,2.1vw,21px);max-width:65ch}
.eyebrow,.lab li span,.dial small{font:bold 12px/1.4 system-ui;letter-spacing:.08em;text-transform:uppercase}
.bench{margin:26px 0 14px;background:#0a3936;color:#f7f5e9;border-radius:18px;overflow:hidden;display:grid;grid-template-columns:1.2fr 1fr}
.tray,.meters{padding:clamp(17px,3.2vw,38px)}.meters{background:#10504b}
.tray-row{display:flex;align-items:center;gap:12px;border-bottom:1px solid #ffffff40;min-height:66px}
.tray-row b{font:600 15px system-ui;width:62px}.tray-row small{color:#ceeadd;margin-left:auto;font-size:14px}.pieces{display:flex;gap:13px;align-items:center}.orb,.gem{display:inline-block;width:20px;height:20px;background:#86e1c3;border-radius:50%}
.gem{background:#ffd196;transform:rotate(45deg);border-radius:2px;width:17px;height:17px}
.options{display:flex;gap:6px;flex-wrap:wrap;margin-top:20px}
.lab button{border:1px solid #bbdacf;color:#fff;background:transparent;font:600 14px system-ui;padding:10px 14px;cursor:pointer;border-radius:30px}
.lab button[aria-pressed=true]{background:#e4f5d5;color:#073631}.lab button:focus-visible{outline:3px solid #f5c584;outline-offset:3px}
.dial{display:grid;grid-template-columns:1fr 1fr;gap:12px}.dial small{display:block;color:#ceeadd}.dial strong{font:normal 50px Georgia,serif}
.lab .bench p,.lab .bench b{color:inherit}.meter{border-radius:5px;display:flex;overflow:hidden;height:14px;background:#082e2e;margin:12px 0}
#yes{background:#86e1c3;width:50%}#no{background:#ffd196;width:0}.lab ol{padding:0;list-style:none}
.lab li{display:grid;grid-template-columns:60px 1fr auto;gap:12px;align-items:center;padding:17px 0;border-top:1px solid #9eb4a9}
.lab li h3{margin:0;font:500 21px/1.3 Georgia,serif}.lab li>a{font-size:14px}
.lab a{color:#0a514d;text-decoration:underline;text-underline-offset:3px}.lab .go{display:inline-block;font-weight:650}
.dial>div:first-child strong{color:#86e1c3}.dial>div+div strong{color:#ffd196}
@media(max-width:690px){.bench{grid-template-columns:1fr}.lab li{grid-template-columns:46px 1fr}.lab li>a{grid-column:2}.lab h1{font-size:38px}.dial strong{font-size:39px}.tray-row{min-height:50px}.lab button{padding-inline:10px}}
@media(max-width:355px){.lab button{padding-inline:7px;font-size:13px}}
</style>
</head><body>
<a class="skip" href="#main">Skip to experiment</a>
<header class="mast"><div class="wrap bar"><a class="brand" href="index.html"><img src="media/mark.svg" alt="" width="38" height="38">The Bounded Observer</a>
<nav class="links" aria-label="Primary">__NAV__<a class="git" href="__REPO__">GitHub ↗</a></nav></div></header>
<main id="main" class="wrap lab"><div class="eyebrow">R546–R553 · 1 January 2027 · Daniel John Murray</div>
<h1>What survives when a label is erased?</h1>
<p class="lead">Four tokens, two labels. One detector sees which label each token carries. Another forgets the labels. Move the tokens and watch which number stays put.</p>
<div class="bench">
<div class="tray"><div class="eyebrow">Read the labels</div>
<div class="tray-row"><b>Label A</b><span class="pieces" id="p" role="img" aria-label="1 circle and 1 diamond"><i class="orb"></i><i class="gem"></i></span><small>Score <span id="score-p">2</span></small></div>
<div class="tray-row"><b>Label B</b><span class="pieces" id="q" role="img" aria-label="1 circle and 1 diamond"><i class="orb"></i><i class="gem"></i></span><small>Score <span id="score-q">2</span></small></div>
<div class="options" role="group" aria-label="Assign the tokens" hidden><button type="button" aria-pressed="true">Match</button><button type="button" aria-pressed="false">Move one</button><button type="button" aria-pressed="false">Sort by shape</button></div></div>
<div class="meters" aria-live="polite" aria-atomic="true"><div class="dial"><div><small>Accepted</small><strong>4</strong></div><div><small>Rejected</small><strong id="reject">0</strong></div></div>
<div class="meter" aria-hidden="true"><div id="yes"></div><div id="no"></div></div><p id="comparison">Both labels score 2. All 4 units pass because the two lists match.</p></div></div>
<noscript><p>Move one circle to A and the scores become 5 and 1. Four units pass and two are rejected. Sort by shape and both labels score 4. Four units pass and four are rejected. <a href="index.html#swap">Try the swap without JavaScript.</a></p></noscript>
<p>In this model, square the number of circles and the number of diamonds under each label, then add the squares. The accepted score ignores the assignment. It must stay at four because the same two circles and two diamonds are present throughout. The rejected score is the remaining total.</p>
<h2>Why a difference appears</h2>
<p>In the matched arrangement the detector must accept everything. That fixes acceptance for every rearrangement of these four tokens. The rejected score becomes exactly half the sum of the squared differences in counts. The numbers here are scores, so they can exceed one.</p>
<p>R553 proves what the analogous rule means for whole tables of journeys. With the stated rules for joining, reversing, duplicating and exchanging records, consistent readouts are equivalent to a single finite complex matrix description. This is a mathematical result. A real apparatus would need independent checks of its calibration and which labels it can discard.</p>
<p><a class="go" href="__SRC__Draft-R553/Flags.md">Read the argument ↗</a> · <a href="__SRC__Draft-R553/Archive.lean">Inspect the Lean proof</a> · <a href="__SRC__Draft-R553/Port.md">Where an apparatus could fail</a></p>
<h2>Eight steps, in reverse order</h2>
<p>Start from the conclusion or <a href="__SRC__R546-R553.md">follow the original sequence</a>. Each evidence guide separates formal results, written arguments and calculations.</p>
<ol>__STUDIES__</ol>
<p><a href="__SRC__CHECKS.md">Reproduce the work</a> · <a href="__PROOF__">Lean proof guide</a> · <a href="__DATA__">Study files (JSON)</a> · <a href="records545.html">Previous studies</a> · <a href="__PROFILE__">Follow Daniel on GitHub</a></p></main>
<script>
const byId=id=>document.getElementById(id);
const options=[...document.querySelectorAll('.options button')];
function place(id,x,y){
 const el=byId(id);
 el.innerHTML='<i class="orb"></i>'.repeat(x)+'<i class="gem"></i>'.repeat(y);
 el.setAttribute('aria-label',x+(x===1?' circle and ':' circles and ')+y+(y===1?' diamond':' diamonds'));
}
options.forEach((button,i)=>button.addEventListener('click',()=>{
 const [x,y]=[[1,1],[2,1],[2,0]][i];
 options.forEach((b,t)=>b.setAttribute('aria-pressed',String(t===i)));
 place('p',x,y);place('q',2-x,2-y);
 const a=x*x+y*y,b=(2-x)**2+(2-y)**2,r=a+b-4;
 byId('score-p').textContent=a;
 byId('score-q').textContent=b;
 byId('reject').textContent=r;
 byId('no').style.width=(r*12.5)+'%';
 byId('comparison').textContent=['Both labels score 2. All 4 units pass because the two lists match.','Label A scores 5 and B scores 1. Four units pass and 2 are rejected.','Each label scores 4. Four units pass and 4 are rejected.'][i];
}));
document.querySelector('.options').hidden=false;
</script>
</body></html>
"""
for key, value in (("NAV",nav),("REPO",d.REPO),("SRC",d.PAGE_OF+d.FLAGS),("STUDIES",studies),("PROFILE",d.PROFILE),
                   ("PROOF",d.PAGE_OF+"proofs/relay546.md"),("DATA",d.RAW+d.FLAG_STUDIES)):
    page=page.replace("__"+key+"__",value)
target=here/"records553.html"
page=d.put(page,target.name)
if "--check" in sys.argv:
    if page != target.read_text("utf8"):
        raise SystemExit("Regenerate records553.html")
else:
    target.write_text(page,encoding="utf8",newline="\n")
print("R553 label comparison and eight study links checked.")
