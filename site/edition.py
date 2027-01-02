"""Current edition. Python standard library. The registries own the counts, labels and paths."""
from pathlib import Path
from html import escape as E
from collections import Counter
import json, re
import navigation as nav
import record_pages
import relay309 as records309
import relay327 as records327
import relay334 as records334
import relay363 as records363
import observation as obs
import holding as saved
import signals140 as signal
import discovery as d

S=Path(__file__).resolve().parent
R=S.parent
G=d.PAGE_OF
RECORDS309=G+records309.ROOT
RECORDS327=G+records327.ROOT
RECORDS334=G+records334.ROOT
RECORDS363=G+records363.ROOT
RECORDS412=G+record_pages.REVIEW
RECORDS500=G+d.FEEDBACK
RECORDS545=G+d.PATHS
RECORDS553=G+d.FLAGS
READER601=G+d.READER
GUIDE601=READER601+'README.md'
DRAFT601=G+d.SIGNS_DRAFT
DRAFT600=G+d.ROOM_DRAFT
PAPER600=G+d.ROOM_PDF
PROOF601=G+'proofs/relay601.md'
GUIDE574=G+d.RETURNS+'README.md'
PLAIN573=G+d.RETURNS+'Where-we-stand-R573.md'
PLAIN574=G+d.RETURNS+'Where-we-stand-R574.md'
DRAFT574=G+d.RETURNS_DRAFT
DRAFT573=G+d.ODDS_DRAFT
PAPER574=G+d.RETURNS_PDF
PAPER573=G+d.ODDS_PDF
REVIEW574=d.RAW+d.RETURNS_REVIEW
REVIEW573=d.RAW+d.ODDS_REVIEW
CIRCUITS574=d.FOLDER_OF+d.RETURNS_DRAFT+'circuits'
GUIDE572=G+d.SCALES+'README.md'
DRAFT572=G+d.SCALES_DRAFT
PLAIN572=G+d.SCALES+'Where-we-stand-R572.md'
PAPER572=G+d.SCALES_PDF
REVIEW572=d.RAW+d.SCALES_REVIEW
MARKS571='papers/marks-2027-01-02/'
DRAFT571=MARKS571+'Draft-R571/'
PAPER571=G+DRAFT571+'paper/The-Missing-Record.pdf'
REVIEW571=d.RAW+'papers/Bounded-Observer-R571-review.zip'
CASEBOOK=G+'branches/computing/Contributions.md'
STUDY_FILES=d.STUDIES
T=d.FOLDER_OF
F='papers/from-inside-2026-12-17/'
O='papers/one-law-2026-12-17/'
def read(path):
    return json.loads((R/path).read_text(encoding='utf8'))
ledger=read('registry/claims.json')
claims=ledger['claims']
proof=read('proofs/index.json')
cat=read('observatory/catalog.json')
papers=read('registry/publications.json')['publications']
marks=Counter(c['mark'] for c in claims)
kinds={'P':'Proved under premises','D':'Derivation under review','H':'Hypothesis','F':'Failed extension'}
public=[r for r in proof['theorems'] if not r.get('private')]
def a(href,name,cls=''):
    return f'<a class="{cls}" href="{E(href)}">{E(name)}</a>'
def local(path):
    if path.startswith('https:'):return path
    assert (R/path).exists(),path
    if path.startswith('site/'):return path[5:]
    return (T if (R/path).is_dir() else G)+path
def links(pairs):
    return '<div class="browse">'+''.join(a(url,name) for url,name in pairs)+'</div>'
def block(title,body,id=''):
    anchor=f' id="{id}"' if id else ''
    return f'<section class="block"{anchor}><h2>{title}</h2>{body}</section>'
def note(title,text):
    return f'<aside class="callout"><h3>{title}</h3><p>{text}</p></aside>'
def row(name,info,urls=(),id='',number=''):
    anchor=f' id="{id}"' if id else ''
    n=f'<span class="num">{number}</span>' if number else ''
    return f'<div class="row"{anchor}>{n}<h3>{E(name)}</h3><div><p>{info}</p>{links(urls) if urls else ""}</div></div>'
def op(tag,title,text):
    return f'<div class="opener"><p class="over">{tag}</p><h1>{title}</h1><p class="lede">{text}</p></div>'
def shell(slug,title,desc,body,script=False):
    page=slug+'.html'
    active='project.html' if slug=='perspective' else page
    items=''.join('<a href="'+url+'"'+(' aria-current="page"' if active==url else '')+'>'+name+'</a>' for url,name in nav.PROGRAMME)
    return d.put(f'''<!doctype html>
<html lang="en"><head>
<meta charset="utf-8"><meta name="viewport" content="width=device-width,initial-scale=1">
<title>{E(title)} · The Bounded Observer</title>
<meta name="description" content="{E(desc)}">
<link rel="icon" href="media/mark.svg" type="image/svg+xml">
<link rel="stylesheet" href="edition.css">
{'<script src="search.js" defer></script>' if script else ''}
</head><body>
<a class="skip" href="#main">Skip to content</a>
<header class="mast"><div class="wrap bar"><a class="brand" href="index.html"><img src="media/mark.svg" width="38" height="38" alt="">The Bounded Observer</a>
<nav class="links" aria-label="Primary">{items}<a class="git" href="{d.REPO}">GitHub ↗</a></nav></div></header>
<main id="main" class="{'home' if slug=='index' else 'wrap'}">{body}</main>
<footer class="wrap end"><div><a rel="author" href="{d.PROFILE}">Daniel John Murray</a> · <a href="{d.ORCID}">ORCID</a><br>Ongoing research · {d.in_words(d.READER_DAY)}</div>
{links([('history.html','History'),('llms.txt','For AI'),(G+'CONTRIBUTING.md','Contribute'),(G+'CITATION.cff','Cite'),(G+'LICENSE-CONTENT','Reuse')])}</footer>
</body></html>
''',page)

def recent_labs():
    """Only link demonstrations supplied by the dated study."""
    return [('records/'+r['folder']+'/index.html',r['code']+' · '+r['title'])
            for series in (records363,records334,records327,records309) for r in reversed(series.ENTRIES)
            if (R/series.ROOT/r['folder']/'index.html').is_file()]

def quick_links():
    # One directory for the home page. Direct links into the Observatory
    # use the same catalogue and anchors as the extension pages.
    groups=[
        ("Start here", '<circle cx="16" cy="16" r="13"/><path d="M5 19Q14 5 26 12Q25 24 5 19Z"/><circle class="dot" cx="23" cy="11" r="3"/>', [
            (G+'docs/programme-overview.md','The programme in full'),
            ('signs601.html','R601 · Try the sign test'),
            ('room600.html','R600 · A Room for a Record'),
            (GUIDE601,'R575–R601 · Study guide'),
            (DRAFT574+'Monitor.md','R574 · Five ticks'),
            (DRAFT573+'README.md','R573 · Four bits and a ruler'),
            (GUIDE572,'R572 · One scale per vertex'),
            (G+MARKS571+'README.md','R571 · The Missing Record'),
            ('records570.html','R554–R570 · Making a record'),
            ('records553.html','R546–R553 · Erasing a label'),
            (CASEBOOK,'Upstream software casebook'),
            ('records545.html','R501–R545 · Comparisons and prediction'),
            ('records500.html','R452–R500 · From clocks to feedback'),
            ('records.html','Research collections and models'),
            ('records.html#records412','R412–R451 · What must a record keep?'),
            ('records.html#records363','R363–R411 · How far can a finite test go?'),
            ('records.html#records334','R334–R362 · Who supplies the question?'),
            ('records.html#records327','R327–R333 · What changes when we compare?'),
            ('records.html#records309','R309–R326 · What a record costs'),
            ('records.html#records252','R252–R308 · Motion, memory and the observer'),
            ('records.html#records237','R237–R251 · Signals, clocks and charge'),
            ('records.html#waves','R192–R236 · Geometry, matter and gravity'),
            (G+'papers/relay-2026-12-25/R188-R191.md','R188–R191 · What can a clock establish?'),
            ('records.html#relay','R141–R191 · From clocks to local measurements'),
            ('records.html#signal',signal.SPAN+' · The cost of a signal'),
            ('records.html#holding',saved.SPAN+' · Keeping the first answer'),
            ('records.html#observation',obs.SPAN+' · Which laws can a detector see?'),
            ('records.html#return','R78–R101 · What the record keeps'),
            ('records/00-RELAY.html','Catch the clock in the act'),
            ('observer.html','Who checks the observer?'),
            (G+'docs/reading-order.md','What each result establishes'),
            ('perspective.html','Your perspective'),
            ('project.html','The mathematics'),
            ('intro.pdf','Introduction · PDF'),
            ('pictures/index.html','Moving pictures'),
            ('philosophy/book.html','Six essays')]),
        ("Observatory", '<path d="M5 25h22M7 25V15h18v10M7 15a9 9 0 0 1 18 0M16 15l11-11"/><circle class="dot" cx="16" cy="15" r="3"/>', [
            ('rescue-window.html','Accepted article · Finite rescue windows'),
            ('records545/R545.html','R545 · Test the next step'),
            (RECORDS500+'Draft-R500/Feedback.md','R500 · Feedback after a guess'),
            ('#two-records','R451 · Two detectors'),
            (RECORDS412+'Where-we-stand-R451.md','R451 · Two physical records'),
            ('records/Draft-R444/index.html','R444 · Set the memory budget'),
            ('records/Draft-R442/index.html','R442 · Choose when to stop'),
            *recent_labs()[:2],
            ('records/Inside-R308/index.html','R308 · Choose when to look'),
            ('records/Inside-R251/index.html','R251 · Compare two rings'),
            ('records/Inside-R250/index.html','R250 · Watch for a return'),
            ('records/Inside-R236/index.html','R236 · A detector that gravitates'),
            ('records/Inside-R235/index.html','R235 · Two clocks in a wave'),
            ('records/Inside-R223/index.html','R223 · Two geometries'),
            ('records/Inside-R204/index.html','R204 · What every pair can miss'),
            ('records/Inside-R191/index.html','R191 · Compare two clocks'),
            ('records/Inside-R190/index.html','R190 · Reverse the order'),
            ('records/Inside-R187/index.html','R187 · Try two clock rules'),
            ('#clock-test','R187 · The prediction'),
            ('#third-clock','R181 · Hidden interactions'),
            ('#one-clock','R175 · Gravity'),
            ('echo.html','Two observers'),
            ('inside.html','Inside the valley'),
            ('radiation.html','Radiation model'),
            ('ida-lab.html','IDA · Recoverability Lab'),
            ('ida-silence.html','IDA · When silence is a message'),
            ('ida-invitation.html','IDA · Is an extra signal useful?'),
            ('ida-pause.html','IDA · Four ways to pause'),
            ('ida.html','IDA · Awareness'),
            ('labs.html#tools','All labs and tools')]),
        ("Evidence", '<path d="M6 6h16M6 12h11M6 18h7M6 24h5M16 21l4 4 8-11"/><circle class="dot" cx="26" cy="6" r="3"/>', [
            ('proofs.html','Search Lean proofs'),
            (PROOF601,'R575–R601 · Proof guide'),
            (G+'proofs/relay574.md','R573–R574 · Proof guide'),
            (G+'proofs/relay572.md','R572 · Proof guide'),
            (G+'proofs/relay571.md','R571 · Proof guide'),
            (G+'proofs/relay554.md','R554–R570 · Proof guide'),
            (G+'proofs/relay546.md','R546–R553 · Proof guide'),
            (G+'proofs/relay501.md','R501–R545 · Proof guide'),
            (G+'proofs/relay412.md','R412–R451 · Proof guide'),
            (G+'proofs/relay363.md','R363–R411 · Proof guide'),
            (G+'proofs/relay334.md','R334–R362 · Proof guide'),
            (G+'proofs/relay327.md','R327–R333 · Proof guide'),
            (G+'proofs/relay309.md','R309–R326 · Proof guide'),
            (G+'proofs/relay252.md','R252–R308 · Proof guide'),
            (G+'proofs/relay237.md','R237–R251 · Formal coverage'),
            (G+'proofs/relay192.md','R192–R236 · Formal coverage'),
            (G+'papers/relay-2026-12-26/CORRECTIONS.md','R236 · Normalization correction'),
            (G+'papers/relay-2026-12-25/Inside-R191/Checks.md','R191 · What Lean checks'),
            (G+'papers/relay-2026-12-25/R190.md','R189 · Corrected interpretation'),
            ('claims.html','Search claims'),
            ('claims.html?kind=F','Failed tests'),
            (G+'docs/assumptions.md','Assumptions'),
            (G+F+'WHAT_IS_LEFT.md','Open questions')]),
        ("Reading", '<path d="M16 9Q9 5 3 7v18q6-2 13 2 7-4 13-2V7q-6-2-13 2v18"/><circle class="dot" cx="23" cy="7" r="3"/>', [
            ('papers.html','Reading guide'),
            (G+F+'THE_FOREST.md','From inside'),
            ('read/the-one-law/index.html','The One Law'),
            (G+F+'CORRECTIONS.md','Corrections'),
            ('history.html','Earlier editions')])]
    def entries(items):
        return '<ul>'+''.join('<li>'+a(url,name)+'</li>' for url,name in items)+'</ul>'
    columns=''.join(f'<section><h3><svg aria-hidden="true" width="32" height="32" viewBox="0 0 32 32">{symbol}</svg>{name}</h3>{entries(items)}</section>' for name,symbol,items in groups)
    extensions=[('labs.html#'+b['id'],b['title']) for b in cat['branches'] if b['group']=='extension']
    data=[('llms.txt','AI guide'),(d.RAW+d.READER_STUDIES,'R575–R601 files'),(d.RAW+d.RETURNS_STUDIES,'R573–R574 files'),(d.RAW+d.SCALES_STUDIES,'R572 files'),(d.RAW+'registry/studies-R571.json','R571 files'),
          (d.RAW+d.CAPACITY_STUDIES,'R554–R570 files'),(d.RAW+d.FLAG_STUDIES,'R546–R553 files'),(d.RAW+d.PATH_STUDIES,'R501–R545 files'),(d.RAW+STUDY_FILES,'R412–R500 files'),(d.RAW+'proofs/index.json','Proof index'),(d.RAW+'registry/claims.json','Claims'),(d.RAW+'observatory/catalog.json','Observatory catalogue'),(G+'CITATION.cff','Cite')]
    return f"""<nav class="wrap directory" id="quick-links" aria-labelledby="walk">
<div class="directory-head"><h2 id="walk">Quick links</h2><a href="labs.html">Visit the Observatory →</a></div>
<div class="directory-grid">{columns}</div>
<details><summary>Explore all {len(extensions)} extensions</summary>{entries(extensions)}</details>
<div class="data-links"><span class="over">For AI and researchers</span>{links(data)}</div></nav>"""

def weak_detector():
    """No-click probabilities in Monitor.md and the explicit matching chain of Sharp.md."""
    from fractions import Fraction as F
    z=F(1,32)
    u,v,w=F(1,2),F(1,4),-z/2
    S=[]
    for _ in range(5):
        S.append(u+v)
        u,v,w=v/2,u/2+v/4-w/2,z*(v-w)/2
    a=(1-19*z+10*z*z)/(4*(1-5*z))
    b=(2+7*z-7*z*z)/(8*(1-5*z))
    assert all(S[n+2]==a*S[n+1]+b*S[n] for n in range(2))
    classical=a*S[3]+b*S[2]
    assert classical-S[4]==F(121,49152)
    return tuple(f'{float(q):.2%}' for q in (S[3],S[4],classical))

def sign_table():
    """Use the five L=268 probes in increasing wave number. Keep the reference separate."""
    from fractions import Fraction
    probes=((1,0),(48,18),(51,6),(41,31),(46,23),(51,7))
    rows={}
    for line in (R/d.SIGNS_DRAFT/'finite.txt').read_text(encoding='utf8').splitlines():
        fields=line.split()
        if len(fields)!=7 or fields[1]!='268':
            continue
        beta=Fraction(fields[0])
        i,j,signal=int(fields[2]),int(fields[3]),int(fields[5])
        row=rows.setdefault(beta,{})
        if (i,j) in row or not signal:
            raise ValueError('Check R601 probe data and reference polarity')
        row[i,j]=signal
    if sorted(map(str,rows))!=sorted(['-1','-1/2','-1/3','0','1/2','1']):
        raise ValueError('Check R601 gas histories')
    table=[]
    paths=set()
    for index,(beta,row) in enumerate(sorted(rows.items())):
        same=[row[p]*row[probes[0]]>0 for p in probes[1:]]
        if same!=[j<5-index for j in range(5)]:
            raise ValueError('The R601 sign order has changed')
        # Query 3 first. A second comparison can already isolate two histories.
        used=[2,3] if same[2] else [2,1]
        if same[2]==same[used[1]]:
            used.append(4 if same[2] else 0)
        paths.add(tuple(same[j] for j in used))
        cells=[]
        for j,positive in enumerate(same):
            sign='+' if positive else '−'
            name='agrees' if positive else 'opposes'
            value=f'<span class="{name}" aria-label="{name} the reference" role="img">{sign}</span>'
            if j not in used:
                value=f'<span class="before">{value}</span><span class="after" role="img" aria-label="Skipped">·</span>'
            cells.append(f'<td>{value}</td>')
        label=str(beta).replace('-','−')
        table.append(f'<tr><th scope="row">{label}</th>{"".join(cells)}</tr>')
    if len(paths)!=len(rows):
        raise ValueError('The R601 comparison paths no longer distinguish all six cases')
    heading=''.join(f'<th scope="col" title="Probe ({i}, {j})">{p}</th>' for p,(i,j) in enumerate(probes[1:],1))
    return f'''<figure class="flag" id="gas-signs">
<figcaption>Five waves, six patterns</figcaption>
<input id="short-paths" type="checkbox" aria-controls="gas-table" aria-label="Hide the comparisons each gas can skip">
<label for="short-paths"><span aria-hidden="true">⇄</span> <span class="before">Keep just the questions used</span><span class="after">Show all five comparisons</span></label>
<div id="gas-table" aria-live="polite" aria-atomic="true">
<table aria-label="Predicted signs by gas bias and numbered probe"><thead><tr><th scope="col">Bias β</th>{heading}</tr></thead>
<tbody>{"".join(table)}</tbody></table>
<p class="before">Each row is a gas. A plus matches the reference sign. A minus means the signal has reversed.</p>
<p class="after">Start in column 3. Move right for plus and left for minus. Stop when one row remains. Dots mark skipped questions.</p>
</div></figure>'''

def home():
    shared,quantum,copy=weak_detector()
    body=f'''<div class="wrap"><div class="hero">
<div><p class="over">R601 · {d.in_words(d.READER_DAY)} · <a rel="author" href="{d.PROFILE}">Daniel John Murray</a></p>
<h1>Six histories.<br><em>Three questions.</em></h1>
<p class="intro">Six gases look alike to an initial measurement of energy and stress. In a model of an expanding room, a reference wave and at most three yes-or-no comparisons tell them apart.</p>
<div class="actions"><a class="button" href="signs601.html">Try the sign test <span aria-hidden="true">→</span></a><a class="jump" href="#three-signs">How it works</a></div>
</div>
{sign_table()}
<nav class="reader-routes" aria-label="Choose a starting point">
<a href="{G}docs/programme-overview.md">New reader<span>Overview</span></a>
<a href="read/guide-for-reviewers/index.html">Referee<span>Premises</span></a>
<a href="llms.txt">AI &amp; tools<span>Source guide</span></a>
</nav>
</div>
<aside class="follow-work">
<a class="follow" href="{d.PROFILE}">Follow Daniel on GitHub ↗</a>
<p><a href="{G}branches/computing/2027-01-02.md">Software updates</a> · A merged RxPY fix and two proposals for NASA’s fmdtools on sampling and joint densities, <a href="https://github.com/nasa/fmdtools/pull/442">#442</a> and <a href="https://github.com/nasa/fmdtools/pull/443">#443</a>. <a href="{CASEBOOK}">See the evidence</a>.</p>
</aside>
<nav class="strip jump-list" aria-label="On this page"><a href="#three-signs">R601</a><a href="#room600">R600</a><a href="#five-ticks">R574</a><a href="#four-bits">R573</a><a href="#one-scale">R572</a><a href="#missing-record">R571</a><a href="#internal-clock">R570</a><a href="#flag-rule">The label rule</a><a href="#first-result">First theorem</a><a href="#featured-paper">Accepted article</a><a href="#forecast">Prediction</a><a href="#whole-programme">The programme</a><a href="#computing-tests">Computing</a><a href="#failed">Open tests</a><a href="#quick-links">Quick links</a></nav>
<section id="three-signs" class="block feedback">
<p class="over">R601 · Finite waves · Numerical prediction</p>
<h2>Where does the signal reverse?</h2>
<div class="grid"><div><p>Each gas sends particles along eight possible directions. Their populations differ, yet all six gases start with the same energy density, total momentum and stress. In the model, a twist in the expanding room gives the particles a pattern to move through.</p></div>
<div><p>Send a wave through the material that records the motion. Watch one shifted frequency. Its response reverses sign at a slightly different wavelength for each gas. Five carefully chosen waves put those reversals in order.</p></div></div>
<p><strong>Try the middle wave first.</strong> After measuring the reference wave, compare the sign in column 3. A match leaves the top three rows. Ask about column 4 next. A reversal there identifies the third row. Otherwise column 5 splits the remaining two. The lower half works in reverse. Two yes-or-no answers could separate only four cases.</p>
<p>The table uses calculated linear responses for a room of side 268 in model units, with known orientation and calibrated phase. Two calculations using different variables locate the reversals. The nonlinear construction supplies consistent initial conditions. The final error at a physical drive strength and the precision of a real detector remain open.</p>
<p><strong>What if the list is incomplete?</strong> A seventh preparation, with bias +1/12, gave the same signs as gas 0 in both rooms. Comparing all five magnitudes flags this mismatch at 1% error per reading under the calibrated model. Other nearby preparations can still pass.</p>
{links([('signs601.html','Try the seventh gas'),(DRAFT601+'seventh.txt','Read the failed identification'),(DRAFT601+'README.md','Study and limits'),(DRAFT601+'finite.txt','Source for this table'),(DRAFT601+'Parity.md','Independent calculation'),(DRAFT601+'Launch.md','Nonlinear launch'),(PROOF601,'What Lean checks')])}
</section>
<section id="room600" class="block feedback">
<p class="over">R600 · A Room for a Record · Conditional theorem</p>
<h2>What if the observer also gravitates?</h2>
<div class="grid"><div><p>The material that stores the answer has energy and pressure. It changes the geometry it measures. That response can leak information about a quantum record into the surrounding fields. Can the reader still recover the record?</p></div>
<div><p>Lengthen a narrow room at fixed cross section and the loss persists. Grow all three dimensions together and the best recovery loss eventually falls in proportion to the inverse volume. The same decoder must work across all six gas histories, preserving correlations with a separate reference.</p></div></div>
<p>The result assumes a specified set of wave modes, a quadratic approximation for their evolution and access to joint recovery. It gives no practical room size. The full nonlinear recovery problem remains open.</p>
{links([('room600.html','Compare the rooms'),(PAPER600,'A Room for a Record (PDF)'),(DRAFT600+'Room.md','The theorem'),(READER601+'Draft-R595/Material.md','Material and gravity'),(DRAFT600+'Projection.md','Which modes enter?'),(GUIDE601,'All 27 studies'),('papers.html#three-signs','Reading guide')])}
</section>
<section class="block feedback" id="five-ticks">
<p class="over">R574 · Five ticks · Draft for review</p>
<h2>Could a larger hidden model close the gap?</h2>
<div class="feedback-pair"><div><p>This example matches a quantum detector to a reversible three-state chain. A fifth tick rules out a much larger class. No finite Markov chain satisfying detailed balance can reproduce the full five-tick probabilities under passive observation, starting from its stationary distribution conditioned on a click.</p>
<p><strong>How much coherence survives a miss?</strong> Any positive fraction suffices in this protocol at the level of exact probabilities. Knowing the stationary click rate of one in three brings the uniform test down to four ticks. The smaller the gap, the more trials it can take to resolve.</p></div>
<figure class="flag" id="ticks">
<figcaption>Chance of no click</figcaption>
<input id="tick-count" type="checkbox" aria-controls="tick-result" aria-label="Show five ticks instead of four">
<label for="tick-count"><span aria-hidden="true">⇄</span> <span class="before">Add the fifth tick</span><span class="after">Back to four ticks</span></label>
<div id="tick-result" role="status" aria-live="polite" aria-atomic="true">
<div class="readouts"><div>Quantum model<strong><span class="before">{shared}</span><span class="after">{quantum}</span></strong></div><div>Reversible chain<strong><span class="before">{shared}</span><span class="after">{copy}</span></strong></div></div>
<p class="before">Through four ticks, the two predictions coincide. These calculations use 1/32 retained coherence.</p>
<p class="after">Through five ticks, the predictions differ by about 0.25 percentage points. Both numbers are calculated.</p>
</div>
</figure>
</div>
<p>Lean checks the key inequalities and the algebra of the detector model. The measurement argument is written out separately. The four proposed circuits have simulation checks. No hardware measurements were used.</p>
{links([(PAPER574,'Five ticks (PDF)'),(PLAIN574,'In plain language'),(DRAFT574+'Monitor.md','Follow the argument'),(DRAFT574+'Sharp.md','Why four can agree'),(DRAFT574+'Memory.md','Other models and longer records'),(DRAFT574+'Run.md','Proposed experiment'),(CIRCUITS574,'Four circuits'),(G+'proofs/relay574.md','What Lean checks'),(REVIEW574,'R573–R574 review files (ZIP)')])}
</section>
<section class="block feedback" id="four-bits">
<p class="over">R573 · Four bits and a ruler · Draft for review</p>
<h2>Can you test a scaling law without a ruler?</h2>
<div class="grid"><div><p>Compare two copies of the same network at different sizes. Keep four yes-or-no answers per trial. Two concern volume and two concern fluctuations. Even when the order of the copies is unknown, the average score can test how one quantity scales with the other.</p></div>
<div><p><strong>What would a balance mean?</strong> With a common power law and calibrated comparisons, a zero expected score for unequal sizes selects the exponent ½. Interpreting that as four dimensions requires an extra geometric model. A distortion in the volume readings can mimic a different dimension.</p></div></div>
{links([(PAPER573,'Four bits and a ruler (PDF)'),(DRAFT573+'Four.md','The four comparisons'),(DRAFT573+'Metric.md','Recovering a ruler'),(DRAFT573+'Gate.md','Bounded sources'),(GUIDE574,'How the studies connect'),(REVIEW573,'R573 review files (ZIP)')])}
</section>
<section class="block feedback" id="one-scale">
<p class="over">R572 · One scale per vertex · Draft for review</p>
<h2>240 edges. Why only 15 directions?</h2>
<div class="grid"><div><p>A four-dimensional model of gravity repeats a flat cell with 16 vertices and 240 edges. Vary the edge lengths. How many independent changes can we combine so that every nonzero combination raises the Regge action to second order?</p></div>
<div><p><strong>Give each vertex a scale.</strong> Changing all scales equally keeps the cell flat. That leaves 15 relative scales. The draft argues that no larger set of independent changes passes this test.</p></div></div>
<p>For <i>N</i> vertices per cell, the proposed count is <strong><i>N</i> − 1</strong> on flat periodic meshes in three and four dimensions. The four-dimensional argument requires a strict Delaunay mesh. Lean checks 17 supporting results. The geometric proof awaits independent review.</p>
{links([(PAPER572,'Read the five-page paper (PDF)'),(PLAIN572,'In plain language'),(GUIDE572,'Study guide'),(DRAFT572+'Global.md','Follow the proof'),(DRAFT572+'four.txt','Check the 16-vertex example'),(G+'proofs/relay572.md','What Lean checks'),(REVIEW572,'Review files (ZIP)')])}
</section>
<section class="block feedback" id="missing-record">
<p class="over">R571 · The Missing Record · Draft for review</p>
<h2>What if both averages are zero?</h2>
<div class="grid"><div><p>Two possible interactions give exactly the same energy spectrum in this finite model. Pulses at two sites can reveal the difference. The observer needs calibrated instruments and a record of which readings shared the same fluctuation.</p></div>
<div><p><strong>Keep the pairs.</strong> In the quarter-turn example, a shared random sign makes both scores average to zero. The paired statistic still has an expected value of <i>i</i>/8. Draw the signs independently and that value falls to zero.</p></div></div>
{links([(PAPER571,'Read the five-page paper (PDF)'),(G+MARKS571+'README.md','Study guide'),(G+DRAFT571+'Dressing.md','Derive the signal'),(G+DRAFT571+'samples.txt','Simulation results'),(REVIEW571,'Review files (ZIP)')])}
</section>
<section class="block feedback" id="internal-clock">
<p class="over">R554–R570 · The observer inside the experiment</p>
<h2>Why a different input beats a longer wait</h2>
<div class="feedback-pair"><figure class="flag" id="switch">
<figcaption>One step, two possible laws</figcaption>
<input id="input-state" type="checkbox" aria-controls="observed" aria-label="Switch from the first input to the second">
<label for="input-state"><span aria-hidden="true">⇄</span> <span class="before">Change the input</span><span class="after">Restore the input</span></label>
<div id="observed" role="status" aria-live="polite" aria-atomic="true">
<div class="readouts"><div>Law A <strong><span class="before">1</span><span class="after">½</span></strong></div><div>Law B <strong><span class="before">1</span><span class="after">¼</span></strong></div></div>
<p class="before">Input 1 stays unchanged. Repeating this measurement any number of times gives the same answer.</p>
<p class="after">Input 2 reveals the difference in one step. Law A halves its amplitude. Law B quarters it.</p>
</div>
</figure>
<div><p>Think of a signal with two components. Both laws preserve the first. They scale the second by different amounts. If all you ever send is the first, even an unlimited run of perfect measurements misses that difference.</p>
<p>In R570, two programs can agree on every return to the starting clock position and still write different answers at the far end. To distinguish them the observer must be able to prepare or read something else.</p></div></div>
<div class="grid"><p><strong>Can the system supply the memory?</strong> At fixed accuracy, the same mathematical scale counts the orientations a reader can distinguish and the size of an initialized quantum register, up to constant factors. They are alternative uses of the same sample.</p>
<p>The written argument assumes collective control and sufficient fluctuations. With extra access to eight groups of modes, there is room for a logical clock and two records at large size. Which interactions actually run the clock remains open.</p></div>
{links([('records570.html','Try the comparison'),(G+d.CAPACITY+'Draft-R570/Clock.md','Read the counterexample'),(G+d.CAPACITY+'R554-R570.md','17 studies and five papers'),(G+'proofs/relay554.md','What Lean checks'),(G+d.CAPACITY+'CHECKS.md','Replay')])}
</section>
<section class="block feedback" id="flag-rule">
<p class="over">R546–R553 · A worked example</p>
<h2>What survives when a label is erased?</h2>
<figure class="flag" id="swap">
<figcaption>Two labels, four tokens</figcaption>
<input id="swap-shapes" type="checkbox" aria-controls="flag-result" aria-label="Swap a circle and a diamond between the labels">
<div class="token-pair" aria-hidden="true">
<div><span>Label A</span><i class="circle"></i><i class="diamond moving"></i></div>
<div><span>Label B</span><i class="circle moving"></i><i class="diamond"></i></div>
</div>
<label for="swap-shapes"><span aria-hidden="true">⇄</span> <span class="before">Swap two tokens</span><span class="after">Undo the swap</span></label>
<div id="flag-result" role="status" aria-live="polite" aria-atomic="true">
<div class="readouts"><div>Accepted <strong>4</strong></div><div>Rejected <strong><span class="before">0</span><span class="after">4</span></strong></div></div>
<p class="before">Each label has one of each shape. The lists match, so the rejected reading is zero.</p>
<p class="after">A has both circles. B has both diamonds. The total counts stay fixed, but the lists now differ.</p>
</div>
</figure>
<h3>Where did the other four come from?</h3>
<div class="grid">
<div><p>For this example, square the number of circles, square the number of diamonds and add. Each mixed label scores 1² + 1² = 2. After the swap, each scores 2² + 0² = 4. The sum rises from four to eight.</p>
<p>Erase the labels and there are always two of each shape. The accepted reading is half that combined score, (2² + 2²)/2 = 4. The rejected reading takes the rest.</p></div>
<div><p>Why half? Give each label an identical half of the combined list. The rule says identical lists have zero rejection. Squaring half the weights gives a quarter of the combined score per label, so the two together give half. The accepted reading must stay there for every other split.</p>
<p>For a quadratic score <i>Q</i> and lists <i>p</i> and <i>q</i>, the rejected reading is exactly <strong>½ Q(p − q)</strong>. After the swap the count differences are 2 and −2, giving (2² + (−2)²)/2 = 4.</p></div>
</div>
<p><strong>What R553 proves.</strong> Under the stated assumptions, the two-label rule and short duplicate checks hold exactly when one finite complex matrix model reproduces every score as the real part of a product of traces. Lean verifies this equivalence. The tokens illustrate the arithmetic. No new experiment is reported.</p>
<details><summary>Which assumptions matter?</summary>
<p>The rule requires nonnegative readings on one scale. Acceptance depends only on the combined list. The two outputs add up to the separate scores, and rejection vanishes for identical inputs. This must hold for every allowed pair of lists at every finite order.</p>
<p>R553 also assumes the rules for joining and reversing journeys, comparing endpoint cycles, normalizing scores and adding an idle word. For each packet of one or two words, add a second copy, first unchanged and then reversed as a whole. The average of the two scores must equal the square of the original packet’s score.</p></details>
{links([('records553.html','Try R553'),(RECORDS553+'Draft-R553/Flags.md','Read the argument'),('proofs.html?q=Inside553.flag_reconstruction','Find the Lean theorem'),(RECORDS553+'R546-R553.md','All eight studies'),(RECORDS553+'CHECKS.md','Reproduce the checks')])}
</section>
<div class="lead-pair">
<section id="first-result" aria-labelledby="first-title">
<p class="over">Foundation · Lean proof</p>
<h2 id="first-title">Where the matrices come from</h2>
<p>Start with trips you can join and reverse. Give round trips complex weights. A positivity rule for every finite complex mixture of trips with exchanges holds exactly when finite complex matrices reproduce the weights as traces. Joining trips multiplies the matrices. Staying put gives the identity and reversing a trip takes the conjugate transpose. The weight of staying put determines their size.</p>
<p>This equivalence leaves open which physical clocks, controls and measurements exist. See the <a href="{G}docs/reconstruction-prior-work.md">priority clarification and earlier reconstruction theorem</a>.</p>
{links([(G+O+'formal/InsideKernel/Law.lean#L257','Open the theorem'),('observer.html#matrices','Follow the argument'),(G+'docs/assumptions.md','Assumptions'),('observer.html#ai','What AI can infer')])}
</section>
<aside class="rescue-feature" aria-labelledby="featured-paper">
<p class="over">Article accepted · Prediction awaits testing</p>
<h2 id="featured-paper"><a href="rescue-window.html">Finite rescue windows in NRF2-active cancer: an exact relation between recovery and commitment</a></h2>
<p><cite>Advances in Redox Research</cite> · 29 December 2026</p>
<p>Can recovery after a small disturbance tell us how long cells remain capable of regrowth? The paper derives a bound in a mathematical model. Its application to cells awaits testing.</p>
{links([('rescue-window.html','Explore the hypothesis'),(G+'docs/finite-rescue-windows.md','Model and limits')])}
</aside>
</div>
<section class="block feedback" id="forecast">
<p class="over">R545 · Prediction from finite records</p>
<h2>Can three perfect comparisons settle the fourth?</h2>
<div class="feedback-pair">
<div>
<p>Try a probe before a wait, then after it. Suppose the two orders agree with certainty after one, two and three steps. A hidden counter can still make them disagree every time at step four.</p>
<p>Now compare the paths at different waits, including zero. How much do they overlap? That extra record gives an exact range for the next failure probability.</p>
</div>
<figure class="scores">
<figcaption>Possible failure at step four</figcaption>
<div class="comparison"><span>Zero overlap</span><strong>0–100%</strong></div>
<div aria-hidden="true" class="track"><span style="width:100%"></span></div>
<div class="comparison"><span>Half overlap</span><strong>0–62.5%</strong></div>
<div aria-hidden="true" class="track"><span style="width:62.5%"></span></div>
<div class="comparison"><span>Identical paths</span><strong>0% only</strong></div>
<p>Each distinct pair of earlier paths has the same real overlap in this example. Every probability in the shown range is attainable.</p>
</figure>
</div>
<p>The model assumes a fixed preparation, repeatable unitary operations, calibrated coherent comparisons and no upper bound on the device size. A short run without a failure cannot establish perfect agreement.</p>
{links([('records545/R545.html','Try the fourth step'),(RECORDS545+'Draft-R545/Paths.md','Read the argument'),(RECORDS545+'Draft-R545/Validation.md','Test a prediction'),('records545.html','Explore R501–R545'),('#feedback','R500 · After the guess')])}
</section>
<section class="block feedback" id="feedback">
<p class="over">R493–R500 · Finite quantum model</p>
<h2>What good is the answer after you’ve guessed?</h2>
<div class="feedback-pair">
<div>
<p>Each signal encodes a plus or minus sign. Both are equally likely. A reader commits to a guess and discards the signal. Between rounds it keeps a classical record and one qubit as a reference.</p>
<p>Now reveal the true sign. The reader can use the answer to correct the qubit before the next signal arrives. The guess stays fixed. The next sign is independent.</p>
</div>
<figure class="scores">
<figcaption>Best long-run mean accuracy</figcaption>
<div class="comparison"><span>Answers hidden</span><strong>50%</strong></div>
<div aria-hidden="true" class="track"><span style="width:50%"></span></div>
<div class="comparison"><span>Answers revealed</span><strong>≈ 68.88%</strong></div>
<div aria-hidden="true" class="track"><span style="width:68.8821%"></span></div>
<p>R495 bounds the second limit between 68.88208% and 68.88216%. The numbers come from a mathematical model.</p>
</figure>
</div>
<p><strong>R500 · A rare fact or a frequent hint?</strong> Reveal the truth at random on 1% of trials, or send a symmetric report that is right 55% of the time on every trial. These two channels give the same scaling for the advantage above chance. Their exact accuracies can differ.</p>
<details><summary>How the two feedback channels compare</summary>
<p>For the four-site source and allowed operations in this model, the optimal mean accuracy above chance scales as <strong>√(1/N + τ)</strong>, up to constant factors. Here <i>N</i> counts rounds. For each feedback message, take the posterior mean of the sign under a fair prior. Average the square of that mean over messages to get <i>τ</i>. The rare fact gives 0.01 × 1². The frequent hint gives (2 × 0.55 − 1)². Both equal 0.01.</p>
<p>The result covers every fixed classical feedback channel with finitely many messages, sampled independently after each guess and discard. With no information, the advantage decays like one over the square root of the number of rounds. Any fixed positive <i>τ</i> sustains an advantage.</p>
</details>
{links([('records500/R500.html','Try the comparison'),(RECORDS500+'Draft-R500/Feedback.md','Read the R500 proof'),(RECORDS500+'Draft-R494/Turns.md','Hidden answers'),(RECORDS500+'Draft-R495/Certificate.md','Check the bounds'),(RECORDS500+'Draft-R500/Kernels.md','What Lean checks'),('records500.html','Explore R452–R500')])}
</section>'''
    body+=block('Can the world explain its own observers?', """<p><strong>The aim is a theory of everything.</strong> The challenge is to explain both how a record is made and what that record lets someone infer about the world.</p>
    <p>A rule about round trips has an exact finite quantum representation. Can that rule also tell us which signals move, which particles exist and how a physical system comes to experience anything? The overview follows each argument to the point where another assumption enters.</p>"""+links([
        (G+'docs/programme-overview.md','Read the programme overview'),
        ('intro.pdf','Introduction (PDF)'),
        (G+'docs/assumptions.md','Check the assumptions'),
        ('claims.html','Claims and failures'),
        ('proofs.html','Search the proofs')]),'whole-programme')
    body+=block('Can a record keep itself up to date?', """<p>The lists (1, 2, 3) and (3, 2, 1) both average 2. Drop the first entry and append 4. The new averages are 3 and 7/3. A device keeping only the mean loses what it needs for the next update.</p>
    <p>In a three-history test with two memory states, the smallest possible worst error rises from <strong>3.5 to 6.5</strong>. A third state brings it down to <strong>3</strong>. You can check every assignment. The same question about memory guides our physical comparisons. Each software proposal has its own evidence and review status.</p>"""+links([
        (CASEBOOK,'Upstream contributions and review status'),
        (G+'branches/computing/README.md','Read the example and proposals'),
        (G+'branches/computing/carry.py','Check every assignment'),
        (G+'papers/measure-2026-12-24/R42/README.md','R42 · Retained history')]),'computing-tests')
    body+=block('What would change our minds?',f'''<p>The key open question is whether one account of a physical system can predict both how a body moves and how its boundary records change. The mathematics gives conditional results. A distinct physical prediction still needs to face an independent measurement.</p>
    <div class="shelf">'''+''.join(f'<a href="claims.html?kind={k}"><em>{marks[k]}</em>{v}</a>' for k,v in zip(kinds,["Proved under premises","Derivations under review","Hypotheses","Failed extensions"]))+f'''</div><p class="quiet">The register covers {len(claims)} selected claims. The proof directory counts formal statements separately.</p>'''+links([('proofs.html','Find a Lean statement'),('claims.html?kind=F','Read the failures'),('papers.html','Read the papers')]),'failed')
    body+='</div>'+quick_links()
    body+='<details class="earlier"><summary class="wrap">Earlier research highlights · R451 and previous studies</summary><div class="wrap">'
    today=G+'papers/relay-2026-12-28/'
    body+=block('Can one detector leave a record for another?', '''<p><strong>R451 · A signal flips twice.</strong> Its final sign is unchanged. In this model a first detector can set a second one in motion, leaving two records of what happened. A fixed interaction does the copying.</p>
    <p>We calculate how the chance of missing a flip depends on memory, energy and when the record is read. The model also exposes a failure. With a particular pair of frequencies, repeated inspections can produce a false alarm even when a single reading would have been reliable. These results are mathematical arguments and simulations.</p>'''+links([
        (RECORDS412+'Where-we-stand-R451.md','Read the overview'),
        (RECORDS412+'Draft-R451/Relay.md','Two physical records'),
        (RECORDS412+'Draft-R451/Revival.md','The false alarm'),
        (RECORDS412+'Draft-R451/README.md','Proofs and checks'),
        (G+'proofs/relay412.md','Lean guide')]),'two-records')

    body+=block('How much memory can a device save by starting with randomness?', '''<p>A device must imitate fresh noise until it issues a lasting warning. In this binary model, half the runs reach the end. Give the laboratory one qubit per visit and allow an error of one percentage point in any event probability.</p>
    <p><strong>R444 · The cost of halving the storage rate.</strong> A device starting in a pure state needs one private qubit per visit in the long run. At half a qubit per visit, the minimum starting entropy is <strong>0.294 bits per visit</strong>, rounded to three decimals. These are mathematical limits for this model.</p>'''+links([
        ('records/Draft-R444/index.html','Adjust the budgets'),
        (RECORDS412+'Draft-R444/Examples.md','Check the numbers'),
        (RECORDS412+'Draft-R444/Main.md','The theorem'),
        ('records/Draft-R442/index.html','When should the examiner stop?'),
        (G+'branches/computing/Warning.md','Computing proof and test'),
        ('records.html#records412','R412–R451 in order')]),'memory-budget')

    body+=block('Can a finite observer tell fresh noise from a repeating list?', '''<p>One device makes a new random choice each time. The other reads a circular list. How much does an observer have to remember to tell them apart?</p>
    <p>In a 17-visit simulation, the largest probability gap in the specified two-path tests is <strong>5.22 percentage points</strong>. Keeping the full sequence can reveal a <strong>98.68-point gap</strong> between the same devices.</p>
    <p><strong>R439 · What can the observer keep?</strong> Two written theorems relate memory and precision in finite quantum models. See the assumptions, Lean checks and scripts alongside the results.</p>'''+links([
        ('records/Draft-R439/index.html','Change the observer'),
        (G+'papers/relay-2026-12-30b/Where-we-stand-R439.md','What this means'),
        (G+'branches/computing/PathTest.md','The calculation'),
        (G+'papers/relay-2026-12-30b/Draft-R439/Precision.md','The precision theorem'),
        (G+'papers/relay-2026-12-30b/Draft-R438/README.md','Keeping a record'),
        (G+'branches/computing/README.md','Computing')]),'finite-observer')

    body+=block('Could a wrong law pass every test you run?', '''<p>A clock makes one extra turn each minute. Check it on the minute and it always looks right. Check halfway through and the hands point the other way.</p>
    <p><strong>R437 · Which differences can ever reach an observer?</strong> In a finite quantum model we identify the part where two laws agree under every allowed operation. The physical application assumes a reference and a shared clock. The hidden state persists between visits.</p>
    <p>In a worked example the midpoint test always catches the error. With random waits, even 100 visits have a <strong>36.6% chance of missing it</strong>. Move the clock to see why. These are model calculations.</p>'''+links([
        ('records/Draft-R437/index.html','Move the clock'),
        (G+'papers/relay-2026-12-30b/Where-we-stand-R437.md','What this means'),
        (G+'papers/relay-2026-12-30b/Draft-R437/Bell.md','The shared clock'),
        (G+'papers/relay-2026-12-30b/Draft-R437/Peak.md','The example'),
        ('records/Draft-R436/index.html','One continuing system'),
        (G+'branches/computing/README.md','Computing')]),'hidden-memory')

    body+=block('How much order does it take to catch a wrong prediction?', '''<p><strong>R435 · The answer can fit in one bit.</strong> What has to be prepared before that answer can be trusted? Require zero false signals on exact agreement and at least 95% detection of a specified prediction error at every allowed visit.</p>
    <p>In a finite quantum model the limiting minimum is <strong>4.32 bits of initial order</strong> as the inspection window grows. Halving the allowed miss probability adds one bit. A single condition across many parts is enough to approach this bound.</p>
    <p>Order measures the entropy deficit of the initial state. One example near the limit uses <strong>10,570,920 replicas</strong>. The construction assumes calibrated controls and a joint readout. This is a mathematical model for review.</p>'''+links([
        ('records/Draft-R434/index.html','Try the detector'),
        (G+'papers/relay-2026-12-30b/Where-we-stand-R435.md','What this means'),
        (G+'papers/relay-2026-12-30b/Draft-R435/Window.md','The bound'),
        (G+'papers/relay-2026-12-30b/Draft-R435/Label.md','The construction'),
        (G+'branches/computing/README.md','Computing')]),'initial-order')

    body+=block('Could a hidden interaction change the prediction?', '''<p><strong>R431 · Three spins, two laws.</strong> All the one-spin rates and curvatures agree, even the largest coupling entry on every link. One change of direction reveals <strong>29 versus 20</strong>.</p>
    <p>In the finite quantum model, one can test a proposed network of pair interactions even when an unobserved system may be involved. The one-spin data and at most two selected joint rates per link can settle the active motion. Each rate can take many trials to estimate.</p>
    <p>The proof assumes a static Hamiltonian, calibrated qubits and time, normalized trace and exact derivatives. With measurement error one carefully chosen reading can outperform two others. The computing branch asks which software tests reveal differences that matter later.</p>'''+links([
        (G+'papers/relay-2026-12-30b/Where-we-stand-R431.md','What this settles'),
        (G+'papers/relay-2026-12-30b/Draft-R431/Triangle.md','29 versus 20'),
        (G+'papers/relay-2026-12-30b/Draft-R431/Universal.md','The general test'),
        (G+'papers/relay-2026-12-30b/Draft-R431/Tolerances.md','Measurement error'),
        (G+'branches/computing/README.md','Computing')]),'hidden-interactions')

    body+=block('Can you discover the parts without a diagram?', '''<p><strong>R427 · A line and a star can explain the same motion.</strong> Every sequence of ten tested switches gives the same answer in both descriptions. Both use the fewest links. Ask whether one particular effect takes one step or two and the diagrams disagree.</p>
    <p>If the switches span all operations on each allowed group, complex returns on sequences of up to <strong>three operations</strong> reveal the distinguishable parts and which groups can act together. Checking that assumption can require a fourth. In a worked example 343 shorter comparisons agree, then a return flips from +1 to −1.</p>
    <p>We can also test a proposed motion by looking at which parts fail to return. This is a calculation in finite quantum systems. The switches and timing still need experimental calibration.</p>'''+links([
        (G+'papers/relay-2026-12-30b/Where-we-stand-R427.md','What it means'),
        (G+'papers/relay-2026-12-30b/Draft-R427/Choice.md','Line or star?'),
        (G+'papers/relay-2026-12-30b/Draft-R427/Jacobi.md','Three operations'),
        (G+'papers/relay-2026-12-30b/Draft-R427/Normalizer.md','Why a fourth matters'),
        (G+'papers/relay-2026-12-30b/Draft-R427/Echo.md','Test the motion'),
        (G+'branches/computing/README.md','Computing examples')]),'unknown-parts')

    body+=block('How much of the world fits in one bit?', '''<p><strong>R423 · Mark the fifth particle in a line. Flip a light each time it crosses a gate.</strong> If nobody overtakes and all start on the near side, the light tells you whether at least five are across. A return crossing undoes the flip.</p>
    <p>The choice of mark sets the question. The light holds the answer. In a finite quantum model a signal on one qubit changes the flow of particles. The time needed for a reliable answer grows with the distance and the number of digits of reliability.</p>
    <p>A separate calculation covers 105 positions, two continuous signal bands and a full reading interval. The chance of a wrong answer stays below 1% for one visit. This is a model calculation awaiting a physical test.</p>'''+links([
        (G+'papers/relay-2026-12-30b/Where-we-stand-R423.md','What it means'),
        (G+'papers/relay-2026-12-30b/Draft-R423/Flow.md','Read the theorem'),
        (G+'papers/relay-2026-12-30b/Draft-R423/Certificate.md','Check the numbers'),
        (G+'papers/relay-2026-12-30b/Draft-R423/Readers.md','Try repeated visits'),
        (G+'branches/computing/README.md','Computing examples')]),'marked-particle')

    body+=block('Can an answer survive a late arrival?', '''<p><strong>R421 · A clock hand can point north for an instant. A record has to say “north” when the next person arrives.</strong> Which questions can a finite instrument answer if the visitor could arrive at any time in a window?</p>
    <p>In a model where a real signal enters the energy operator linearly, the answer has a sharp boundary. A probability curve can be approximated uniformly by larger devices exactly when it is continuous and tends to the same value at both extremes. Two fixed drive strengths suffice for the construction.</p>
    <p>The classification is a written proof. Lean checks supporting algebra. A separate test asks whether the way an experiment stops can bias what it reports. These designs await physical measurements.</p>'''+links([
        (G+'papers/relay-2026-12-30b/Where-we-stand-R421.md','What the result means'),
        (G+'papers/relay-2026-12-30b/Draft-R421/Window.md','Read the theorem'),
        (G+'papers/relay-2026-12-30b/Draft-R421/Drives.md','Remove the time reading'),
        (G+'papers/relay-2026-12-30b/Draft-R421/Test.md','Inspect the experiment'),
        (G+'branches/computing/README.md','Computing examples')]),'read-window')

    body+=block('What did the device know about the question?', '''<p><strong>R419 · One bit around a ring.</strong> Choose a connection and save a single bit. Later you learn which end you are at. Can you always name the other end? Three towns force a mistake. Four allow a perfect answer. Try five.</p>
    <p>The quantum version asks the device to preserve interference too. In the three-path test the best average rises from <strong>66.67%</strong> with no information about the pair to <strong>87.94%</strong> with a bit and <strong>95.53%</strong> with a qubit. The calculation assumes trusted preparations and no prior shared entanglement. These are predictions within quantum theory.</p>
    <p>R418 and R419 also test whether separate observers can reconstruct the same generator of motion. A common energy zero is recovered up to one arbitrary shift. The work still needs calibrated coherent controls.</p>'''+links([
        ('records/Draft-R419/index.html','Try the ring'),
        ('records/Draft-R418/index.html','Compare four clocks'),
        (G+'papers/relay-2026-12-30b/Draft-R419/Game.md','Read the nine-state test'),
        (G+'papers/relay-2026-12-30b/Draft-R419/Main.md','Recover one shared generator'),
        (G+'papers/relay-2026-12-30b/Where-we-stand-R419.md','The programme through R419')]),'one-ring')

    body+=block('What would make two clocks disagree?', '''<p><strong>R417 · Research supplement.</strong> Two different six-level systems give the same chance of returning to their starting state at every waiting time. Reverse the sign of the prepared direction halfway through one wait. Their predicted return rates split to <strong>3.23% and 56.83%</strong>.</p>
    <p>The same six numbers, read as timestamps, expose a limit on what a computer can forget. One new event separates two identical gap reports. Try both calculations. The clock experiment remains a proposal.</p>'''+links([
        (G+'papers/relay-2026-12-30b/Draft-R417/History.md','Try the event log'),
        (G+'papers/relay-2026-12-30b/Draft-R417/Echo.md','The midpoint experiment'),
        (G+'papers/relay-2026-12-30b/Where-we-stand-R451.md','How the work fits together'),
        (G+'papers/relay-2026-12-30b/README.md','R412–R451 · Read in order'),
        (G+'proofs/relay412.md','Supplemental Lean results')]),'two-clocks')

    body+=block('How many travellers does the law need?', """<p><strong>R411 · Suppose staying put has weight 100.</strong> The founding rule asks about every possible number of identical travellers who can exchange destinations. The written proof reduces that to one order in this example. Fifty can miss a failure. Fifty-one suffice.</p>
    <p>For any known positive integer weight N, the sharp order is <strong>ceiling(N/2) + 1</strong>. Every finite mixture of trips at that order must still pass. The reduction awaits independent review. Lean checks particular steps and the separate four-way comparison in R410.</p>"""+links([
        (RECORDS363+'Draft-R411/README.md','Read the result'),
        (RECORDS363+'Draft-R411/Cutoff.md','Check the cutoff'),
        (RECORDS500+'Draft-R486/Paths.md','R486 · From paths to projections'),
        (RECORDS363+'Draft-R410/Routes.lean','Four-way proof in Lean'),
        ('records.html#records363','R363–R411 · All 49 studies'),
        (G+'proofs/relay363.md','Proof guide')]),'travellers')
    body+=block('Can a question look fair and still give something away?', """<p><strong>R362 · Review draft.</strong> Two observers each get a question, 0 or 1. They win if their answers differ when both questions are 1 and agree otherwise. All four pairs of questions occur equally often. Could the devices answering them already have a head start?</p>
    <p>In this quantum model, they do. Reverse the labels 0 and 1 before one device sees its question. Each observer still sees the same local statistics. But when they compare notebooks, the predicted win rate has fallen from <strong>96.23% to 69.04%</strong>. Reverse both sets of labels and the original rate returns.</p>
    <p>These are calculations in ordinary quantum mechanics. The questions are correlated with the answering systems. The proposed test measures that connection by changing how the questions arrive. No physical run is reported.</p>"""+links([
        ('records/Draft-R362/index.html','Try all four settings'),
        (RECORDS334+'Draft-R362/Four.md','Check the prediction'),
        (RECORDS334+'Draft-R362/Trial.md','Read the proposed trial'),
        ('records/Inside-R360/Timing.pdf','Why timing matters · PDF'),
        ('records.html#records334','R334–R362 · All studies'),
        (G+'proofs/relay334.md','What Lean checks')]),'two-notebooks')
    body+=block('How could you tell whether we see the same world?', """<p><strong>R333 · On a six-by-six grid with opposite edges joined, pick any triangle.</strong> Put the three readings in order. In two different models each of the six orders has exactly the same chance. Even knowing those chances for every triangle leaves the models tied.</p>
    <p>Now take the two triangles across one diagonal in the same trial. Each has a third reading beyond the shared edge. Is it below both shared readings, between them or above both? <strong>In one model the answers differ with probability 11/18. In the other they always agree.</strong></p>
    <p>This calculation shows what becomes visible when the observer can keep two records together. The programme still has to derive the laws of motion and explain how the observer calibrates the instruments.</p>"""+links([
        ('records/Inside-R333/index.html','Compare the rankings'),
        (RECORDS327+'R333.md','Read the argument'),
        (RECORDS327+'Inside-R333/Calibration.md','Test the scale with right angles'),
        (RECORDS327+'R332.md','Why a triangle?'),
        ('records.html#records327','R327–R333 · All studies'),
        (G+'proofs/relay327.md','What Lean checks')]),'middle-reading')
    body+=block('Does counting a record tell us its energy?', """<p><strong>R325 · A switch opens up more ways to store a message.</strong> In a finite quantum model the extra choices lower the equilibrium free energy, even when the switch measures zero change in energy. Counting the choices alone cannot tell us what a battery will gain.</p>
    <p>There is another price we can measure. A writer fills six blank sites. Every six-bit message is equally likely. Let the writer reverse its motion and it returns to blank with certainty. Keep a complete copy elsewhere and the chance of returning to blank falls to <strong>one in 32</strong>.</p>"""+links([
        (RECORDS309+'R325.md','Read the study'),
        (RECORDS309+'Inside-R325/Actuate.md','Follow the switch'),
        (RECORDS309+'Inside-R325/Memory.md','What one copy can hide'),
        (RECORDS309+'Inside-R325/Checks.md','Check the calculations')]),'record-cost')
    body+=block('Could these estimates come from the same measurements?', """<p><strong>R326 · A test against two public quantum data tables.</strong> Two ways of estimating the purity of a quantum state must agree on an exact relation if they use the same individual measurements in the specified way. Across 400 comparisons, none satisfied it within the assumed rounding tolerance.</p>
    <p>That rules out our first account of how the numbers were calculated. Grouping measurements in batches fits part of the arithmetic. A second check still finds disagreements. The original processing steps remain an open question.</p>"""+links([
        (RECORDS309+'R326.md','Read the test and its limits'),
        (RECORDS309+'Inside-R326/audit.py','Inspect the calculation'),
        (RECORDS309+'Inside-R326/audit.txt','Read every result'),
        ('records.html#records309','All 18 studies · R309–R326'),
        (G+'proofs/relay309.md','What Lean checks')]),'table-test')
    body+=block('Can you learn more by looking less often?', """<p><strong>R308 · A reader moves around a ring of 32 sites.</strong> Each visit transfers part of a wave into a blank memory. Three waves look almost identical at the chosen clock rate. Pauses let their phases separate.</p>
    <figure style="margin:1.5em 0"><a href="records/Inside-R308/index.html"><img src="media/r308-timing.svg" width="948" height="441" style="width:100%;max-width:948px;height:auto" alt="At tick 403,070, reading in three bursts reaches 92.79 percent Bell probability and reading every tick reaches 62.20 percent."></a></figure>
    <p>The reader changes the wave each time it looks. At the same deadline, three bursts recover a Bell partner with 92.79% probability. Reading every tick reaches 62.20%. These are calculations in a tuned quantum model. The paper describes a test with a populated background.</p>"""+links([
        ('records/Inside-R308/index.html','Try both schedules'),
        (today+'Inside-R308/Receiver.md','What counts as a signal?'),
        (today+'Inside-R308/Scaling.md','Why pauses help'),
        (today+'Inside-R308/Checks.md','Repeat the checks')]),'timed-reader')
    body+=block('From a record to a law of motion', """<p><strong>R252–R308 · 57 studies.</strong> Start with signals racing around a triangle. Follow a device that must answer a question chosen only after it has stored three bits. Then ask which parts of a quantum record one observer can recover. These tests separate constraints on a record from assumptions about the world that carries it.</p>"""+links([
        ('records/Inside-R254/index.html','R254 · One clock'),
        ('records/Inside-R300/index.html','R300 · Memory and motion'),
        ('records/Inside-R307/index.html','R307 · Seven of eleven'),
        ('records.html#records252','All 57 studies'),
        (G+'docs/relay252/README.md','Read the equations'),
        (G+'proofs/relay252.md','Lean coverage')]),'new-studies')
    latest=G+'papers/relay-2026-12-27/'
    body+=block('Can two worlds agree at rest and disagree in motion?', """<p><strong>R251 · One ground state, different clocks.</strong> Two quantum rings agree on every ground-state reading. Give each site a phase twist and the mean energy cost agrees too. Yet a travelling wave in one ring can become so slow that a detector misses it.</p>
    <p>Try changing the detector’s range. Then see how a weak field held in place reveals the difference. This is a calculation in an explicit model. The universal speed of matter remains an open question.</p>"""+links([
        ('records/Inside-R251/index.html','Compare the rings'),
        (latest+'Inside-R251/Static.md','Make three measurements'),
        (latest+'Inside-R251/Balance.md','Check the spectral argument'),
        (latest+'Inside-R251/Matter.md','What follows for charge?')]),'different-clocks')
    body+=block('What does a quiet detector tell us?', """<p><strong>R250 · Change the launch.</strong> Two receivers give the same answer for the wave they were built to accept. One uses nearly 80 times as many possible carrier positions. The smaller design allows hidden paths to rejoin the front. Start at the middle site instead and the fast arrival probabilities split to 3.52% and 25.62%.</p>
    <p>A second test asks one question per trial. Did the signal return after leaving the visible paths? The answer constrains how much space the receiver needs for hidden signals.</p>"""+links([
        ('records/Inside-R250/index.html','Change the launch'),
        (latest+'Inside-R250/Return.md','Read the proof'),
        (latest+'Inside-R250/Test.md','Two paths and two steps'),
        (latest+'Inside-R250/Reverse.md','Reverse the detector')]),'return-test')
    body+=block('From the measuring rods to the limits of a signal', """<p><strong>R237–R251 · 15 studies and 343 Lean statements.</strong> Follow the record left by a passing wave, test what a finite detector can establish about a light cone and build a clock into the apparatus. The formal statements check selected steps. Each study identifies the assumptions that still need an independent test.</p>"""+links([
        ('records.html#records237','All 15 interactive studies'),
        ('records/Inside-R244/index.html','After the pulse'),
        ('records/Inside-R245/Detector.pdf','Finite detectors · PDF'),
        ('records/Inside-R249/index.html','One clock, one carrier'),
        (latest+'README.md','Papers in order'),
        (G+'proofs/relay237.md','Formal coverage')]),'finite-observation')
    current=G+'papers/relay-2026-12-26/'
    body+=block('Can a detector learn without disturbing the wave?', """<p><strong>R236 · Two waves start with the same energy.</strong> One changes the shape of space. The other travels in a material field. The detector reacts to the second wave and adds its own gravity to both histories.</p>
    <p>In this reduced quantum model the detector can keep a reliable bit while the remaining system approaches the state it would have reached with sensitivity switched off. The bit lives in a relative phase. Take away that phase and the distinction vanishes.</p>
    <p><strong>Double the wave number and the lower bound on reference action rises fourfold.</strong> The construction reaches this scaling with bounded coupling to squared material amplitude and a fixed energy density budget. It requires a collective phase reference. Can a local observer prepare and read it?</p>"""+links([
        ('records/Inside-R236/index.html','Try the detector'),
        (current+'Inside-R236/Record.md','Read the construction'),
        (current+'Inside-R236/Cost.md','Check the bound'),
        (current+'CORRECTIONS.md','Normalization correction'),
        (current+'Inside-R236/Checks.md','What Lean checks')]),'detector-gravity')
    body+=block('From measuring motion to testing gravity', """<p><strong>R192–R236 · 45 studies.</strong> Start with an instrument that misses something even when every pair comparison agrees. Then see how matter can distinguish two candidate geometries. Finally ask which gravity laws let a clock infer energy from its travels.</p>
    <p>Under specific assumptions about spacetime, locality and resolution, the clock argument selects the Einstein energy expression up to constants. Rapid waves show why finite readings alone can fail. The argument is a mathematical proposal under review.</p>"""+links([
        ('records/Inside-R204/index.html','R204 · Published qubit data'),
        ('records/Inside-R223/index.html','R223 · A rival geometry'),
        (current+'Inside-R224/Matter.md','R224 · A material test'),
        ('records/Inside-R235/index.html','R235 · The clock comparison'),
        ('records.html#waves','Browse all 45 studies'),
        (G+'proofs/relay192.md','Formal proofs and limits')]),'motion-gravity')
    body+=block('What changes when a clock restarts?', """<p><strong>R191 · Can a short wait make one part of a record count for more?</strong> The exchange law assigns whole counts. If the same law holds when the observer starts again, a change in relative weights must clear a minimum. A continuous clock can take steps smaller than that.</p>
    <p>Take one coherent clock with continuous advances that compose by adding elapsed times. If restarts obey the law at arbitrarily short positive times, removing a common gain leaves unitary motion. This preserves the overlaps between states. Every finite Hermitian generator still fits. The law leaves open which interactions occur in nature.</p>
    <p>Lean checks the finite threshold. The continuous argument is on paper. In a separate simulation, two clocks have identical frequencies. Rotate one by 45 degrees and a detector that was silent clicks in 25% of the comparisons on average over eight ticks.</p>"""+links([
        ('records/Inside-R191/index.html','Try the hidden rotation'),
        (G+'papers/relay-2026-12-25/Inside-R191/Main.md','The finite threshold'),
        (G+'papers/relay-2026-12-25/Inside-R191/Clock.md','From counting to motion'),
        (G+'papers/relay-2026-12-25/Inside-R191/Checks.md','What Lean checks'),
        (G+'papers/relay-2026-12-25/R188-R191.md','R188–R191 in order')]),'restart')
    body+=block('Can separate readings predict what happens together?', """<p><strong>R190 · Reverse the order of two controls.</strong> In one designed example, 150 simulated readings taken separately predict a probability of 1 in 57,122 for an outcome in one order and 57,121 in 57,122 for that same outcome in the other.</p>
    <p>R191 asks what made that prediction possible. Change the alignment between the two controls and all 150 readings still agree while the predictions swap places. Allow extra energy levels and both probabilities can come within 0.001 of a coin toss. A shared preparation and a bound on the accessible levels matter.</p>"""+links([
        ('records/Inside-R190/index.html','Reverse the order'),
        (G+'papers/relay-2026-12-25/Inside-R190/Geometry.md','Recover the input geometry'),
        (G+'papers/relay-2026-12-25/Inside-R191/Calibration.md','Two ways the prediction can fail'),
        (G+'papers/relay-2026-12-25/Inside-R191/Compare.md','Compare both paths directly')]),'order-test')
    body+=block('How can an ordinary clock imitate a gravity test?', """<p><strong>R188 · A wave can reproduce both preferred R187 decisions.</strong> Two fresh probes can separate the proposed timing laws in a model where the probes contribute energy and have no direct interaction. An extra coupling can imitate that signal too.</p>
    <p><strong>R189, corrected in R190.</strong> In the ring example a limit of 3.75 energy units rules out an exact copy. It also rules out the target. At 5 units an ordinary positive clock copies the selected channels exactly. The bound holds, but the comparison cannot identify gravity.</p>"""+links([
        ('records/Inside-R188/index.html','Try two fresh probes'),
        ('records/Inside-R189/index.html','Change the energy allowance'),
        (G+'papers/relay-2026-12-25/R190.md','Read the correction'),
        (G+'papers/relay-2026-12-25/Inside-R190/Work.md','Test the energy transfer'),
        (G+'papers/relay-2026-12-25/Inside-R191/Field.md','A local three-reading test')]),'clock-copy')
    body+=block('Can a clock test the law that makes it tick?', """<p><strong>The first reading is almost identical. The second changes sign.</strong> Try a model of an expanding world with three quantum registers. Two act as switches. Change the preparation of the third and watch what happens to the comparison.</p>
    <p>One shared rate based on the mean energy predicts a second score of −0.99944. Applying the square root to each energy component gives +0.99946. The numbers come from a mathematical model. The R188 wave construction imitates both decisions. Select the timing error in the experiment to see how the signal can disappear.</p>"""+links([
        ('records/Inside-R187/index.html','Compare the two laws'),
        (G+'papers/relay-2026-12-25/Inside-R188/Carrier.md','The R188 imitation'),
        (G+'papers/relay-2026-12-25/Inside-R187/Three.md','Read the calculation'),
        (G+'papers/relay-2026-12-25/Inside-R187/Field.md','How a wave can fool us'),
        (G+'papers/relay-2026-12-25/R182-R187.md','R182–R187 in order'),
        ('records/Inside-R186/index.html','Who can read the record?'),
        (G+'papers/relay-2026-12-25/Inside-R187/Checks.md','Check the result')]),'clock-test')
    body+=block('What every pair can miss', """<p><strong>Six oscillators. A clock at each site. Two different worlds give identical answers to every pair.</strong> Try reversing the axes until the two pictures agree. Connect the third clock and a sign around the loop survives every reversal.</p>
    <p>R181 asks what shared records determine before a layout of the world is supplied. In a quadratic wave model, local clocks can recover the dynamics they reach. A separate interaction can remain dormant until all three sites are excited. The results are mathematical predictions under stated assumptions.</p>"""+links([
        ('records/Inside-R181/index.html','Connect the third clock'),
        ('records/Inside-R180/index.html','Count directions'),
        (G+'papers/relay-2026-12-25/R176-R181.md','R176–R181 in order'),
        (G+'papers/relay-2026-12-25/Inside-R181/Records.md','History theorem'),
        (G+'papers/relay-2026-12-25/Inside-R181/Checks.md','Check the proof')]),'third-clock')
    body+=block('Can a clock hide a current?', """<p><strong>The current stays at 0.5. The balance error changes from zero to −1.</strong> Run the same model twice. Choose <em>Hide current</em>, then <em>Unit advance</em>. Only the rule for advancing the clock has changed.</p>
    <p>R175 asks what one material clock rule can establish across many preparations. In a smooth canonical model with three spatial dimensions, consistency fixes the shape of the gravitational kinetic term. A separate mechanical test can fix the sign and relative scale if the instruments share the required calibration. Building both tests in the same physical system remains an open problem.</p>"""+links([
        ('records/Inside-R175/index.html','Try the clock'),
        ('records/Inside-R174/index.html','Balance two signals'),
        ('records/Inside-R173/index.html','Compare moving instruments'),
        (G+'papers/relay-2026-12-25/R165-R175.md','R165–R175 in order'),
        (G+'papers/relay-2026-12-25/Inside-R175/One.md','Read the derivation'),
        (G+'papers/relay-2026-12-25/Inside-R175/Checks.md','Check the result')]),'one-clock')
    body+=block('Which interactions can a shared measurement miss?', """<p><strong>Two spins can become entangled while a comparison of their common motion sees nothing change.</strong> Let one field act differently at each site. In a six-spin example, 44 exact probabilities can reveal which groups evolve independently. Measuring those probabilities takes repeated trials.</p>
    <p>Try an earlier step. Two simulated systems agree at every fixed setting on the energy spectrum and the return signal from the chosen state. Give them four clock ticks in a different order. The agreement disappears. The new papers ask which laws survive combining systems, and what reversing three pulses can tell us about the number of control directions.</p>"""+links([
        ('records/Inside-R163/index.html','Try four clock ticks'),
        (G+'papers/relay-2026-12-25/Inside-R164/Profiles.md','R164 · Find hidden interactions'),
        (G+'papers/relay-2026-12-25/Inside-R164/README.md','Three directions and a mass term'),
        (G+'papers/relay-2026-12-25/Inside-R164/Exchange.md','Measure an exchange'),
        (G+'papers/relay-2026-12-25/Inside-R163/Plane.md','What survives composition'),
        (G+'papers/relay-2026-12-25/Inside-R162/README.md','R162 · Two moving copies')]),'shared-measurement')
    body+=block('How far can one detector see?', """<p><strong>Two models agree on one reading. On another, one gives a 100% chance of return and the other about 57%.</strong> Start both in the same state. Prepare them in three steps. An extra connection is invisible if the detector keeps only the leading signal at high momentum. Change when you look, and the connection shows up.</p>
    <p>R160 asks how repeated yes-or-no readings can test a common geometry of motion when every relevant state is represented. R161 starts from a single state. In a finite quantum model with repeatable controls, exact return probabilities can test the law on everything reachable from that start. The numerical example compares two invented systems.</p>"""+links([
        ('records/Inside-R161/index.html','R161 · Find the hidden state'),
        (G+'papers/relay-2026-12-25/Inside-R161/README.md','Read the main argument'),
        (G+'papers/relay-2026-12-25/Inside-R161/Tip.md','What 20 trials can decide'),
        (G+'papers/relay-2026-12-25/Inside-R161/Frame.md','A motion two copies can miss'),
        (G+'papers/relay-2026-12-25/Inside-R161/Checks.md','What Lean checks'),
        ('records/Inside-R160/index.html','R160 · Vary the delay')]),'one-detector')
    body+=block('What does silence tell you?', """<p>An app offers to show you the next step in a puzzle more often when that step has changed. Noon comes and goes without an offer. What did you learn? Would you enjoy the break or keep watching the clock?</p>
    <p>Try two invented examples in IDA. Change how someone responds to a quiet interval and see when an apparent advantage disappears. A proposed test includes a break with no early offer window. Whether the routine helps anyone is unknown.</p>"""+links([
        ('ida-silence.html','Try the two examples'),
        (G+'apps/ida-lab/Silence/README.md','Test the whole experience'),
        (G+'apps/ida-lab/Frozen/README.md','How much evidence would it take?'),
        ('ida-lab.html','Visit the IDA lab')]),'ida-silence')
    body+=block('What can two short waves tell us?', """<p><strong>An observer can reconstruct a reading from a wave that spans a ring without preparing that wave.</strong> Start with a short wave covering two blocks. Repeat with a sign change halfway along it. Take one and a half times the first reading and subtract half the second. The answer is exact when the measurement’s Fourier range fits one block. The worst-case error doubles, and that cost is optimal for linear unbiased estimates on this patch.</p>
    <p>Try six readings on a simulated ring of 30 sites. A proposed motion law fails even with an error of ±0.006 per combined probability, under the stated clock and phase assumptions. A separate analysis of 24 intervals in a published lattice simulation shows why the direction of a gap ratio is harder to settle.</p>"""+links([
        ('records/Inside-R159/index.html','R159 · Combine the waves'),
        (G+'papers/relay-2026-12-25/Inside-R159/README.md','Read the proof'),
        (G+'papers/relay-2026-12-25/Inside-R159/Width.md','Which geometry can gaps reveal?'),
        (G+'papers/relay-2026-12-25/Inside-R159/Evidence.md','Check the published intervals'),
        (G+'papers/relay-2026-12-25/Inside-R159/Checks.md','What Lean checks')]),'short-waves')
    body+=block('Would an extra signal help someone pause?', """<p>Someone setting a task aside may want quiet or a reminder. Respect that choice. If either would be welcome, would one more piece of information help decide when to offer a reminder?</p>
    <p>Explore an invented example in which missing responses leave the best yes-or-no rule at risk of losing five percentage points. Change the chance of an offer and the cost of gathering a signal. These are planning calculations. Whether IDA helps people remains open.</p>"""+links([
        ('ida-invitation.html','Try the decision'),
        (G+'apps/ida-lab/Invitation/README.md','What to measure first'),
        (G+'apps/ida-lab/Invitation/Choice.md','Why missing answers matter'),
        ('ida-lab.html','Visit the IDA lab')]),'ida-invitation')
    body+=block('What does an average hide?', """<p><strong>Two different laws give a moving detector exactly the same long-run average.</strong> Look at the timing of its signal. Three energy levels give two gaps measured from the lowest level. Divide the larger gap by the smaller one. Even if the clock runs at a different rate on the next run, that rate cancels.</p><p>In R157, increasing momentum along one direction must increase this ratio under the square-root energy law. In the simulation it rises from 5.183 to 5.445. A rival law gives a fall from 4.874 to 4.766. The test depends on tracking the same three levels and giving them equal momentum in each run. How could an instrument verify those conditions for itself?</p><p>In R158, the same three levels let us put a number on the next reading. Two sets of masses fit the first three ratios exactly. At the next step one predicts 2.26186 and the other 2.24132. A reading of 2.25 would rule out both.</p>"""+links([
        ('records/Inside-R158/index.html','R158 · Break the tie'),
        (G+'papers/relay-2026-12-25/Inside-R158/README.md','What three steps can identify'),
        ('records/Inside-R157/index.html','R157 · Compare the two laws'),
        (G+'papers/relay-2026-12-25/Inside-R157/Motion.md','Three levels and six directions'),
        (G+'papers/relay-2026-12-25/Inside-R157/README.md','How the detector works'),
        ('records/Inside-R156/index.html','R156 · Try the third turn'),
        ('records.html#relay','R141–R191 · All 51 studies')]),'moving-detector')
    body+=block('Can you set a task aside?', """<p>Imagine sorting parcels for a ferry. Would it be easier to take a break if you knew the next instruction would be waiting? Try four versions of the same pause. Change when you hear about the reminder and whether anyone interrupts to ask how the break feels.</p><p>The IDA walkthrough uses a fictional task and saves no answers. The accompanying proof asks how much a report given when prompted can tell us about an uninterrupted pause. Whether the reminder helps anyone remains open.</p>"""+links([
        ('ida-pause.html','Try all four routes'),
        (G+'apps/ida-lab/Pause/README.md','What can we learn about a quiet pause?'),
        (G+'apps/ida-lab/Pause/Strata.md','Compare two invented groups'),
        ('ida-lab.html','Visit the IDA lab')]),'quiet-pause')
    body+=block('The nineteenth reading', """<p><strong>Two models agree on every energy level at eighteen settings.</strong> Reverse one direction at the nineteenth. One model gives 12 and 15 for the squared energies. The other gives 9 and 18. What did the first eighteen readings hide?</p><p>R155 connects a test of particle emission to a shared geometry of motion. Within a finite matrix model, complete spectra at 19 settings in three dimensions can check the same law. The example is synthetic. Whether nature supplies every comparison the proof needs remains open.</p>"""+links([
        ('records/Inside-R155/index.html','Change the last setting'),
        (G+'papers/relay-2026-12-25/Inside-R155/README.md','Read the theorem'),
        (G+'papers/relay-2026-12-25/Inside-R155/Finite.md','Why 19 suffice'),
        ('records/Inside-R154/index.html','Try two beams'),
        (G+'papers/relay-2026-12-25/README.md','R141–R191 in order')]),'geometry-test')
    body+=block('Could asking change who returns?', """<p>If you interrupt a pause to ask how it feels, the question itself might bring the task back to mind. Equal return rates can hide different people coming back. Explore what the numbers allow, what a sensor could add and what the published experiments actually tested. IDA remains a research proposal.</p>"""+links([
        ('ida-asking.html','Test the interruption'),
        ('ida-wear.html','Weigh a sensor'),
        ('ida-pairings.html','Compare pairings'),
        ('ida-lab.html','Visit the lab')]),'asking')
    body+=block('What does a successful signal prove?', """<p><strong>Every fixed wavelength fades. A message can still get through.</strong> On longer journeys a sender can retune the wave and make both ends wider. In one model the chance of delivery can approach 100% at twice the speed of the stable waves.</p><p>R145 gives one clock two different returns. R146 asks what would force the speeds to agree. R147 shows why successful delivery alone falls short and calculates what it costs to keep the faster wave useful. A universal law for the speed of signals remains open.</p>"""+links([
        ('records/Inside-R147/index.html','Try a fading wave'),
        ('records/Inside-R146/index.html','Test six directions'),
        ('records/Inside-R145/index.html','Try the two returns'),
        (G+'papers/relay-2026-12-25/R147.md','R147 study and download'),
        (G+'proofs/relay141.md','Proofs and checks')]),'speed')
    body+=block('Can a well-timed reminder help someone pause?', """<p>Two reminders can leave the same amount to remember yet require different work. A separate rehearsal catches a cue given too soon even when all the recorded answers stay the same. The records are synthetic. Relief during a break is an open question.</p>"""+links([
        (G+'apps/ida-lab/Coordination/README.md','What a note must do'),
        (G+'apps/ida-lab/TimingReplay/README.md','Inspect the timing test'),
        ('ida-lab.html','Open the IDA lab')]),'ida-timing')
    body+=block('What does a return time measure?', """<p><strong>R144 · A switch changes the sign of an echo.</strong> A spin pattern can bring back an answer in half the leading time required by the single-carrier model. Both models count the same number of links and bound each interaction. They allow different preparations and dynamics. See what happens when a signal is already near the switch.</p><p><strong>IDA · A separate question about memory.</strong> If a note saves the right two digits, you can put down the entire puzzle. Would that make the pause feel easier? Try the example and inspect the proposed test.</p>"""+links([
        ('records/Inside-R144/index.html','Try the spin echo'),
        (G+'papers/relay-2026-12-25/R144.md','R144 study and archive'),
        ('ida-code.html','Try the IDA puzzle'),
        (G+'apps/ida-lab/ReturnCode/README.md','IDA proof and protocol')]),'spin-return')
    body+=block('How fast can an answer come home?', """<p><strong>R143 · A sharp round-trip time.</strong> Send one excitation to a distant switch. Under a bound on the coupling across each layer, the time needed for useful local evidence has a sharp leading scale. An autonomous four-lane receiver approaches that limit. The return itself indicates readiness.</p><p>At 1,024 hops, weakening the first bond raises the simulated chance of a correct reading at the selected time from 57.52% to 97.56%. This requires calibrated references and 546 extra storage modes at each output. The result concerns a quantum model with a supplied graph.</p>"""+links([
        ('records/Inside-R143/index.html','Change the time'),
        (G+'papers/relay-2026-12-25/R143.md','R143 guide and archive'),
        (G+'papers/relay-2026-12-25/Inside-R143/Speed/README.md','Speed proof'),
        (G+'proofs/relay141.md','Lean directory')]),'answer-time')
    body+=block('Can a reader remember which message came first?', """<p><strong>R142 · Inside the reader.</strong> Two bits arrive at a station. The station can compare them without changing how they travel. A bit that can tell the two direct arrival orders apart halves the leading probability of completion at short times. A phase shift alone can prevent completion entirely.</p>
    <p>To test for a difference, tune the starting site below every other site in energy. With positive hopping strengths and unitary updates on a finite connected simple graph, a difference between memory vectors for two journeys to the same place shows up in the exact return probability. The finite test can require extreme precision. A separate test on a single loop distinguishes possible route information from an unknown fixed phase. Two settings suffice in a calibrated range. Three work across the model. The comparison happens inside the device. Reading the final result still takes an outside observer.</p>"""+links([
        ('records/Inside-R142/index.html','Explore the reader'),
        (G+'papers/relay-2026-12-25/R142.md','R142 guide and files'),
        (G+'papers/relay-2026-12-25/Inside-R142/Probe/Rays.md','Two readings or three?'),
        (G+'papers/relay-2026-12-25/Inside-R142/Trace/README.md','The return test'),
        (G+'proofs/relay141.md','R141–R191 · Lean coverage')]),'arrival-order')
    body+=block('Both marks are there. Is the answer?', """<p><strong>R141 · Readers who arrive at different times.</strong> Three finite quantum devices look identical if you always read the marks together. Let the second reader wait an unknown time. Two designs both yield readable pairs about 97% of the time. Among those pairs, one preserves the answer and the other falls to chance.</p>
    <p>The calculation uses flat links, 512 steps and independent time windows in the long-time limit. Move the delay in the separate timed example to see what changes when someone reads the first mark.</p>
    <p><strong>In the IDA lab</strong>, a separate study asks whether a cue telling people what to do next reduces workload. Six of the 22 who reported less work in a fatigue session also reported lower awareness. The experiment did not test relief during a break.</p>"""+links([
        ('records/Inside-R141/index.html','Move the second reading'),
        (G+'papers/relay-2026-12-25/R141.md','R141 guide and files'),
        (G+'papers/relay-2026-12-25/Inside-R141/Delay/RelayGap.lean','R141 in Lean'),
        ('ida-lab.html#next-cue','Explore the 25 paired ratings')]),'two-readers')
    body+=block('When does a perfect answer disappear?', '''<p><strong>R140 · One source, two paths.</strong> A single quantum can produce two waves. Neither counter alone can tell which sign was set at the source. Together, at one instant, they give the right answer on every run. The energy can flow back and erase both marks.</p>
    <figure style="margin:1.5em 0"><a href="records/Inside-R140/index.html"><img src="media/r140-record.svg" width="800" height="370" style="width:100%;max-width:800px;height:auto" alt="The chance of a readable sign reaches 100% near time 7.273, then falls to 57.6% at time 20."/></a><figcaption>Each point is a first inspection in a finite quantum model. Choose a time to try the two counters.</figcaption></figure>
    <p><strong>What did we put in?</strong> A quantum law, calibrated paths and two blank registers. What comes out is the time at which their comparison is perfect and a bound on how long it is useful. A separate wave calculation shows how combining counts too early can hide the answer.</p>
    <p>Follow the route from <a href="records/Inside-R129/index.html">one moving spectral line</a> to <a href="records/Inside-R135/index.html">the geometry of motion</a>, <a href="records/Inside-R137/index.html">seven particle labels</a> and <a href="records/Inside-R138/index.html">a clock built from waves</a>. Each step names its own assumptions. Deriving them all from one physical law remains open.</p>'''+links([
        ('records/Inside-R140/index.html','Try the counters'),
        (signal.READ_URL+'Inside-R140/Memory/README.md','Check the perfect instant'),
        (signal.READ_URL+'Inside-R140/Evidence/README.md','Compare optical data'),
        ('records.html#signal',signal.SPAN+' in order'),
        (G+'proofs/signal.md','655 Lean statements'),
        (signal.URL+'CHECKS.md','Reproduce the results')]),'shared-sign')
    body+=block('Will the first answer still be there?', '''<p><strong>R127 · A record without choosing the time.</strong> A signal passes a detector, reflects and passes it again. The second visit can undo the first mark. A correct reading on the outward journey tells us surprisingly little about what a later visitor will see.</p>
    <p>In a two-lane simulation, both detectors click with probability above <strong>99.97%</strong> on the first pass. A phase applied before the switch separates their histories. In the largest box the long-time click fractions are <strong>50% and 88.25%</strong>.</p>
    <figure style="margin:1.5em 0"><a href="media/r127-time.svg"><img src="media/r127-time.svg" width="800" height="352" style="width:100%;max-width:800px;height:auto" alt="Over one trip both means are 76.81%. Over 100,000 trips the means are 50.00% and 76.52%."/></a><figcaption>For a box of length 512, both runs average 76.81% over the first trip. After 100,000 trips they average 50.00% and 76.52%. Open the chart for a larger view.</figcaption></figure>
    <p>Now require the first answer to survive 10,000 visits, even when the later signals change. With seventeen possible answers, a pure blank and fixed reversible updates, the smallest exact memory has <strong>170,001 distinguishable levels</strong>. The proof gives a matching construction.</p>
    <p>A separate stationary counter exceeds 99.99% accuracy in one engineered example. Its energy cost, the construction for the first answer and the simulation belong to three distinct calculations. Quantum dynamics and calibrated controls are supplied.</p><br>'''+links([
        ('records/Inside-R127/index.html','Try R127'),
        (saved.READ_URL+'R127.md','R127 guide'),
        (saved.READ_URL+'Inside-R127/Bench/README.md','Compare the detectors'),
        (saved.READ_URL+'Inside-R127/Visits/README.md','Prove the memory cost'),
        (saved.READ_URL+'Inside-R127/Plateau/Cost.md','Count the energies'),
        ('records.html#holding',saved.SPAN+' in order'),
        (G+'proofs/holding.md','Lean statements'),
        (saved.URL+'CHECKS.md','Reproduce the checks')]),'first-answer')
    body+=block('What can an independent test reveal?', '''<p><strong>R125 · Ask a fifth reader.</strong> Sixteen readers each get a sign right 75% of the time. Every set of four can pass the independence test and the majority can still be right every time. Testing groups of five forces some ties or losses in this model.</p>
    <p><strong>IDA · Recoverability Lab.</strong> Can the history of a signal predict performance on an independent visual task? Compare simulated examples. In a separate check on archived EEG, 107 of 109 participants showed higher posterior alpha power with eyes closed. But just 11 pairs passed the shared posterior reference check. Simple alpha ranked all 11 correctly. <a href="ida-lab.html#coverage">Explore the 98 pairs the reader missed.</a> The candidate missed all three synthetic prediction tests. Whether a prompt helps people remains open.</p><br>'''+links([
        ('records/Inside-R125/index.html','Change the number of readers'),
        ('records/Inside-R126/index.html','Compare two clocks'),
        ('ida-lab.html','Open the IDA lab'),
        (G+'apps/ida-lab/README.md','Lab method'),
        (G+'apps/ida-lab/BASELINE.md','Archived EEG check'),
        (G+'apps/ida-lab/demo.txt','Three synthetic tests'),
        (G+'apps/ida-lab/CENTRE.md','What would count as recovery?'),
        (G+'proofs/idalab.md','Cost of an extra observation')]),'independent-test')
    body+=block('Do both waves slow down?', '''<p><strong>R116 · A shared record.</strong> Two waves can carry messages perfectly while losing track of each other. A two-copy comparison reveals whether their speeds agree. In the ideal example it takes 542 trials for a 95% chance of detecting the stronger difference.</p>
    <p><a href="records/Inside-R116/index.html">Change the second signal.</a> At each background six directions suffice in the model. If the test passes on a neighborhood, a regular first-gradient scalar law is fixed locally by its response through order four. Lean verifies the fifth-order algebra. Why an observer should need that exact protection remains open.</p>
    <p><strong>R115 · The unused reading.</strong> An elastic material can hide a different interaction throughout a single history, even if you record every direction of expansion. Keep the material and energy fixed and change the wavelengths. A comparison of the two runs can identify the interaction.</p>
    <p><a href="records/Inside-R115/index.html">Try a second kind of observation.</a> Measure the wave directly, leave out a mass term, then look at the reading the model missed. The experiment is a simulation with calibrated fields. The proof states what a physical instrument would have to measure.</p>
    <p><strong>R114 · The fifth reading.</strong> In two expanding model worlds the first four clock durations match exactly. The interaction strength is 1 in one world and about 7.18 in the other. The fifth reading differs by only 6.386 × 10⁻³⁹ cycles. A joint quantum comparison can reveal the difference given extreme calibration.</p>
    <p><a href="records/Inside-R114/index.html">Change what the observer knows.</a> Keep the same seven waves. With a short list of possibilities the observer needs ten early readings. A wider list can raise the count to seventeen. These are results for a specified family of equations and ideal phase durations.</p>
    <p><strong>R113 · Same two records, different physics.</strong> In one model world every element of the clock material keeps time. In a second, only half do. The clocks change the pressure and the pressure changes expansion. Both worlds can give the same two readings even though a matter interaction is present in just one.</p>
    <p><a href="records/Inside-R113/index.html">Split one clock into two.</a> Their rates add up to the old rate at every density, so mean energy and pressure stay fixed. The third record reveals the difference. The proof covers a specified continuum model. A physical realization remains open.</p>
    <p><strong>R111 · The blind spot.</strong> Imagine all your experiments let fields vary only in time and along one spatial axis. Two laws give exactly the same equations in every one of those experiments. Even a perfect clock cannot tell them apart.</p>
    <p><strong>R112 · Turn the wave.</strong> Send a wave across the original direction. In a model where the wave changes gravity and the receiver adds its own energy, the two choices of interaction predict different field strengths at the same station. An offset of up to 0.0004 still leaves room for a decision.</p>
    <p>Can the wrong law predict exactly the right length? It can if the expansion starts a little faster. <a href="records/Inside-R112/Meter/index.html">Read the same ruler once earlier</a> to see why two measurements identify both the coupling and the starting rate in this model.</p>
    <img src="media/r112-ranges.svg" width="760" height="234" style="display:block;width:100%;max-width:760px;height:auto;margin:1.3rem 0" alt="Predicted field with offset. For η = 12 the range is 0.0076 to 0.0098. For η = 0 the range is 0.0108 to 0.0130. The threshold is 0.0103.">
    <p>The diagram shows the conservative bounds used by the receiver. The interactive experiment gives tighter bounds for the same model. The wave train and the receiver’s mean energy both enter the gravitational equations. Which interaction nature uses remains open.</p><br>'''+links([
        ('records/Inside-R116/index.html','Try R116'),
        (obs.READ_URL+'R116.md','R116 guide'),
        (obs.READ_URL+'Inside-R116/Material/README.md','Classification'),
        ('records/Inside-R115/index.html','Try R115'),
        (obs.READ_URL+'R115.md','Elastic material'),
        (obs.READ_URL+'Inside-R115/Law/README.md','Testing a new preparation'),
        ('records/Inside-R114/index.html','Try R114'),
        (obs.READ_URL+'R114.md','Finite readings'),
        (obs.READ_URL+'Inside-R114/Finite/README.md','Counting theorem'),
        ('records/Inside-R113/index.html','Try R113'),
        (obs.READ_URL+'R113.md','Split clocks'),
        (obs.READ_URL+'Inside-R113/README.md','Three-clock study'),
        ('records/Inside-R112/index.html','Try R112'),
        (obs.READ_URL+'R112.md','Short guide'),
        (obs.READ_URL+'Inside-R112/README.md','Read the mathematics'),
        (obs.READ_URL+'Inside-R112/Receiver/README.md','Check the receiver'),
        (obs.READ_URL+'Inside-R111/README.md','R111 · Why the interaction disappears'),
        (obs.READ_URL+'Inside-R111/Across/README.md','Linear pulse test'),
        ('records.html#observation','Explore '+obs.SPAN),
        (G+'proofs/observation.md','Lean proofs and reports')]),'directional-test')
    body+=block('Can a record select a law of motion?', '''<p><strong>R101 · 24 December.</strong> Mark a signal with one bit. Send it along two routes, let the waves interfere and record which exit fired. Knowing the controls, can you always read the original bit from the exit label and the remaining signal, whatever journeys came before?</p>
    <p>Take homogeneous waves in continuous time with at least two active directions. Under unitary evolution, finite propagation and irreducible internal dynamics, perfect recovery in every such comparison forces <strong>Dirac propagation</strong> after removing a common drift. The mass scale remains free. A model with discrete ticks shows where the argument breaks.</p>
    <p>In a separate test on archived Sycamore data, hiding the column labels left enough information to reconstruct <strong>40 parity contacts on each of 13 layouts</strong>. The reconstruction assumes a known family of circuits.</p><br>'''+links([
        ('records/R101/Explore/index.html','Explore R101'),
        (G+'papers/return-2026-12-24/R101/README.md','R101 research map'),
        (G+'papers/return-2026-12-24/R101/Cone/README.md','Why a Dirac law follows'),
        (G+'papers/return-2026-12-24/R101/Map/README.md','Check the Sycamore analysis'),
        ('records.html#return','Read R78–R101'),
        (G+'proofs/return.md','Lean proof guide')]),'propagation-test')
    body+=block('What if we count every launch?', '<p><strong>R77 · 24 December.</strong> Watch only the clocks that finish and the probe flips one time in five in both models. Count every launch. At the same read time, <strong>97.76%</strong> finish with feedback on one direct transition and <strong>67.04%</strong> finish with feedback on three smaller steps.</p><p>The unprobed transitions agree at zero energy. Attaching the probe to every step changes the experiment. These calculations rule out applying this feedback rule at any resolution without specifying where the probe acts.</p><p>A second model asks whether a weak probe can imitate a strong one. Move two levels in opposite directions and the instruments agree throughout the scan. Move them together and the predicted reading separates to <strong>10.00% versus 26.47%</strong>. Both tests await physical measurement.</p>'+links([('records/R77/Demo/index.html','Try the second test'),('records.html#measure','Explore R41–R77'),(G+'papers/measure-2026-12-24/R77/Refinement/README.md','See the failed rule'),(G+'papers/measure-2026-12-24/R77/Inverse/README.md','How much data suffices?'),(G+'proofs/measure.md','1,947 new Lean entries')]),'measurement')+block('Can two local clocks share one law?', '<p>Three qubits form two clocks that share a part. Check one clock at random. With three-to-one odds and a perfect finish, the best fixed motion can pass <strong>25 out of 32</strong> halfway checks on average. Limit each interaction to at most two sites and the ceiling falls to <strong>21 out of 32</strong>.</p><p>R40 proves the numerical gap in a finite quantum model. It also gives a fast pairwise counterexample when the finish is only approximate. The experiment awaits testing.</p>'+links([('records/Inside-SharedMotion/index.html','Change the time'),('records/Inside-SharedMotion/Shared-motion.pdf','Read the paper'),('records.html#motion','R37–R40'),(G+'proofs/motion.md','89 new Lean statements')]),'shared-motion')+block('Which clock wins?', '<p>Two clocks show eight distinct ticks. Which design lets you read an unknown offset more reliably and leave the clocks ready for someone else? <strong>The winner changes twice.</strong> Start with a blank answer register and B wins. Start with two equally likely slots and A wins. Add a reusable bit that can stay correlated with the answer and B wins again.</p><p>R23–R36 follow the cost of making a record through contact, memory, time and readout. These are finite quantum calculations. A physical trial and the origin of the interactions remain open.</p>'+links([('records/Inside-Meter/index.html','Change the reader'),('records/Inside-Meter/Inside-meter.pdf','Read the paper'),('records.html#renewal','14 studies in order'),(G+'proofs/renewal.md','562 new proof entries')]),'renewal')+block('The bit that never flipped', '<p>Imagine reading a clock and a bit together, once on each of many copies. When the hand points to the entrance, the bit reads 1 in <strong>10%</strong> of copies. At the exit it reads 1 in <strong>90%</strong>. The bit never changes. The clock selects different mixtures. In a finite quantum model we can tell exactly when this effect disappears at the two ends. A second experiment shows how a working memory can record an answer with just one blank bit and a supply of randomly filled cells.</p><br>'+links([('records/Inside-Absorption/index.html','Try the clock'),('records/Inside-Absorption/Internal-record.pdf','Read the paper'),('records.html#hand','Read R21–R22'),(G+'papers/memory-2026-12-23/Inside-Absorption/Checks.md','Proofs and checks')]),'clock-selection')+block('One reading, three futures', '<p>Pick one member from each of three groups. The starting odds are identical. After the members interact, about a third reach a previously empty level in two groups. In the third, <strong>none ever do</strong>. The clue is in the odds that two members of the same group disagree. In this finite model we can calculate exactly when a prediction from the average becomes reliable. The experiment awaits a physical test.</p><br>'+links([('records/Inside-Delay/index.html','Try the three groups'),('records.html#contact','Read R19–R20'),(G+'papers/memory-2026-12-23/Inside-Delay/Room.md','Derivation'),(G+'papers/memory-2026-12-23/Inside-Delay/Checks.md','51 Lean statements'),(G+'papers/memory-2026-12-23/Inside-Delay/Trial.md','Three-qubit tests')]),'group-test')+block('What did the memory cost?', '<p>Imagine a change that costs one unit of energy. The bit that records it can supply that unit, so the first reading gives <strong>zero</strong>. Reverse the bit and the reading becomes <strong>two</strong>. Their average gives the original <strong>one</strong>. Try changing the calibration to see why the method can fail. The experiment tests a proposed link between probability and energy in a finite quantum model. The predictions await a physical test.</p><br>'+links([('records/Inside-Store/index.html','Reverse the bit'),('records.html#memory','Read R16–R18'),('records/Inside-Pace/Invisible-swap.pdf','Clock paper'),(G+'papers/memory-2026-12-23/Inside-Store/Checks.md','Detector proofs'),(G+'papers/memory-2026-12-23/Inside-Store/Apparatus.md','Limits and controls')]),'memory-test')+block('Can a memory tell what wrote it?', '<p>Three machines copy the same bit. Change the input and look for three minus signs after <strong>one third of a tick</strong>. In the finite quantum model a specific writer gives <strong>18.75%</strong>. Every fixed sum of one- and two-qubit terms within the same energy range gives <strong>at most 6.25%</strong>. Widen that range and a pair control can imitate the result. Independent calibration and physical testing remain open.</p><br>'+links([('records/Window/index.html','Change the time and energy range'),('records/Window/Which-law.pdf','Nine-page paper'),(G+'papers/window-2026-12-22/Checks.md','72 Lean statements'),(G+'papers/window-2026-12-22/Trial.md','Proposed test'),('records/00-RELAY.html','Original copy test'),('records.html#witness','One-bit test'),('records.html#find','Search the collection')]),'record-test')+'</div>'+'''<div class="band"><div class="wrap pair">
<img src="media/cuts.svg" width="600" height="344" alt="The same network seen from two stations, with six and four crossing links respectively.">
<div><div class="over">One network, two listeners</div><h2>The echoes agree.<br>The boundaries differ.</h2>
<p>Choose either station and send one signal. Every ordinary return agrees, even if you wait forever. Yet six links leave one neighbourhood and four leave the other. One extra operation reveals the difference.</p>
<div class="actions"><a href="echo.html">Make the comparison →</a><a href="labs.html#boundary">Check the assumptions</a></div></div></div></div>
<div class="wrap">'''
    body+=block('When should you check your own map?', '<p>After five readings in a twenty-step example. The chance of an error is unchanged. More decisions now depend on the same instrument. In a separate physical model, even the time you read a distant pointer can reverse your answer.</p><br>'+links([('observer.html','Change the odds'),(G+'papers/clock-control-2026-12-20/When-the-Clocks-Cross.pdf','When the clocks cross · PDF'),('observer.html#singularity','A human singularity?'),(G+'docs/reading-order.md','All results in order')]),'current-work')
    body+=block('Which records can an observer use?', '<p>In a square lattice model the best division of whole sites costs 60 bits at tick 15. A quantum circuit can lower the cost to 57 bits. If its signals cannot travel far enough, it saves nothing.</p><br>'+links([('papers.html#boundary-cost','18 working papers'),(G+'papers/inside-2026-12-20/18-boundary/The-Cost-of-a-Boundary.pdf','The Cost of a Boundary · PDF'),(G+'papers/inside-2026-12-20/RESEARCH.md','Research map'),(G+'papers/inside-2026-12-20/CORRECTION.md','Area correction'),(G+'papers/clock-control-2026-12-20/BALANCE.md','Three-tick balance test')]),'boundary-cost')
    body+=block('Which measurement makes the difference?', '<p>In archived qubit readings, saving both inputs helped a forecast. Saving the selected bit lost that advantage. In a separate wave model, seven complete spectra decide whether two speed limits coincide.</p><br>'+links([('papers.html#measurements','21 working papers and notes'),(G+'papers/records-2026-12-20/FINDINGS.md','Findings and corrections'),(G+'papers/records-2026-12-20/CHECKS.md','Reproduce the checks')]),'measurements')
    return shell('index','Six gas histories, three sign comparisons', 'Daniel John Murray’s Bounded Observer programme through R601. Try a numerical wave test for six gases and see when a gravitating reader can recover a quantum record.',body+'</div></details>')

def observer():
    law=G+O+'formal/InsideKernel/Law.lean'
    clk=G+'papers/clock-control-2026-12-20/'
    body=op('Daniel John Murray   /   Ongoing research   /   21 December 2026','Who checks <em>the observer?</em>', 'Imagine you are mapping a world. Your instrument might have swapped every left and right. How much of the world should you map before turning the instrument on itself?')
    body+='''<div class="callout" id="mapmaker">
<h3>Try the mapmaker’s decision</h3>
<p>Each step buys one new reading. A perfect check takes two steps and corrects every saved reading. You score a point for each right answer at the end of every step, guessing on unread features. No feedback arrives until the end.</p>
<div class="tools" id="map-controls" hidden>
<label>Chance of a reversal<select id="risk"><option value="0">None</option><option value="5">5%</option><option value="10">10%</option><option value="15" selected>15%</option><option value="25">25%</option><option value="50">50%</option></select></label>
<label>Time available<select id="horizon"><option value="6">6 steps</option><option value="10">10 steps</option><option value="20" selected>20 steps</option><option value="40">40 steps</option></select></label>
<button id="map-reset" type="button">Reset example</button></div>
<div class="map-result" role="status" aria-live="polite" aria-atomic="true">
<p class="over">Best time to check</p><h3 id="map-choice">After five readings</h3>
<div class="map-strip" id="map-strip" aria-hidden="true"></div>
<p id="map-score">At 15% risk with 20 steps, the best plan earns 87.5 expected points above guessing. Skipping the check earns 73.5.</p>
</div>
<p class="quiet">Green circles add readings. Orange diamonds mark a check when the plan includes one. Each unknown feature is an independent fair binary choice. All features count equally and the instrument has one shared orientation.</p>
</div><script src="mapmaker.js" defer></script>'''
    body+=block('What changed at reading five?', '''<p><strong>The evidence of a fault stayed exactly the same.</strong> Every possible map can be explained by either orientation. What grew was the number of answers a single correction could improve. If all you care about is whether two features agree, reversing both changes nothing. Then the check is worthless.</p>
<p>In the twenty-step example, delaying calibration by one entry gains two steps of use at 0.35 expected points each. It loses 0.15 points on every old entry. After four entries the gain still exceeds the loss. After five it falls short. Comparing the winning schedule with never checking finishes the calculation.</p><br>'''+links([(clk+'SelfMap.md','Read the decision model'),(clk+'SelfMap.lean','Lean algebra'),(clk+'SelfMap.txt','All 20-step scores'),(clk+'A-Note-for-Tomorrow.pdf','A note for tomorrow · PDF')]),'five')
    body+=block('A way out of the view from nowhere', '''<p>A description written from outside a system can quietly give the reader both the map and its correct orientation. Put the reader inside the system and the missing landmark becomes a scientific question. What could supply it? What would it cost? Which conclusions would survive without it?</p>
<p><strong>An exact answer exists from the record alone if and only if every allowed history with that record gives the same answer.</strong> A rule cannot give two answers to one input. Conversely, if all matching histories agree, assign their common answer to that record. The proof fits in two sentences. Computing the answer can still be hard.</p>
<p>Try it on two listening posts. All ordinary echoes agree, yet the boundaries have six and four links. Any single numerical guess has worst-case error at least one. Guess five and you attain that bound. A new operation that distinguishes the boundaries is worth more here than any improvement in prediction from the same echoes.</p><br>'''+links([('echo.html','Run the two-post experiment'),(G+'docs/assumptions.md','Read the assumptions'),('proofs.html?q=LinkEcho','Check the extra operation')]),'inside')
    body+=block('Where finite matrices come from',
        row('Start with actions','Join two trips, reverse a trip, or stay put. Assign complex weights to returns. Require nonnegative weight for every allowed mixture, including all finite numbers of identical travellers exchanging endpoints. This is a strong condition on the comparisons an observer can make.',[(law+'#L107','Exact law'),(G+O+'REVIEWER_GUIDE.md','Related mathematics')],number='01')+
        row('Derive the size','The weight of staying put must be a nonnegative integer. It fixes the matrix size. The exchange condition holds exactly when a finite complex matrix representation reproduces every return by its trace. Joining trips becomes multiplication and reversal becomes taking the adjoint.',[(law+'#L147','Whole-number result'),(law+'#L215','Size from the identity'),(law+'#L257','Equivalence in Lean')],number='02')+
        row('Recover familiar physics','With a specified preparation and consistency requirements, a further theorem fixes the probability rule for yes-or-no quantum questions. With a network and suitable interactions, influence can reveal distance. Each addition has its own proof obligations.',[('proofs.html?q=only_one_chance_rule','Chance rule'),('proofs.html?q=how_far_you_are','Distance'),('project.html#gravity','Gravity and its extra premise')],number='03')+
        row('Build the instrument','The clock papers put the writer, switch and readers into one quantum model. For any fixed finite connected network the paper argues for a reliable late reading with a specified energy budget. Waiting time, gate length and apparatus size may grow. A separate classical calculation assumes Einstein gravity to test an expanding space.',[(clk+'When-the-Clocks-Cross.pdf','Illustrated guide'),(clk+'SlowClock.md','Proof on paper'),(clk+'SlowClock.lean','Selected Lean steps'),(clk+'TravellingSource.md','Expanding space')],number='04')+
        note('Does the theorem settle infinity?', 'The matrix size is a conclusion. The number of tests allowed by the premise has no fixed ceiling, and the weights are complex numbers. A finite matrix description of these records leaves the size of the physical universe undecided.'),'matrices')
    body+=block('What can AI discover from a record?', '''<p>AI can help physicists find formulas and check difficult calculations. <a href="https://openai.com/index/new-result-theoretical-physics/">OpenAI and collaborators</a> report a formula for a gluon amplitude. <a href="https://www.anthropic.com/research/yes-claude-can-do-nine-loops">Anthropic’s guest authors</a> describe computing and checking a nine-loop amplitude in a particular gauge theory. <a href="https://deepmind.google/blog/accelerating-mathematical-and-scientific-discovery-with-gemini-deep-think/">Google DeepMind</a> describes a mathematics agent that revises candidate solutions after checking them for errors.</p>
<p>Give every one of those systems the same anonymous echo record, with either post equally likely and no other clues. Each must have the same distribution of guesses in the two cases. Its average chance of naming the right post is exactly half if it must choose. The interesting task for AI is to design the missing measurement.</p>
<p>There are other routes to observer-centred physics. <a href="https://writings.stephenwolfram.com/2023/12/observer-theory/">Wolfram</a> asks what follows from computational limits and persistence. <a href="https://arxiv.org/abs/1011.6451">Chiribella, D’Ariano and Perinotti</a> reconstruct quantum theory from informational principles. The comparison to make here is precise. Which operations does each approach assume, which structure does it recover, and what additional physical choices does it leave open?</p><br>'''+links([(G+'docs/reading-order.md','Follow the results in order'),(G+F+'THE_FOREST.md','The 17 December overview')]),'ai')
    body+=block('Are we approaching a human singularity?', '''<p class="over">An interpretation to test</p><p>Imagine a community that becomes able to correct the instruments, categories and shared assumptions behind its own knowledge faster than it accumulates new errors. One correction might change the meaning of a million old records. That is the proposed turning point.</p>
<p><strong>A test for the first step.</strong> Give independent human and AI teams equal budgets. Randomly assign tasks with a hidden common reversal or ordinary independent noise. Allow one group to buy a reference check and the other to buy extra readings at the same cost. Score predictions on unseen cases, including the cost of checking. Repeat with a different lab and a different instrument.</p>
<p>If checking helps no more with shared errors than with independent noise, the proposed advantage in these tasks loses support. Success would establish a benefit in those tasks. A historical claim about humanity would still require evidence of sustained change across institutions and generations.</p><br>'''+links([(clk+'SelfMap.md','Mathematical starting point'),('claims.html?kind=F','Results that failed'),(G+'papers/inside-2026-12-20/CORRECTION.md','Read the area correction')]),'singularity')
    return shell('observer','Who checks the observer?', 'Try a mapmaker’s decision. Follow Daniel John Murray’s Bounded Observer framework from a rule about round trips to finite matrices, quantum probabilities and physical clocks.',body)


def idea():
    body=op('The idea   /   Foundations','What survives the round trip?', 'Imagine two possible worlds. If your available records agree in both, a question with different answers in those worlds needs another observation.')
    body+=note('An observer can be very simple.','A detector that remembers a click can compare it with the next one. A person can compare a report with a memory. These comparisons give a starting question. The mathematics below adds precise requirements.')
    body+=row('When does the reader change the experiment?', 'Give the instrument its own energy and pressure. In an expanding model it affects the geometry while accumulating its record. One question is whether six histories give distinct signals. Another is whether a quantum record survives this interaction. R601 and R600 answer different parts of that problem.', [('signs601.html','A numerical sign test'),('room600.html','Conditional recovery'),(GUIDE601,'R575–R601 guide')])
    body+=row('What could change the answer?', 'R570 gives two programs that agree on every return to the starting clock reading. Change the input or inspect the endpoint and the difference can become visible.', [('index.html#switch','Try the two laws'),('records570.html','Explore R570'),(G+d.CAPACITY+'Draft-R570/Clock.md','Read the argument')])
    body+=row('What survives when a label is erased?', 'R553 starts with two lists of alternatives on one scale. If acceptance ignores the labels, conservation of the total and zero rejection for matching lists force the rejected reading to be half the score of the difference. The reconstruction needs the additional comparison and duplicate rules.', [('index.html#swap','Swap two tokens'),('records553.html','Explore R553'),(G+'proofs/relay546.md','Read the formal scope')])
    body+=block('Three arguments and their limits',
        row('What can a record be?', 'The One Law assigns complex weights to round trips and imposes positivity on arbitrary finite superpositions of permuted copies. With the other stated operations this gives a representation by finite matrices and their traces. The observer’s chance rule needs additional assumptions about preparations and indistinguishable mixtures.', [('proofs.html?q=one_law_iff_quantum','Trace theorem'),('proofs.html?q=only_one_chance_rule','Chance rule'),('read/the-one-law/index.html','Original paper')],'one-law','01')+
        row('How does a body move?', 'Supply a network, the order of meetings and how they act. For an open, dense class of interactions a disturbance can reveal distance in links under the stated conditions. Special regular networks also support models of moving bodies. The law leaves the choice of network open.',[(G+F+'OBSERVERS_IN_SPACE.md','Motion and distance'),('proofs.html?q=how_far_you_are','Formal conditions')],'motion','02')+
        row('How might gravity enter?', 'A first-order gravitational equation near rest is equivalent to an extra agreement between two measures in a particular model. A further identification with energy requires more assumptions. Whether the same changes can drive a moving clock and the boundary independently remains open.',[(G+F+'GRAVITY_IN_A_LAWFUL_WEB.md','Gravity argument'),('proofs.html?q=gravity_in_a_lawful_web','Lean statement'),('claims.html?q=inside-bet-echoes','What could fail')],'gravity','03'))
    body+=note('The experiment to try next','Fix the clock, the interaction and one conversion factor before changing the state. Let one reader measure an ordinary echo and a second measure the boundary. A mismatch outside the agreed error on either station rejects that implementation. Agreement in a simulation still leaves a physical experiment to do.')
    body+=block('Where the branches meet','<p>The earlier approach to positive records uses symmetry and extra assumptions about how readings generate transformations. It has its own proofs. Each application also needs evidence connecting its measurements to the mathematical variables.</p><br>'+links([(G+'docs/assumptions.md','Assumptions by result'),(G+'papers/library-2026-10-12/papers/capstone.md','Earlier construction'),('labs.html#extensions','All nine extensions'),(G+'compare/README.md','Comparison with physics')]))
    body+=block('The complete programme','<p>Two foundations lead into nine extensions. The Observatory is the home for all the applications and their tests.</p><br>'+''.join(f'<p id="{r["id"]}">'+a(('labs.html#'+r['id']) if r['group']=='extension' else local(r['landing']),r['title'])+' · '+E(r['question'])+'</p>' for r in cat['branches']))
    return shell('project','The idea','What the loop law establishes, what the model supplies, and why the connection between motion and gravity remains open.',body)

def perspective():
    items=[
      ('Access','You hear an echo. That is an event available to you. What did the sound pass on its journey? Many routes might have produced the same sound.','1-access'),
      ('State','You remember a note from yesterday. Another person remembers a different one. Which difference could change what either of you expects today?','2-state'),
      ('Action','A second question changes the situation. In the network experiment, exchanging records reveals a distinction that waiting alone never would.','3-action'),
      ('Chart','You put a number on what you heard. Changing the scale can turn an average into a different answer. State which comparisons survive the change of scale.','4-chart'),
      ('Geometry','You can time a return without owning a map. Turning that interval into a distance needs a rule about how signals travel.','5-geometry'),
      ('Prediction','Write down the answer you expect before the next event. Which observation would force you to revise your account?','6-prediction')]
    body=op('A human starting point','What fits in a moment?', 'Think of the last conversation you remember. You can recall a phrase without reconstructing the whole room. Your record is selective. What can you still infer from it?')
    body+=''.join(row(x,y,[(G+'docs/'+z+'.md','Read this step')],f'gate{i}',f'0{i}') for i,(x,y,z) in enumerate(items,1))
    body+=note('What follows about a person?','A finite set of ordered labels covering a continuous lifetime must give at least one label a nonzero span. Which interval feels like the present, and why anything feels like something at all, remain open questions.')
    body+=links([('philosophy/book.html','Read the six essays'),('proofs.html?q=some_note_lasts','Check the limited theorem'),('inside.html','Try an inherited decision'),('project.html','Go to the foundations')])
    return shell('perspective','Your own perspective','From a finite memory to a testable comparison in six steps. Separate the mathematical statement from an interpretation of experience.',body)

def labs():
    body=op('Models and experiments','The Observatory','Every extension starts with a question. What record is available, which comparison would change the answer, and what happened when the idea was tested?')
    body+=row('Three sign comparisons', 'Six gas histories in a model of gravitating matter. Try distinguishing them using only the sign of a wave response relative to a reference. The table contains model predictions.', [('signs601.html','Try R601'),(DRAFT601+'README.md','Protocol and assumptions'),(DRAFT601+'finite.txt','Computed responses')])
    body+=row('A Room for a Record', 'What changes when the room grows in one direction or three? Compare two conditional predictions for the loss of a stored quantum record.', [('room600.html','Try R600'),(PAPER600,'Short paper (PDF)'),(GUIDE601,'R575–R601 guide')])
    body+=links([('records570.html','2 January · R554–R570'),('records553.html','1 January · R546–R553'),
                 ('index.html#swap','R553 · Swap two tokens'),
                 (CASEBOOK,'Upstream software casebook'),
                 ('records545.html','1 January · R501–R545'),
                 ('records545/R545.html','R545 · Test a prediction'),
                 ('records545/R544.html','R544 · Find physical parts'),
                 ('records500.html','31 December · R452–R500'),
                 ('records500/R500.html','R500 · Compare reports'),
                 ('records500/R495.html','R495 · Change the feedback'),
                 ('records.html','Other interactive collections'),
                 ('records.html#records412','R412–R451 · What must a record keep?'),
            ('records.html#records363','R363–R411 · How far can a finite test go?'),
            ('records.html#records334','R334–R362 · Who supplies the question?'),
            ('records.html#records327','R327–R333 · What changes when we compare?'),
                 ('records.html#records309','R309–R326 · What a record costs'),
                 *recent_labs(),
                 ('records.html#records252','R252–R308 · Motion, memory and the observer'),
            ('records.html#records237','R237–R251 · Signals, clocks and charge'),
            ('records.html#waves','R192–R236 · Geometry, matter and gravity'),
                 ('records/Inside-R236/index.html','R236 · Test the detector'),
                 ('records/Inside-R235/index.html','R235 · Compare two clocks'),
                 ('records/Inside-R204/index.html','R204 · Inspect the qubit data'),
                 ('records/Inside-R191/index.html','R191 · Try the hidden rotation'),
                 ('records/Inside-R190/index.html','R190 · Reverse the order'),
                 ('records/Inside-R189/index.html','R189 · Change the allowance'),
                 (G+'papers/relay-2026-12-25/R190.md','R189 · Corrected interpretation'),
                 ('records/Inside-R188/index.html','R188 · Two fresh probes'),
                 ('records/Inside-R187/index.html','R187 · Compare the laws'),('records/Inside-R181/index.html','R181 · The third clock'),('records/Inside-R180/index.html','R180 · Hidden directions'),('records/Inside-R175/index.html','R175 · Hide a current'),('records/Inside-R174/index.html','R174 · Balance the box'),('records/Inside-R172/index.html','R172 · Race the record'),('records/Inside-R163/index.html','R163 · Four clock ticks'),(G+'papers/relay-2026-12-25/Inside-R164/README.md','R164 · Reverse three pulses'),('records/Inside-R161/index.html','R161 · Find the hidden state'),('records/Inside-R160/index.html','R160 · Test the return'),('ida-silence.html','IDA · What silence tells us'),('records/Inside-R159/index.html','Try R159'),('records/Inside-R158/index.html','Try R158'),('ida-invitation.html','IDA · An extra signal'),('records/Inside-R157/index.html','Try R157'),('records/Inside-R156/index.html','Try R156'),('ida-pause.html','IDA · Four ways to pause'),('records/Inside-R155/index.html','Try R155'),('ida-asking.html','IDA interruptions'),('records/Inside-R147/index.html','Try R147'),('records/Inside-R144/index.html','Try R144'),('records/Inside-R143/index.html','Try R143'),('records/Inside-R142/index.html','Try R142'),('records/Inside-R141/index.html','Try R141'),('records/Inside-R140/index.html','Try R140'),('records/Inside-R127/index.html','Try R127'),('records/Inside-R112/index.html','Try R112'),('records/Inside-R111/index.html','Turn the wave'),('records/R101/Explore/index.html','Explore R101'),('records/00-RELAY.html','Copy a record'),('records/00-ODDS.html','Remember a lap'),('records/00-ATLAS.html','Test two-way influence')])
    body+=links([(G+'experiments/2026-12-19-measurements/README.md','Measurement studies'),('#boundary','The two observers'),('ida-lab.html','IDA · Recoverability Lab'),('ida.html','IDA · Try the headband'),('#tools','Interactive labs and software'),('#extensions','Nine extensions'),('claims.html?kind=F','Failed claims')])
    body+='<br>'+block('Can you count a boundary?', '''<p>Two observers, 14 places and the same passive echoes. The extra comparison prepares matching records across a neighbourhood and exchanges them. It requires synchronised control, clean memory and repeated measurements. A classical procedure can match the averages.</p>
<p><strong>Proposed demonstration.</strong> The algebra of the exchange has a Lean proof. The observer’s access to those operations is assumed. The demonstration leaves physical gravity open.</p><div class="actions"><a class="button" href="echo.html">Try the two observers →</a>'''+a(G+cat['echo']['href'],'Derivation and checks')+a('proofs.html?q=LinkEcho','Formal result')+'</div>','boundary')
    body+=block('Tools and test records','<div class="grid">'+''.join('<article><h3>'+a(local(t['href']),t['title'])+'</h3><p>'+E(t['description'])+'</p></article>' for t in cat['tools'])+'</div>','tools')
    body+=block('Nine extensions','<div class="grid">'+''.join(f'<article id="{r["id"]}"><div class="over">0{i}   /   Extension</div><h3>{a(local(r["landing"]),r["title"])}</h3><p>{E(r["question"])}</p><p>{E(r["outcome"])}</p>'+links([(local(t['href']),t['label']) for t in r['links']])+'</article>' for i,r in enumerate((b for b in cat['branches'] if b['group']=='extension'),1))+'</div>','extensions')
    body+=links([(G+'observatory/README.md','Observatory guide'),(G+'docs/branch-contract.md','How to add an extension'),(G+'observatory/catalog.json','Machine-readable list'),(G+'observatory/retained.md','Earlier laboratory sources')])
    return shell('labs','Observatory','One home for tests, software and nine extensions. Each branch names its evidence and limits.',body)

def browse(mode):
    lean=mode=='proofs'
    labels={b['id']:b['title'] for b in proof['libraries'] if any(f['library']==b['id'] for f in public)} if lean else kinds
    if lean:
        title='Lean proof index'
        desc='Search the formal statements by name, source file, library or claim. Follow each result to its exact line in the repository.'
        body=op('Verification','Find a proof',desc)
        body+=links([(PROOF601,'R575–R601 · Proof guide'),(G+d.READER_STUDIES,'R575–R601 · File index'),
            (G+'proofs/relay574.md','R573–R574 · Proof guide'),(G+d.RETURNS_STUDIES,'R573–R574 · File index'),
            (G+'proofs/relay572.md','R572 · Proof guide'),(G+d.SCALES_STUDIES,'R572 · File index'),
            (G+'proofs/relay571.md','R571 · Proof guide'),(G+'registry/studies-R571.json','R571 · File index'),
            ('records570.html','R554–R570 · Studies and checks'),(G+d.CAPACITY_STUDIES,'R554–R570 · File index'),('records553.html','R546–R553 · Studies and checks'),
            (G+'proofs/relay554.md','R554–R570 · Proof guide'),
            (G+'proofs/relay546.md','R546–R553 · Proof guide'),
            (G+d.FLAG_STUDIES,'R546–R553 · File index'),
            ('records545.html','R501–R545 · Studies and checks'),
            (G+'proofs/relay501.md','R501–R545 · Proof guide'),
            (G+d.PATH_STUDIES,'R501–R545 · File index'),
            ('records500.html','R452–R500 · Studies and checks'),
            (G+STUDY_FILES,'R412–R500 · File index'),
            (G+'proofs/relay412.md','R412–R451 · Proof guide'),
            (G+'proofs/relay363.md','R363–R411 · Proof guide'),
            (G+'proofs/relay334.md','R334–R362 · Proof guide'),
            (G+'proofs/relay327.md','R327–R333 · Proof guide'),
            (RECORDS363+'CHECKS.md','R363–R411 · Reproduce the studies'),
            (RECORDS334+'CHECKS.md','R334–R362 · Reproduce the studies'),
            (RECORDS327+'CHECKS.md','R327–R333 · Reproduce the studies'),
            (G+'proofs/relay309.md','R309–R326 · Proof guide'),
            (RECORDS309+'CHECKS.md','R309–R326 · Reproduce the studies'),
            (G+'proofs/relay252.md','R252–R308 · Proof guide'),
            (G+'proofs/relay237.md','R237–R251 · Proof guide'),
                     ('proofs.html?q=Record251.exact_speed','R251 · When the measured lines agree'),
                     ('proofs.html?q=Record250.return_floor','R250 · A bound on returns'),
                     (G+'proofs/relay192.md','R192–R236 · Proof guide'),
                     ('proofs.html?q=Record236.resource','R236 · Resource inequality'),
                     (G+'papers/relay-2026-12-26/Inside-R236/Checks.md','R236 · Scope of the checks'),
                     (G+'papers/relay-2026-12-26/CORRECTIONS.md','R236 · Normalization correction'),
                     (G+'proofs/relay141.md','R141–R191 · Proof guide'),
                     ('proofs.html?q=LoadLaw.originThreshold','R191 · Finite restart threshold'),
                     ('proofs.html?q=TwoViews.twoObservers','R190 · Two views of one spectrum'),
                     (G+'papers/relay-2026-12-25/Inside-R189/Checks.md','R189 · Energy bound'),
                     (G+'papers/relay-2026-12-25/Inside-R188/Checks.md','R188 · Probe checks')])
        body+='<p>R191 uses the exchange law to prove a finite gap in the change of relative weights. The extension to continuous clocks is a separate written proof.</p>'+links([
            (G+'papers/relay-2026-12-25/Inside-R191/Checks.md','R191 formal scope and replay'),
            (G+'papers/relay-2026-12-25/Inside-R191/Clock.md','Continuous argument'),
            (G+'papers/relay-2026-12-25/Inside-R190/Checks.md','R190 formal scope and replay')])
        body+=links([(G+'proofs/signal.md',signal.SPAN+' · Proof guide'),(G+'proofs/holding.md',saved.SPAN+' · Proof guide'),(G+'proofs/observation.md',obs.SPAN+' · Proof guide'),(G+'proofs/return.md','R78–R101 · Proof guide'),(G+'proofs/measure.md','R41–R77 · 1,947 new entries'),(G+'proofs/motion.md','R37–R40 · 89 new statements'),(G+'proofs/renewal.md','R23–R36 · 562 new statements'),(G+'proofs/internalclock.md','R22 · 41 new statements'),(G+'proofs/phase.md','R21 · 7 statements'),(G+'proofs/contact.md','R20 · 51 statements'),(G+'proofs/timers.md','R19 · 10 statements'),(G+'proofs/store.md','R18 · 32 statements'),(G+'proofs/pace.md','R17 · 34 statements'),(G+'proofs/labprotocol.md','R16 · 9 statements'),(G+'proofs/window.md','R15 · 72 statements'),('records.html#find','Search the collection'),(G+'papers/records-2026-12-22/PROOFS.md','306 Lean source files'),(G+'papers/records-2026-12-22/collection/Inside-Relay/RelayLaw.lean#L100','Writer theorem'),(G+'papers/witness-2026-12-22/WitnessLaw.lean#L56','Interaction test theorem')])
        body+='<p>The directory below includes the new studies and the earlier libraries. Reused sources are indexed once. The 22–30 December papers have separate local checks.</p>'
        body+=f'<p>The directory covers {len(proof["files"])} Lean files. Search returns {len(public):,} public declarations, including helper results. A formal proof checks a statement under its assumptions. The physical interpretation needs its own evidence.</p><br>'
        body+=links([(G+'proofs/README.md','Complete guide'),(G+'papers/inside-2026-12-20/PROOFS.md','951 statements in a separate guide'),(G+'papers/records-2026-12-20/PROOFS.md','19–20 December models'),(G+'proofs/receipts.md','Verification receipts'),(G+'proofs/index.json','JSON index'),('proofs.html?q=LinkEcho','Echo example'),('proofs.html?kind=ida','IDA models'),('proofs.html?kind=idalab','Recoverability Lab')])
        source='proofs/README.md'
        items=public
        hint='Try how_far_you_are, Born or LinkEcho'
    else:
        title='Evidence and tests'
        desc='See what is proved, under review, open to a test or already ruled out. Each assessment belongs to the model and operations named in its source.'
        body=op('Evidence','What stands up?',desc)
        body+=links([(G+'docs/programme-overview.md','Programme overview'),
                     ('records570.html','R554–R570 · Studies and checks'),(G+d.CAPACITY_STUDIES,'R554–R570 · File index'),('records553.html','R546–R553 · Studies and checks'),
                     (CASEBOOK,'Upstream software evidence'),
                     ('records545.html','R501–R545 · Studies and checks'),
                     ('records500.html','R452–R500 · Studies and checks'),
                     (RECORDS412+'README.md','R412–R451 · Models, assumptions and checks'),
                     (RECORDS363+'README.md','R363–R411 · How much can a test establish?'),
                     (RECORDS334+'README.md','R334–R362 · Assumptions and results'),
                     (RECORDS334+'Draft-R362/Four.md','R362 · Four ways to ask'),
                     (RECORDS327+'README.md','R327–R333 · Assumptions and results'),
                     (RECORDS327+'R333.md','R333 · Which comparison separates the models?'),
                     (RECORDS309+'README.md','R309–R326 · Assumptions and results'),
                     (RECORDS309+'R326.md','R326 · A failed prediction about two tables'),
                     (G+'papers/relay-2026-12-28/README.md','R252–R308 · Assumptions and results'),(G+'papers/relay-2026-12-27/README.md','R237–R251 · Assumptions and results'),
                     ('claims.html?q=record-twists-dynamics','R251 · What equilibrium misses'),
                     (G+'papers/relay-2026-12-26/README.md','R192–R236 · Assumptions and results'),
                     (G+'papers/relay-2026-12-26/CORRECTIONS.md','R236 · Normalization correction'),
                     (G+'papers/relay-2026-12-26/Inside-R204/Data.md','R204 · Published data analysis'),
                     (G+'papers/relay-2026-12-25/R188-R191.md','R188–R191 · Results and limits'),
                     (G+'papers/relay-2026-12-25/R190.md','R189 · Why the energy limit also excludes the target'),
                     (G+'papers/relay-2026-12-25/Inside-R191/Calibration.md','R191 · Counterexamples to weaker assumptions')])
        body+=f'<p>The register covers {len(claims)} selected claims. Its scope is smaller than the proof libraries. Some proofs are on paper, some are checked only in part and some have complete formal statements. A failed extension keeps its original verdict.</p><br>'
        body+=links([(G+'docs/claims.md','Full ledger'),(G+'registry/claims.json','JSON records'),('claims.html?kind=F','Failures'),('claims.html?q=2026-12-18-records','18 December tests'),(G+'papers/inside-2026-12-20/CORRECTION.md','Area rule and phases'),(G+'papers/records-2026-12-20/FINDINGS.md','19–20 December findings'),('labs.html','Experiments')])
        items=claims
        source='docs/claims.md'
        hint='Try gravity, clock or a claim ID'
    options=''.join(f'<option value="{k}">{E(v)} ({sum(1 for it in items if it["library" if lean else "mark"]==k):,})</option>' for k,v in labels.items())
    data=json.dumps(dict(type=mode,items=items,labels=labels),ensure_ascii=False,separators=(',',':')).replace('<','\\u003c')
    body+=f'''<div class="tools"><label>Search<input id="q" type="search" placeholder="{hint}"></label>
<label>{'Library' if lean else 'Status'}<select id="kind"><option value="">All {'libraries' if lean else 'statuses'}</option>{options}</select></label>
<button id="reset" type="button">Clear</button></div>
<noscript>Interactive search requires JavaScript. {a(G+source,'Read the full index on GitHub')}.</noscript>
<div id="summary" role="status" tabindex="-1" class="summary"></div><div id="results" class="results"></div>
<div class="pages" id="pager" hidden><button type="button" id="prev">← Previous</button><button type="button" id="next">Next →</button></div>
<script type="application/json" id="records">{data}</script>'''
    if lean:
        def library(lib):
            files=[x for x in proof['files'] if x['library']==lib['id']]
            srcs=''.join('<li>'+a(G+x['path'],x['module'])+' · '+E(x['role'])+'</li>' for x in files)
            return f'<details><summary>{E(lib["title"])} · {len(files)} files</summary><p>{E(lib["scope"])}</p><ul>{srcs}</ul></details>'
        body+=block('Every source file',''.join(library(x) for x in proof['libraries']))
    return shell(mode,title,desc,body,True)

def return_reading():
    recent=row('2 January · Can the observer afford a clock?', 'R554–R570 track what an observer can write, transport and read. In the last construction one sample supplies room for two records and a timing index under specified controls. Returns alone leave a choice of programs open.', [('records570.html','Compare the scales'),(G+d.CAPACITY+'R554-R570.md','All 17 studies'),(G+'proofs/relay554.md','Lean coverage'),(G+d.CAPACITY+'CHECKS.md','Reproduce')])
    recent+=row('1 January · What survives when a label is erased?', 'R546–R553 ask which ordinary comparisons can recover a single finite complex matrix description. In R553 the accepted reading forgets the labels while the rejected reading measures a difference. Lean checks the equivalence under the stated assumptions. The physical realization remains open.', [
        ('records553.html','R546–R553 in order'),
        ('index.html#swap','R553 · Swap two tokens'),
        (RECORDS553+'R546-R553.md','Read the studies'),
        (G+'proofs/relay546.md','Lean proof guide'),
        (RECORDS553+'CHECKS.md','What was checked'),
        (G+d.FLAG_STUDIES,'R546–R553 · File index')])
    recent+=row('1 January · Which futures have the records already decided?', 'R501–R545 ask what a finite observer can compare, preserve and predict. In the final study, two devices can agree with every earlier failure rate and still disagree at the next step. Additional comparisons can settle that step.', [
        ('records545.html','R501–R545 in order'),
        ('records545/R545.html','R545 · Try the next step'),
        (RECORDS545+'Draft-R545/Paths.md','R545 · Comparison histories'),
        (RECORDS545+'Draft-R545/Interval.md','R545 · Exact interval'),
        (RECORDS545+'Draft-R545/Validation.md','R545 · Proposed test'),
        (RECORDS545+'CHECKS.md','What was checked'),
        (G+d.PATH_STUDIES,'R501–R545 · File index')])
    recent+=row('31 December · After the guess', 'R452–R500 follow what a finite apparatus can keep and reuse. In the four-site model, even partial feedback about a past sign can sustain a later advantage with one retained qubit.', [
        ('records500.html','R452–R500 in order'),
        (RECORDS500+'Draft-R500/Feedback.md','R500 · Scaling law'),
        (RECORDS500+'Draft-R495/Labels.md','R495 · Correct answers'),
        (RECORDS500+'Draft-R494/Turns.md','R494 · Answers hidden'),
        (RECORDS500+'Draft-R486/Paths.md','R486 · From paths to projections'),
        (G+STUDY_FILES,'R412–R500 · File index')])
    return recent+row('Finite rescue windows in NRF2-active cancer', 'Advances in Redox Research accepted the article on 29 December 2026. The prediction about recovery in cells awaits testing.', [('rescue-window.html','Read the illustrated article'),(G+'docs/finite-rescue-windows.md','The model and its limits'),(G+'formal/RescueWindow.lean#L269','Three rates in Lean')])+row('30 December · What must a record keep?', 'R412–R451 follow a measurement from the evidence for a shared law to the physical apparatus and the memory available to its examiner. R450 asks who pays for a signal. R451 asks when a second observer can read it.', [
        ('records.html#records412','Browse 40 studies'),
        (RECORDS412+'Where-we-stand-R451.md','Overview through R451'),
        ('records/Draft-R444/index.html','Set the memory budget'),
        ('records/Draft-R442/index.html','Choose when to stop'),
        ('records/Draft-R439/index.html','Change the observer'),
        (G+'proofs/relay412.md','Lean coverage')])+row('30 December · How far can a finite test go?', 'R363–R411 study what an observer can establish from a limited number of visits. The computing branch tests what information software must keep.', [
        (RECORDS363+'README.md','Read the collection'),
        (RECORDS363+'Draft-R411/README.md','The traveller limit'),
        (G+'branches/computing/README.md','Computing'),
        ('records.html#records363','Browse 49 studies'),
        (G+'proofs/relay363.md','Lean coverage')])+row('29 December · Who supplies the question?', 'R334–R360 follow a signal into the clock and memory of a physical observer. The R361 and R362 review drafts propose tests of what the apparatus knew before the questions arrived.', [
        (G+'docs/relay334/README.md','Reading guide'),
        (RECORDS334+'R334-R362.md','Read the argument'),
        ('records/Inside-R357/index.html','Check a clock'),
        ('records/Inside-R360/index.html','Change the timing'),
        ('records/Draft-R362/index.html','Compare two notebooks'),
        ('records.html#records334',f'All {len(records334.ENTRIES)} studies'),
        (G+'proofs/relay334.md','Lean coverage')])+row('28 December · What can two records reveal together?', 'R327–R333 ask how to test whether a memory used its source, distinguish clocks that agree at every tick and compare the maps made by two observers.', [
        (G+'docs/programme-overview.md','Programme overview'),
        (RECORDS327+'R327-R333.md','Read the argument'),
        (RECORDS327+'R328.md','Did the reader use the source?'),
        ('records/Inside-R329/index.html','Look between ticks'),
        ('records/Inside-R333/index.html','Compare two triangles'),
        ('records.html#records327',f'All {len(records327.ENTRIES)} studies'),
        (G+'proofs/relay327.md','Lean coverage')])+row('28 December · What does a record cost?', 'R309–R326 follow a signal into the apparatus that stores it. A finite model separates the number of possible messages from their energy. A separate study checks two published tables against an exact relation.', [
        (G+'docs/programme-overview.md','Programme overview'),
        (RECORDS309+'R309-R326.md','Read the argument'),
        (RECORDS309+'R325.md','R325 · A count and an energy'),
        (RECORDS309+'R326.md','R326 · Check the data'),
        ('records.html#records309','All 18 studies'),
        (G+'proofs/relay309.md','Lean coverage')])+row('28 December · What can the reader recover?', 'R252–R308 connect clocks, signals and memory. Read the overview, then try the detector at a common deadline.', [
        (G+'docs/programme-overview.md','The whole programme'),
        (G+'papers/relay-2026-12-28/README.md','All 57 studies'),
        ('records/Inside-R308/index.html','Try the schedules'),
        (G+'proofs/relay252.md','Lean coverage')])+row('27 December · How much can an observer resolve?', 'R237–R251 follow a signal from one measuring device to another, then ask what a quiet detector or a shared ground state can hide.',[
        (G+'papers/relay-2026-12-27/README.md','All 15 studies'),
        ('records/Inside-R245/Detector.pdf','Finite light-cone test · PDF'),
        ('records/Inside-R250/index.html','Try a return'),
        ('records/Inside-R251/index.html','Compare the rings'),
        (G+'proofs/relay237.md','Lean coverage')])+row('26 December · When the detector gravitates', 'R192–R236 follow moving clocks, collisions and material records to a test of gravity. R236 asks how much action a detector needs to keep one bit when it also changes the wave.', [
        ('records.html#waves','Browse 45 studies'),
        (G+'papers/relay-2026-12-26/README.md','Source edition'),
        ('records/Inside-R236/index.html','Try the detector'),
        (G+'papers/relay-2026-12-26/CORRECTIONS.md','R236 correction'),
        (G+'proofs/relay192.md','Lean coverage')])+row('26 December · When a clock restarts', 'R190 reconstructs a clock from two views. R191 asks when restarting it forces unitary motion, then tests which predictions depend on a shared preparation.', [
        (G+'papers/relay-2026-12-25/R188-R191.md','R188–R191 in order'),
        ('records/Inside-R190/index.html','R190 · Reverse the order'),
        ('records/Inside-R191/index.html','R191 · Compare clocks'),
        (G+'papers/relay-2026-12-25/Inside-R191/Main.md','Finite theorem'),
        (G+'papers/relay-2026-12-25/Inside-R191/Checks.md','Formal scope')])+row('26 December · What a copy can teach us', 'A wave passes both R187 decisions. R188 tries fresh probes. R189 bounds copies under an energy cap. R190 shows that enforcing the cap excludes the target too.', [
        ('records/Inside-R188/index.html','R188 · Two probes'),
        ('records/Inside-R189/index.html','R189 · Copy a clock'),
        (G+'papers/relay-2026-12-25/R190.md','Read the correction'),
        (G+'papers/relay-2026-12-25/Inside-R190/Work.md','Battery test')])+row('26 December · When the clock belongs to the experiment', 'Give the device control of its own timing. Change how its energy enters a model of expansion and test the record that survives.', [
        (G+'papers/relay-2026-12-25/R182-R187.md','R182–R187 in order'),
        ('records/Inside-R187/index.html','Try R187'),
        ('records/Inside-R184/index.html','Try a self-timed device'),
        (G+'papers/relay-2026-12-25/Inside-R187/Budget.md','The timing failure'),
        (G+'proofs/relay141.md','Lean coverage')])+row('25 December · What every pair can miss', 'A third clock can distinguish two laws that agree at every pair. Test the sign around a loop, recover travel times and locate a hidden direction.', [
        (G+'papers/relay-2026-12-25/R176-R181.md','R176–R181 in order'),
        ('records/Inside-R181/index.html','Try R181'),
        ('records/Inside-R180/index.html','Try R180'),
        (G+'papers/relay-2026-12-25/Inside-R181/Signs.md','Why six sites suffice'),
        (G+'proofs/relay141.md','Lean coverage')])+row('25 December · From a record to a running clock', 'Measure time to a record, test the calibration of a moving box and ask which gravitational laws can support one clock rule on many preparations.', [
        (G+'papers/relay-2026-12-25/R165-R175.md','R165–R175 in order'),
        ('records/Inside-R175/index.html','R175 · A hidden current'),
        (G+'papers/relay-2026-12-25/Inside-R175/Balance.md','Independent calibration'),
        (G+'proofs/relay141.md','Lean coverage')])+row('25 December · Which interactions are hidden?', 'Compare identical energy spectra, reverse three pulses and find independently moving groups in a calibrated spin model.', [
        ('records/Inside-R163/index.html','R163 · Four clock ticks'),
        (G+'papers/relay-2026-12-25/Inside-R164/README.md','R164 · Three pulses'),
        (G+'papers/relay-2026-12-25/Inside-R164/Profiles.md','Two control profiles'),
        (G+'papers/relay-2026-12-25/Inside-R162/README.md','R162 · Two copies')])+row('25 December · One return detector', 'Which readings can test a law across all reachable states? A separate IDA proposal asks whether the absence of a reminder can change what a break feels like.', [
        ('records/Inside-R161/index.html','R161 · Find the hidden state'),
        (G+'papers/relay-2026-12-25/Inside-R161/README.md','Test the law'),
        (G+'papers/relay-2026-12-25/Inside-R161/Short.md','Three preparation steps'),
        ('records/Inside-R160/index.html','R160 · Vary the delay'),
        (G+'papers/relay-2026-12-25/Inside-R160/NoTag.md','Remove the idle reference'),
        ('ida-silence.html','IDA · When silence is a message'),
        (G+'apps/ida-lab/Frozen/README.md','IDA · Sampling uncertainty')])

def patch_reading():
    return row('25 December · Two short waves', 'Which law can a local instrument test? Explore three levels, two short waves and a published momentum scan. In a separate IDA study, weigh the cost of an extra signal.', [
        ('records/Inside-R159/index.html','R159 · Try the waves'),
        (G+'papers/relay-2026-12-25/Inside-R159/Width.md','Geometry from gaps'),
        (G+'papers/relay-2026-12-25/Inside-R159/Evidence.md','A published figure'),
        ('records/Inside-R158/index.html','R158 · Compare two fits'),
        (G+'proofs/relay141.md','Lean coverage'),
        ('ida-invitation.html','IDA · Try the comparison'),
        (G+'apps/ida-lab/Invitation/README.md','IDA · The proposed experiment')])

def detector_reading():
    return row('25 December · A moving detector', 'What does the timing of a signal tell us that its average hides? A separate IDA study asks how much a prompted report can reveal about a quiet pause.', [
        ('records/Inside-R157/index.html','R157 · Compare motion laws'),
        (G+'papers/relay-2026-12-25/Inside-R157/Motion.md','Three energy levels'),
        ('records/Inside-R156/index.html','R156 · The third turn'),
        (G+'proofs/relay141.md','Lean coverage'),
        ('ida-pause.html','IDA · Try four routes'),
        (G+'apps/ida-lab/Pause/README.md','IDA · Scope and limits')])

def reading():
    body=op('Reading guide','Where to begin','Choose a question, inspect its assumptions and follow it to a proof or an open test. Dated releases retain their own wording.')
    body+=row('R601 · Six histories, three questions', '3 January 2027 · Numerical study. After a reference, up to three adaptive sign comparisons separate six gas histories in a calibrated linear model. Compare two calculations of the shifted response. The nonlinear argument covers the launch. Physical signal errors remain open.', [
        ('signs601.html','Try the comparisons'),(DRAFT601+'README.md','Study guide'),(DRAFT601+'finite.py','Direct calculation'),(DRAFT601+'finite.txt','Response table'),(DRAFT601+'signs.txt','Two comparison schedules'),(DRAFT601+'Parity.md','Harmonic selection'),(DRAFT601+'jets.py','Independent calculation'),(DRAFT601+'jets.txt','Estimated reversals'),(DRAFT601+'Launch.md','Nonlinear launch'),(DRAFT601+'Decision.md','Alternative gain test'),(DRAFT601+'verify.py','Replay script')],id='three-signs')
    body+=row('R600 · A Room for a Record', '3 January 2027 · Draft for review. In a specified expanding material, optimal quantum recovery loss falls inversely with volume when all three dimensions grow. A narrow room has a different limit. The proof requires a projection onto specified modes and a common joint recovery.', [
        ('room600.html','Compare room shapes'),(PAPER600,'Paper (PDF)'),(DRAFT600+'README.md','Reading order'),(DRAFT600+'Room.md','The theorem'),(DRAFT600+'Transverse.md','Oblique waves'),(DRAFT600+'Ratio.md','Distinguishing the gases'),(DRAFT600+'Projection.md','Retained modes'),(DRAFT600+'Coherent.md','Recovery with noncommuting noise'),(DRAFT600+'verify.py','Replay script')],id='room600')
    body+=row('R575–R601 · The reader and its world', 'The 27 studies begin with finite detector records. Later studies introduce gravity, moving matter and a material reader, then ask what that reader can preserve. Use the collection guide for the full order and the proof guide to locate the formal steps.', [
        (GUIDE601,'Collection guide'),(READER601+'Draft-R575/README.md','R575 · Detector memory'),(READER601+'Draft-R580/README.md','R580 · Communication speed'),(READER601+'Draft-R589/README.md','R589 · The reader’s memory'),(READER601+'Draft-R592/README.md','R592 · Inputs for gravity'),(READER601+'Draft-R594/Signal.md','R594 · Moving matter'),(READER601+'Draft-R595/Material.md','R595 · Gravitating reader'),(READER601+'Draft-R599/Infrared.md','R599 · The narrow room'),(PROOF601,'Lean coverage'),(G+d.READER_STUDIES,'Study files and checks')],id='reader601')
    body+=row('R574 · Five ticks', '2 January 2027 · Draft for review. At weak coherence a three-state reversible chain can reproduce every four-tick word of a monitored quantum system. Exact five-tick probabilities exclude all finite passive reversible Markov models under the specified preparation. A known stationary click rate shortens the test. The proposed circuits have simulation checks only. Lean checks 22 supporting results across the return studies.', [
        (PAPER574,'Paper (PDF)'),(PLAIN574,'In plain language'),(GUIDE574,'Study guide'),(DRAFT574+'README.md','Technical guide'),(DRAFT574+'Monitor.md','Detector proof'),(DRAFT574+'Sharp.md','Sharp distance'),(DRAFT574+'Memory.md','Long records'),(DRAFT574+'Run.md','Sampling plan'),
        (CIRCUITS574,'OpenQASM circuits'),(DRAFT574+'circuits/qverify.txt','Simulation checks'),(DRAFT574+'monitor.py','Count scorer'),(DRAFT574+'Returns.md','One return point'),(DRAFT574+'Stopping.md','Finite trials'),(DRAFT574+'LocalTime.md','Occupation times'),(DRAFT574+'Shape.md','Geometric assumptions'),(DRAFT574+'Mesh.md','Simulated meshes'),(DRAFT574+'Quantum.md','Random time direction'),
        (G+'proofs/relay574.md','Lean coverage'),(DRAFT574+'Returns.lean','Lean source'),(DRAFT574+'Returns-log.txt','Lean log'),(DRAFT574+'verify.py','Replay script'),(G+d.RETURNS+'R574-replay.txt','Replay results'),
        (REVIEW574,'R573–R574 review files (ZIP)'),(REVIEW574+'.sha256','SHA-256')],id='five-ticks')
    body+=row('R573 · Four bits and a ruler', '2 January 2027 · Draft for review. Four binary comparisons test a scaling exponent in a matched network model. The dimension reading requires geometric and calibration assumptions. A separate inverse problem asks how much of a periodic metric the records determine. Lean checks 43 supporting results.', [
        (PAPER573,'Paper (PDF)'),(PLAIN573,'In plain language'),(DRAFT573+'README.md','Technical guide'),(DRAFT573+'Four.md','Four comparisons'),(DRAFT573+'Floor.md','Common noise'),(DRAFT573+'Gate.md','Bounded sources'),(DRAFT573+'Metric.md','Metric recovery'),(DRAFT573+'Stability.md','Error bounds'),(DRAFT573+'Topology.md','Missing labels'),
        (G+'proofs/relay574.md','Lean coverage'),(DRAFT573+'Odds.lean','Lean source'),(DRAFT573+'Odds-log.txt','Lean log'),(DRAFT573+'verify.py','Replay script'),(G+d.RETURNS+'R573-replay.txt','Replay results'),
        (REVIEW573,'R573 review files (ZIP)'),(REVIEW573+'.sha256','SHA-256')],id='four-bits')
    body+=row('R572 · One scale per vertex', '2 January 2027 · Draft for review. Which changes in a mesh raise the Regge action to second order? The proposed theorem counts the positive, negative and zero directions for flat periodic meshes in three and four dimensions, with a strict Delaunay condition in four. A separate calculation asks what a measurement of relative scales would reveal under an extra integration rule. Lean checks 17 supporting results. The geometric proof awaits independent review.', [
        (PAPER572,'Five-page paper (PDF)'),(PLAIN572,'In plain language'),(GUIDE572,'Study guide'),(DRAFT572+'README.md','Technical guide'),(DRAFT572+'Global.md','Index theorem'),(DRAFT572+'Conformal.md','Relative scales'),
        (DRAFT572+'Three.md','Three dimensions'),(DRAFT572+'Four.md','Four dimensions'),(DRAFT572+'Grid.md','Exact checks'),(DRAFT572+'Contour.md','Conditional prediction'),
        (G+'proofs/relay572.md','Lean coverage'),(DRAFT572+'Index.lean','Lean source'),(DRAFT572+'Index-log.txt','Lean log'),(DRAFT572+'verify.py','Replay script'),
        (REVIEW572,'Review files (ZIP)'),(REVIEW572+'.sha256','SHA-256')],id='one-scale')
    body+=row('R571 · The Missing Record', '2 January 2027 · Draft for review. Which readings came from the same experiment? In two finite models, keeping that link can reveal a spin convention or an interaction. The tests require calibrated measurements. Lean checks selected identities.', [
        (PAPER571,'Five-page paper (PDF)'),(G+MARKS571+'README.md','Study guide'),(G+DRAFT571+'Handed.md','Route and count'),(G+DRAFT571+'Dressing.md','Paired pulses'),(G+DRAFT571+'Mark.lean','Lean source'),(REVIEW571,'Review files (ZIP)')],id='missing-record')
    body+=row('The founding theorem', 'One exchange rule is equivalent to a finite matrix description of round trips. The formal theorem specifies the assumptions. Additional physics enters later.', [
        ('index.html#first-result','Short version'),('read/guide-for-reviewers/index.html','Reviewer guide'),
        (G+O+'formal/InsideKernel/Law.lean#L257','Lean theorem'),(G+'docs/assumptions.md','Premises'),
        (G+'docs/programme-overview.md','Programme overview')])
    body+=return_reading()
    body+=patch_reading()
    body+=detector_reading()
    body+=row('25 December · The nineteenth reading', 'Can finite spectra test a common law of motion?', [('records/Inside-R155/index.html','Try R155'), (G+'papers/relay-2026-12-25/README.md','R141–R191'), (G+'proofs/relay141.md','Proofs'), ('ida-asking.html','IDA · Asking')])
    body+=row('25 December · Two speeds and a fading wave', 'When does a successful transmission establish a common speed?', [(G+'papers/relay-2026-12-25/R145.md','R145 · Clock'),(G+'papers/relay-2026-12-25/R146.md','R146 · Stability'),(G+'papers/relay-2026-12-25/R147.md','R147 · Decay'),('records/Inside-R147/index.html','Try the experiment'),(G+'apps/ida-lab/Coordination/README.md','IDA · Memory'),(G+'apps/ida-lab/TimingReplay/README.md','IDA · Timing')])
    body+=row('25 December · A spin echo and an IDA puzzle', 'Two independent studies ask what must travel and what must be retained.', [('records/Inside-R144/index.html','Try R144'),(G+'papers/relay-2026-12-25/R144.md','Guide and archive'),('ida-code.html','IDA puzzle'),(G+'apps/ida-lab/ReturnCode/README.md','Protocol')])
    body+=row('25 December · Earliest return', 'R143 bounds the time needed for local evidence and constructs a receiver that approaches the limit.', [('records/Inside-R143/index.html','Try R143'),(G+'papers/relay-2026-12-25/R143.md','Guide and archive'),(G+'proofs/relay141.md','Lean'),(G+'papers/relay-2026-12-25/Inside-R143/Checks.md','Checks')])
    body+=row('25 December · What does a reader change?', 'R142 brings the comparison inside an autonomous apparatus and tests from one site whether different journeys leave different internal states.', [('records/Inside-R142/index.html','Try R142'),(G+'papers/relay-2026-12-25/R142.md','Guide and archive'),(G+'proofs/relay141.md','Lean'),(G+'papers/relay-2026-12-25/Inside-R142/Checks.md','Checks')])
    body+=row('25 December · Two readers at different times','R141 tests whether a pair of visible marks still preserves the sign. IDA separately compares two kinds of return cue.',[('records/Inside-R141/index.html','Try R141'),(G+'papers/relay-2026-12-25/R141.md','Guide and archive'),(G+'proofs/relay141.md','Lean'),('ida-lab.html#next-cue','IDA results')])
    body+=row('25 December · When the answer disappears',signal.SPAN+' follow a calibrated signal into an apparatus. The last study tests whether two counters can recover a sign once the source is out of reach.',[('records.html#signal','13 studies'),('records/Inside-R140/index.html','Try R140'),(signal.READ_URL+'README.md','Guide'),(G+'proofs/signal.md','Lean statements'),(signal.URL+'CHECKS.md','Checks'),(signal.DOWNLOAD,'Collection ZIP')])
    body+=row('25 December · When does a measurement become a record?', saved.SPAN+' follow a signal from the reader to a stored decision and back. A late record and a memory of the first event require different tests. The models assume calibrated controls and quantum dynamics.', [('records.html#holding','11 studies'),('records/Inside-R127/index.html','Try R127'),(saved.READ_URL+'README.md','Reading order'),(G+'proofs/holding.md','Lean statements'),(saved.URL+'CHECKS.md','Check the results'),(saved.DOWNLOAD,'Collection ZIP')])
    body+=row('24 December · Which laws can an observer distinguish?', obs.SPAN+' follow the clock into the apparatus. Two matter laws agree on every planar history in R111. R112 tests a transverse wave and accounts for its gravitational effect.', [('records.html#observation',f'{len(obs.ENTRIES)} studies'),('records/Inside-R112/index.html','Try R112'),(obs.READ_URL+'README.md','Reading order'),(G+'proofs/observation.md','Lean proofs'),(obs.URL+'CHECKS.md','Check the results'),(obs.DOWNLOAD,'Collection ZIP')])
    body+=row('24 December · Can a record select a law of motion?', 'R78–R101 follow the reader through measurement, timekeeping and interference. R101 derives a Dirac law under explicit assumptions, models a seven-step quantum reader in three cosmologies and reconstructs parity contacts from archived Sycamore measurements.', [('records.html#return','24 studies'),('records/R101/Explore/index.html','Explore R101'),(G+'papers/return-2026-12-24/README.md','Reading order'),(G+'proofs/return.md','Proof guide'),(G+'papers/return-2026-12-24/CHECKS.md','Reproduction')])
    body+=row('24 December · What can an observer measure from inside?', 'R41–R77 follow memory, motion, curvature and interacting clocks to a failed feedback rule and a test that separates probe strength from phase gain.', [('records.html#measure','37 studies'),('records/R77/Demo/index.html','Change the control'),(G+'papers/measure-2026-12-24/README.md','Reading order'),(G+'papers/measure-2026-12-24/CHECKS.md','Reproduction')])
    body+=row('23 December · Can two local clocks share one law?', 'R37–R40 study reset, privacy, the motion selected by a record and the cost of sharing a qubit.', [('records.html#motion','Four studies'),('records/Inside-SharedMotion/index.html','Change the time'),(G+'papers/motion-2026-12-23/README.md','Reproduction')])
    body+=row('23 December · What must a reader give back?', 'R23–R36 follow repeated contact, memory, clocks and protected records to a double reversal in the ranking of two clock designs.', [('records.html#renewal','14 studies'),('records/Inside-Meter/index.html','Try the comparison'),(G+'papers/renewal-2026-12-23/README.md','Reproduction')])
    body+=row('23 December · A record without an outside clock', 'R21 shows why equal populations can hide different futures. R22 builds the clock, interaction and readout into one finite quantum system. It separates how large the memory is from how much must begin blank.', [('records/Inside-Absorption/Internal-record.pdf','Paper'),('records/Inside-Absorption/index.html','Test the clock'),('records.html#hand','R21–R22'),(G+'papers/memory-2026-12-23/Inside-Absorption/Checks.md','Reproduction')])
    body+=row('23 December · One reading, three futures', 'R19 compares two models of a memory using random timers. R20 asks where the reference probabilities can come from and when a second observation reveals hidden differences.', [('records/Inside-Delay/index.html','Try the groups'),('records.html#contact','Read R19–R20'),(G+'papers/memory-2026-12-23/Inside-Delay/Room.md','Finite bound'),(G+'papers/memory-2026-12-23/Inside-Delay/Checks.md','Reproduction')])
    body+=row('23 December · The memory is part of the experiment', 'R16 bounds forecasts in a thermal laboratory. R17 tests a relation between probabilities and energy. R18 asks what changes when the memory has to pay its own energy cost.', [('records/Inside-Store/index.html','Reverse the bit'),('records.html#memory','Read R16–R18'),('records/Inside-Pace/Invisible-swap.pdf','Clock paper'),(G+'papers/memory-2026-12-23/README.md','Reproduction')])
    body+=row('22 December · Can a memory tell what wrote it?', 'A sharp bound separates interaction models at one third of a tick. Two other worlds can remain indistinguishable through every local history.', [('records/Window/index.html','Try R15'),('records/Window/Which-law.pdf','Paper'),(G+'papers/window-2026-12-22/Checks.md','Proofs and checks')])
    body+=row('22 December · Testing a proposed interaction', 'Two equilibrium records agree on every smaller group of bits. One timed intervention can reveal the difference.', [('records.html#witness','Run the model'),(G+'papers/witness-2026-12-22/README.md','Paper and proofs')])
    body+=row('22 December · What can a record reveal?', 'Three machines agree at every complete tick. Look halfway between ticks to see which interactions are possible. The collection links the 52 chapters to 13 later studies and the companion calculations.',[('records.html','Browse the new work'),('records/Inside-Relay/Clock-writes.pdf','Clock and memory · PDF'),('records.html#find','Find a paper or proof'),(G+'papers/records-2026-12-22/CHECKS.md','Checks and limits')],id='records')
    body+=row('Start here','What two observers can learn from identical returns. A short introduction followed by the assumptions behind the research.',[(G+'docs/reading-order.md','Ordered guide to results and limits'),('intro.pdf','Three pages · PDF'),(G+'docs/assumptions.md','Assumptions and limits'),(G+'papers/clock-control-2026-12-20/What-an-Energy-Record-Misses.pdf','The clock and pressure tests · PDF')],number='01')
    body+=row('21 December · Who checks the observer?', 'Try the decision problem. Then follow a local signal through an apparatus with its own clocks. The papers separate the mathematical models from interpretations about humans.',[('observer.html','Interactive guide'),(G+'papers/clock-control-2026-12-20/A-Note-for-Tomorrow.pdf','A note for tomorrow · PDF'),(G+'papers/clock-control-2026-12-20/One-Reference-Many-Readers.pdf','One reference, many readers · PDF'),(G+'papers/clock-control-2026-12-20/When-the-Clocks-Cross.pdf','When the clocks cross · PDF')])
    body+=row('From inside','The current map of the programme. The 18 December editorial revisions qualify statements in the 17 December papers. Read motion and gravity as separate conditional results.',[(G+F+'THE_FOREST.md','The current map'),(G+F+'CORRECTIONS.md','Corrections'),(G+F+'WHAT_IS_LEFT.md','Open questions')],number='02')
    body+=row('The One Law','The original reconstruction argument. Start with the guide for reviewers, then read the formal premises beside the paper. Its original title expresses the ambition of the work.',[('read/guide-for-reviewers/index.html','Reviewer guide'),('read/the-one-law/index.html','Main paper'),('read/index.html','All papers in this edition'),(G+'papers/inside-2026-12-20/CORRECTION.md','20 December correction to the area rule')],number='03')
    body+=row('Which part of the past should we keep?','18 December 2026 · Experimental supplement. A circuit schedule predicts variation on a selected qubit. A second current reading helps at some times and hurts at others. Follow the evidence and the tests that could overturn it.',[(G+'experiments/2026-12-18-records/README.md','Study index'),(G+'experiments/2026-12-18-records/morning/README.md','Observer Lab'),(G+'experiments/2026-12-18-records/one-bit/README.md','Controller study'),(G+'experiments/2026-12-18-records/Qubit_81_Witness_Audit.pdf','Qubit paper · PDF'),(G+'experiments/2026-12-18-records/biofinal/README.md','Biology'),(G+'experiments/2026-12-18-records/TESTS.md','Two tests')],number='04')
    body+=row('Which measurement makes the difference?', '19–20 December 2026 · The 21-paper guide connects three starting documents with five follow-ups and thirteen mathematical drafts. Read the failed one-bit comparison, the seven-spectrum test and the additional physical assumptions behind the gravity argument.',[(G+'papers/records-2026-12-20/README.md','All 21 papers'),(G+'experiments/2026-12-19-measurements/README.md','Measurement studies'),(G+'papers/records-2026-12-20/13-seven/source/paper.pdf','Seven measurements · PDF'),(G+'papers/records-2026-12-20/FINDINGS.md','Findings and limits'),(G+'papers/records-2026-12-20/PROOFS.md','Lean statements')],id='measurements',number='05')
    body+=row('Which records can an observer use?', '20 December 2026 · Eighteen working papers follow records from forecasts and memory to motion, collisions and energy. The final paper asks how much a boundary circuit can save before a deadline. In a follow-up, two preparations on a finite path have the same expected energy at every site and tick but different boundary entropies.',[(G+'papers/inside-2026-12-20/README.md','All 18 papers · 161 pages'),(G+'papers/inside-2026-12-20/18-boundary/The-Cost-of-a-Boundary.pdf','The Cost of a Boundary · PDF'),(G+'papers/inside-2026-12-20/RESEARCH.md','Research map'),(G+'papers/inside-2026-12-20/CORRECTION.md','Area correction'),(G+'papers/inside-2026-12-20/PROOFS.md','Separate Lean guide'),(G+'papers/clock-control-2026-12-20/README.md','Two-site clock test'),(G+'papers/clock-control-2026-12-20/BALANCE.md','Three-tick balance test'),(G+'papers/inside-2026-12-20/CHECKS.md','Reproduction')],id='boundary-cost',number='06')
    body+=row('The earlier mathematics','The positive-record construction has a different starting point. Use its own premises to evaluate the geometry and the associated models.',[(G+'papers/library-2026-10-12/papers/capstone.md','Capstone'),(G+'papers/README.md','Supporting papers')],number='07')
    body+=row('Human experience','Six essays explore what people inherit and what they can revise. They offer an interpretation of the finite perspective.',[('perspective.html','A short way in'),('philosophy/book.html','The essays')],number='08')
    body+=block('Citation and authorship','<p>Daniel John Murray · Independent researcher, Melbourne, Australia. Cite the manuscript and edition you use. Submission, distribution and formal checking each describe a different step from peer review.</p><p>'+E(d.MADE)+'</p><br>'+links([(G+'CITATION.cff','Citation data'),(G+'docs/prior-arrivals.md','Earlier work in the field'),('history.html','Editions and status')]))
    return shell('papers','Reading guide','Start with the current premises, then follow the original papers, dated revisions and personal essays.',body)

def history():
    body=op('History and provenance','Earlier work, in context','Past editions keep their dates and original verdicts. Use the reading guide for the current account and this page to trace what changed.')
    body+=row('3 January · Reading a wave', 'R575–R601 bring the observer into a model of the matter it measures. The conditional record theorem and the numerical sign test have separate assumptions.', [('papers.html#three-signs','Reading guide'),(GUIDE601,'Collection'),(PROOF601,'Proof guide')])
    body+=row('2 January · Five ticks', 'A fifth tick can distinguish a quantum detector from the specified class of passive reversible chains. Four exact readings can agree.', [('index.html#five-ticks','Try the fifth tick'),(GUIDE574,'R573–R574'),('papers.html#one-scale','R572'),('papers.html#missing-record','R571')])
    body+=return_reading()
    body+=patch_reading()
    body+=detector_reading()
    body+=row('25 December · The nineteenth reading', 'Can finite spectra test a common law of motion?', [('records/Inside-R155/index.html','Try R155'), (G+'papers/relay-2026-12-25/README.md','R141–R191'), (G+'proofs/relay141.md','Proofs'), ('ida-asking.html','IDA · Asking')])
    body+=row('25 December · Two speeds and a fading wave', 'When does a successful transmission establish a common speed?', [(G+'papers/relay-2026-12-25/R145.md','R145 · Clock'),(G+'papers/relay-2026-12-25/R146.md','R146 · Stability'),(G+'papers/relay-2026-12-25/R147.md','R147 · Decay'),('records/Inside-R147/index.html','Try the experiment'),(G+'apps/ida-lab/Coordination/README.md','IDA · Memory'),(G+'apps/ida-lab/TimingReplay/README.md','IDA · Timing')])
    body+=row('25 December · A spin echo and an IDA puzzle', 'Two independent studies ask what must travel and what must be retained.', [('records/Inside-R144/index.html','Try R144'),(G+'papers/relay-2026-12-25/R144.md','Guide and archive'),('ida-code.html','IDA puzzle'),(G+'apps/ida-lab/ReturnCode/README.md','Protocol')])
    body+=row('25 December · Earliest return', 'R143 bounds the time needed for local evidence and constructs a receiver that approaches the limit.', [('records/Inside-R143/index.html','Try R143'),(G+'papers/relay-2026-12-25/R143.md','Guide and archive'),(G+'proofs/relay141.md','Lean'),(G+'papers/relay-2026-12-25/Inside-R143/Checks.md','Checks')])
    body+=row('25 December · What does a reader change?', 'R142 brings the comparison inside an autonomous apparatus and tests from one site whether different journeys leave different internal states.', [('records/Inside-R142/index.html','Try R142'),(G+'papers/relay-2026-12-25/R142.md','Guide and archive'),(G+'proofs/relay141.md','Lean'),(G+'papers/relay-2026-12-25/Inside-R142/Checks.md','Checks')])
    body+=row('25 December · Two readers at different times','R141 tests whether a pair of visible marks still preserves the sign. IDA separately compares two kinds of return cue.',[('records/Inside-R141/index.html','Try R141'),(G+'papers/relay-2026-12-25/R141.md','Guide and archive'),(G+'proofs/relay141.md','Lean'),('ida-lab.html#next-cue','IDA results')])
    body+=row('25 December · When the answer disappears',signal.SPAN+' follow a calibrated signal into an apparatus. The last study tests whether two counters can recover a sign once the source is out of reach.',[('records.html#signal','13 studies'),('records/Inside-R140/index.html','Try R140'),(signal.READ_URL+'README.md','Guide'),(G+'proofs/signal.md','Lean statements'),(signal.URL+'CHECKS.md','Checks'),(signal.DOWNLOAD,'Collection ZIP')])
    body+=row('25 December 2026 · What the reader retains','R117–R127 compare the physical costs of acquiring, storing and reading a result. The stationary and first-event studies test different requirements.',[('records.html#holding','Studies and demonstrations'),(G+'proofs/holding.md','Checked steps'),('ida-lab.html','IDA · Recoverability Lab')])
    body+=row('23–24 December 2026 · Motion and measurement','From a record that must travel to an apparatus whose gravity enters the calculation. The later studies test how much the experiment can tell us about the interaction.',[('records.html#renewal','R23–R36'),('records.html#motion','R37–R40'),('records.html#measure','R41–R77'),('records.html#return','R78–R101'),('records.html#observation','R102–R116')])
    body+=row('20 December 2026 · Boundary and memory','A separate collection of 18 papers examines which records an observer can use. A phase counterexample shows that local weights alone cannot determine entanglement.',[(G+'papers/inside-2026-12-20/README.md','Reading order'),(G+'papers/inside-2026-12-20/CORRECTION.md','Area correction'),(G+'papers/inside-2026-12-20/RESEARCH.md','Research map')])
    body+=row('20 December 2026','A guide to 21 working papers links the earlier controller study, later archive comparisons and thirteen mathematical models. The register preserves the failed compression test.',[(G+'papers/records-2026-12-20/README.md','Reading order'),(G+'papers/records-2026-12-20/FINDINGS.md','Findings and limits')])
    body+=row('18 December 2026','Presentation update and qualifications to From inside. The original libraries remain at their existing paths. The echo model has a separate proof and an explicit limit.',[(G+F+'CORRECTIONS.md','Dated corrections'),(G+'docs/edition.md','Edition notes'),(d.REPO+'/tree/e88b4347f8107620b2e68c9223461f5ca2646c16','Preceding repository')])
    body+=row('17 December 2026','Original One Law papers, working experiments and subsequent papers on motion and gravity. Read with the dated corrections.',[('read/index.html','Reading edition'),(T+F,'From inside'),(G+O+'patterns/PREDICTIONS.md','Recorded predictions')])
    body+=row('October 2026','Positive records, supporting papers and the dated essays. The twelve manuscripts below have separate distribution records.',[(T+'papers/library-2026-10-12','Source snapshot'),('philosophy/book.html','Essays')])
    body+=row('Earlier records','The September inventory and the earlier composition work use different scope and terminology. Their rows are separate from the current claims register.',[('library.html','September inventory'),('evidence.html','Historical atlas'),(T+'papers/capstone','Composition v2.1')])
    body+=block('Preserved illustrations','<p>These visual essays explain the vocabulary of their own edition. For the precise scope of any result consult the current assumptions and proof index.</p><br>'+links([('pictures/index.html','Eleven illustrations'),('nobody-outside.html','The outside view'),('one-law.html','The law in pictures'),('one-loop.html','One loop'),('what-a-loop-leaves.html','What a loop leaves')]))
    body+=block('October manuscript records','<p>Status as recorded in the publication register, dated 17 December 2026. “Removed” refers to the submission record. The local manuscript is preserved.</p><br>'+''.join('<details><summary>'+E(p['title'])+'</summary><p>SSRN '+p['abstract_id']+' · '+p['submission_status'].lower()+' · '+p['submitted_on']+'</p>'+links([(G+p['source_path'],'Source'),(G+p['pdf_path'],'Preserved PDF')]+([] if p['submission_status']=='REMOVED' else [(p['ssrn_url'],'SSRN record')]))+'</details>' for p in papers))
    return shell('history','History','Dated editions, publication statuses, preserved tests and corrections to The Bounded Observer.',body)

def cuts():
    # Use a single edge list to verify the two drawings.
    xy=[(160,60),(160,106),(48,161),(98,161),(270,161),(222,161),(160,264),(160,217),(72,82),(248,82),(248,240),(72,240),(160,22),(160,300)]
    edges=[(0,1),(2,6),(3,7),(4,5),(8,12),(9,12),(10,13),(11,13)]
    edges+=[(i,j) for j,n in enumerate(((0,1,2,3),(0,1,4,5),(4,5,6,7),(2,3,6,7)),8) for i in n]
    s='<svg xmlns="http://www.w3.org/2000/svg" width="600" height="344" viewBox="0 0 600 344" role="img"><title>Two positions in a single network. Dashed links leave the two-step neighbourhood.</title><rect width="600" height="344" fill="#0c3237"/>'
    for o in [12,13]:
        b={o}
        for _ in range(2):b=b|{v for e in edges if b.intersection(e) for v in e}
        cut=[e for e in edges if len(b.intersection(e))==1]
        assert len(b)==9 and len(cut)==(6 if o==12 else 4)
        s+=f'<g transform="translate({6+(o-12)*300} 5) scale(.90)">'
        for i,j in sorted(edges,key=lambda e:e==(2,6)):
            x,y=xy[i];u,v=xy[j]
            path=f'M{x} {y}'+(' C16 267 98 299 ' if (i,j)==(2,6) else 'L')+f'{u} {v}'
            color='#ff966e' if (i,j) in cut else '#a6dec2' if i in b else '#618282'
            width=4 if (i,j) in cut else 2
            dash='stroke-dasharray="7 4"' if width==4 else ''
            s+=f'<path d="{path}" fill="none" stroke="#0c3237" stroke-width="7"/><path d="{path}" stroke="{color}" fill="none" stroke-width="{width}" {dash}/>'
        for i,(x,y) in enumerate(xy):
            s+=f'<circle cx="{x}" cy="{y}" r="{12 if i==o else 7}" fill="{"#ff966e" if i==o else "#cff9dc" if i in b else "#0c3237"}" stroke="{"#0c3237" if i in b else "#819d99"}" stroke-width="2"/>'
        s+=f'<text x="160" y="354" text-anchor="middle" font-size="22" font-family="Georgia,serif" fill="#fbf8ef">{"AB"[o-12]} · {len(cut)} crossing links</text></g>'
    return s+'</svg>\n'

def build(check=False):
    outputs={'media/cuts.svg':cuts(),'index.html':home(),'observer.html':observer(),'project.html':idea(),'perspective.html':perspective(),
             'labs.html':labs(),'papers.html':reading(),'history.html':history(),'proofs.html':browse('proofs'),'claims.html':browse('claims')}
    outputs['media/r140-record.svg']=signal.chart()
    outputs['media/r127-time.svg']=saved.chart()
    outputs['records.html']=record_pages.portal(shell)
    outputs.update(record_pages.copies())
    for standalone in ('echo.html','ida.html','ida-return.html','ida-lab.html'):
        outputs[standalone]=d.put((S/standalone).read_text(encoding='utf8'),standalone)
    for name in nav.BY_HAND+['pictures/index.html']:
        text=(S/name).read_text(encoding='utf8')
        text=nav.put(text,name,'../' if name.startswith('pictures/') else '')
        outputs[name]=text if '/' in name else d.put(text,name)
    outdated=[]
    for name,text in outputs.items():
        target=S/name
        if isinstance(text, bytes):
            if not target.exists() or target.read_bytes()!=text:
                if check:outdated.append(name)
                else:
                    target.parent.mkdir(parents=True,exist_ok=True)
                    target.write_bytes(text)
        elif not target.exists() or target.read_text(encoding='utf8')!=text:
            if check:outdated.append(name)
            else:
                target.parent.mkdir(parents=True,exist_ok=True)
                target.write_text(text,encoding='utf8',newline='\n')
    if outdated:raise SystemExit('Rebuild site/build_programme.py for '+', '.join(outdated))
    print('Current edition:',len(outputs),'files,',len(public),'public Lean entries,',len(claims),'registered claims.')
