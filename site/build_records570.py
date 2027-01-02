"""Build R570's collective-access example and the R554–R570 reading order."""
import html
import json
import math
import sys
from pathlib import Path

import discovery as d
from navigation import PROGRAMME

HERE = Path(__file__).resolve().parent
TARGET = HERE / "records570.html"
RELAY = "papers/relay-2027-01-02/"
INDEX = "registry/studies-R554-R570.json"
Q_VALUES = (4, 8, 16, 32)
RULES = ("Equal", "√N apart", "N/2 apart")

# Keep these captions about the question each study answers. The linked guide
# distinguishes written arguments, formal checks and numerical examples.
GROUPS = [
    ("Reading and writing one sample", [
        (570, "How much memory can one sample supply?",
         "Two uses have the same growth law under collective access. Running a clock takes more than storage."),
        (569, "Where does the old record go?",
         "A proposed reset moves the previous input into a controller. Its memory and routing have a cost."),
        (568, "What if the reader has a reference?",
         "Access to a matched partner changes joint accuracy while every statistic on the original system stays fixed."),
        (567, "Can one instrument report both answers?",
         "The model links vanishing joint error to how the carriers share the variance."),
        (566, "Which responses share a law?",
         "Three free responses share a long-wave denominator after filtering. Identifying the physical clock remains open."),
    ]),
    ("When a network preserves a difference", [
        (565, "When do the records spread evenly?",
         "Averaging over a layer angle matters. One fixed angle reverses a sign in the test."),
        (564, "How many places survive?",
         "One growth rate that separates three records loses that separation at four."),
        (563, "What can an observer see from inside?",
         "A reader using the network’s own links can detect a change in how three records separate."),
        (562, "When does a message fail?",
         "In one channel family, a qubit, a full classical alphabet and two letters have different deadlines for exact recovery."),
        (561, "How long can a letter travel?",
         "A record can survive repeated round trips and still fail on a forward journey."),
        (560, "Can consistency erase a distinction?",
         "At fixed size, a strong penalty for disagreement eventually makes different returns look alike."),
    ]),
    ("Building a record and checking its meaning", [
        (559, "Can the reader travel with the signal?",
         "Two moving ends compare their bits when they meet. A shared starting state changes the chance of a ready answer."),
        (558, "Can a changing ring report its former size?",
         "A moving marker and one bit distinguish two initial sizes in a specified time window."),
        (557, "Can a clock write a memory?",
         "One model evolves the clock, the measured pair and the memory together."),
        (556, "Can two neighbours measure their world?",
         "Two rings agree on the first 32 energy moments. A timed contact test can tell them apart."),
        (555, "What does pairing alternatives reveal?",
         "Common additions isolate the quadratic part of a score that can also include a background count."),
        (554, "Do separate calibrations predict a joint reading?",
         "One extra disagreement count recovers the missing two-by-two rejection table."),
    ]),
]


def example(q, rule):
    """Four internal components with two repeated means, using exact integers."""
    n = q*q
    gap = (0, q, n//2)[rule]
    high, low = (n+gap)//2, (n-gap)//2
    means = (high, high, low, low)
    factors = [(q + means[i] - means[j])**2 for i in range(4) for j in range(i+1, 4)]
    scale, rem = divmod(math.prod(factors), n**6)
    assert not rem and scale == (1+gap//q)**8
    assert n//4 <= low <= high <= 3*n//4 and high-low == gap
    return dict(n=n, root=q, gap=gap, high=high, low=low, ratio=gap//q,
                scale=f"{scale:,}")


def choices(name, legend, options, default):
    buttons = []
    for value, label in options:
        checked = " checked" if value == default else ""
        buttons.append(
            f'<label><input type="radio" name="{name}" value="{value}"{checked}>'
            f'<span>{html.escape(label)}</span></label>'
        )
    return (f'<fieldset><legend>{legend}</legend><div class="switches">'
            + "".join(buttons) + "</div></fieldset>")


def study_index():
    ids = [i for _, rows in GROUPS for i, _, _ in rows]
    assert ids == list(range(570, 553, -1))
    groups = []
    for heading, rows in GROUPS:
        items = []
        for i, title, body in rows:
            guide = f"{d.PAGE_OF}{RELAY}Draft-R{i}/README.md"
            if i == 559:
                extra, label = f"{d.PAGE_OF}{RELAY}Draft-R559/Mobile.lean", "Lean file"
            else:
                extra, label = f"{d.PAGE_OF}{RELAY}Where-we-stand-R{i}.md", "Overview"
            items.append(
                f'<li id="R{i}"><span class="code">R{i}</span><div>'
                f'<h4><a href="{guide}">{html.escape(title)}</a></h4>'
                f'<p>{html.escape(body)}</p></div>'
                f'<a class="extra" href="{extra}" aria-label="R{i} {label.lower()}">{label} ↗</a></li>'
            )
        groups.append(f"<h3>{heading}</h3><ol>"+"".join(items)+"</ol>")
    return "\n".join(groups)


def nav_link(url, title):
    active = ' aria-current="page"' if url == TARGET.name else ""
    return f'<a href="{html.escape(url, quote=True)}"{active}>{html.escape(title)}</a>'


cases = [[example(q, rule) for rule in range(3)] for q in Q_VALUES]
assert [example(8, i)["scale"] for i in range(3)] == ["1", "256", "390,625"]
initial = cases[1][2]
controls = (
    choices("size", "Orbitals in the sample · N",
            [(i, f"{q*q:,}") for i, q in enumerate(Q_VALUES)], 1)
    + choices("rule", "Gap between the two pairs", list(enumerate(RULES)), 2)
)
bars = "".join(
    f'<div class="component"><b>{name}</b><div class="track">'
    f'<i style="width:{v*100//initial["n"]}%"></i></div><span>{v}</span></div>'
    for name, v in zip("ABCD", [initial["high"]]*2 + [initial["low"]]*2)
)
table = "".join(
    f'<tr><th scope="row">{row[0]["n"]:,}</th>'
    + "".join(f'<td>{entry["scale"]}</td>' for entry in row) + "</tr>"
    for row in cases
)

PAGE = """<!doctype html>
<html lang="en">
<head>
<meta charset="utf-8">
<meta name="viewport" content="width=device-width,initial-scale=1">
<title>R570 · How much can one sample remember? · The Bounded Observer</title>
<meta name="description" content="Change the sample size and the gap between four readings. Explore a counting law for messages and initialized quantum memory, then follow 17 studies from R554 to R570.">
<link rel="icon" href="media/mark.svg" type="image/svg+xml">
<link rel="stylesheet" href="edition.css">
<link rel="related" type="application/json" href="__DATA__" title="Study files and checks for R554–R570">
<style>
.mast .bar{flex-wrap:wrap}
.record{max-width:1020px;padding:clamp(32px,5vw,66px) 0}
.record h1{font-size:clamp(40px,6.3vw,76px);line-height:1.02;letter-spacing:-.045em;margin:.22em 0 .3em;max-width:21ch}
.record h2{font-size:clamp(28px,4vw,42px);margin:1.25em 0 .45em}
.record .intro{font-size:clamp(17px,2vw,21px);line-height:1.5;max-width:67ch}
.record .kicker,.record .code,.record .tag{font:700 12px/1.4 system-ui;letter-spacing:.09em;text-transform:uppercase}
.record .kicker,.record .code{color:var(--green)}
.record .jumps{display:flex;flex-wrap:wrap;gap:8px 24px;margin-top:18px;font-size:15px;font-weight:600}
.record .trial{margin:28px 0 18px;border-radius:16px;overflow:hidden;background:var(--ink);color:var(--paper)}
.trial .board,.trial .readout{display:grid;grid-template-columns:repeat(2,minmax(0,1fr))}
.trial .board>div,.trial .readout>div{padding:clamp(18px,3.3vw,36px)}
.trial .board>div+div{background:#144847}
.trial .tag{display:block;color:#c0e4d6}
.trial .prompt{font-size:15px;line-height:1.45;margin:0 0 20px}
.trial fieldset{padding:0;border:0;min-width:0;margin:0}
.trial fieldset+fieldset{margin-top:17px}
.trial legend{font-size:15px;font-weight:650;padding:0 0 7px}
.trial .switches{display:flex;flex-wrap:wrap;gap:7px}
.trial label{position:relative;cursor:pointer}
.trial input{position:absolute;width:1px;height:1px;min-height:0;margin:0;padding:0;clip-path:inset(50%);border:0;overflow:hidden}
.trial label span{display:block;padding:10px clamp(10px,1.15vw,17px);border:1px solid #a7cdc1;border-radius:24px;line-height:1.4}
.trial input:checked+span{color:#0c3237;background:#a6e7cd;border-color:#a6e7cd;box-shadow:inset 0 0 0 2px var(--ink);font-weight:750}
.trial label:hover span{border-color:#fff}
.trial input:focus-visible+span{outline:3px solid #ffd195;outline-offset:3px}
.trial .component{display:grid;grid-template-columns:1.2em 1fr 3ch;align-items:center;gap:12px;margin:13px 0;font-size:16px;font-variant-numeric:tabular-nums}
.component .track{height:14px;margin:0;border-radius:3px;background:#093033;overflow:hidden}
.component .track i{display:block;height:100%;background:#9ee9cc}
.trial .component:nth-of-type(n+3) i{background:#ffd098}
.component span{text-align:right}
.trial .unit{font-size:14px;color:#dbefe9;line-height:1.35}
.trial .readout{background:#e0eee4;color:var(--ink);align-items:center;font-variant-numeric:tabular-nums}
.trial .readout .tag{color:#28564c}
.trial .readout strong{display:block;font:normal clamp(32px,4.75vw,54px)/1.15 var(--serif);letter-spacing:-.03em;overflow-wrap:anywhere}
.trial .readout p{font-size:16px;line-height:1.45}
.trial .readout p+p{margin-top:.45em}
.trial .formula{font:normal 20px/1.4 var(--serif);letter-spacing:0}
.record .caution{font-size:16px;border-left:3px solid var(--warm);padding-left:16px;max-width:82ch}
.record details{margin-top:20px}
.record details p{margin-top:14px}
.record table{border-collapse:collapse;width:min(100%,610px);font-size:15px;text-align:right;font-variant-numeric:tabular-nums}
.record th,.record td{padding:9px;border-bottom:1px solid var(--line)}
.record caption{text-align:left;font-weight:650;padding:16px 0 4px}
.record th:first-child{text-align:left}
.record .catalog{margin-top:40px;border-top:1px solid var(--line)}
.record .catalog h3{margin:36px 0 16px;font-size:clamp(23px,3vw,30px)}
.record .catalog h4{margin:0;font:normal clamp(20px,2.45vw,24px)/1.2 var(--serif);letter-spacing:-.02em}
.record ol{padding:0;margin:0;list-style:none}
.record li{display:grid;grid-template-columns:52px minmax(0,1fr) auto;gap:16px;padding:18px 0;border-top:1px solid var(--line);align-items:baseline}
.record li:target{background:var(--wash)}
.record li p{font-size:15px;color:var(--sub);line-height:1.45;margin-top:6px;max-width:74ch}
.record .extra{font-size:14px}
.record footer{border-top:1px solid var(--ink);margin-top:28px;padding-top:8px}
@media(max-width:760px){
 .trial .board,.trial .readout{grid-template-columns:1fr}
 .trial .readout>div+div{padding-top:0}
 .trial .component{margin:9px 0}
 .record li{grid-template-columns:42px minmax(0,1fr);gap:10px}
 .record .extra{grid-column:2}
 .record th,.record td{padding:8px 4px;font-size:14px}
}
@media(max-width:440px){
 .mast .bar .links{grid-template-columns:repeat(3,auto)}
 .record .trial label span{padding:10px 8px;font-size:13px}
 .record th,.record td{font-size:12px;padding-inline:2px}
}
@media(forced-colors:active){
 .trial .track{border:1px solid CanvasText}
 .trial .track i{background:CanvasText}
 .trial input:checked+span{outline:2px solid Highlight}
}
@media print{
 .mast,.trial fieldset{display:none}
 .trial,.trial .board>div+div,.trial .readout{background:white!important;color:black!important}
 .trial .tag,.trial .unit{color:black}
 .record li{break-inside:avoid}
}
</style>
</head>
<body>
<a class="skip" href="#main">Skip to the example</a>
<header class="mast"><div class="wrap bar">
<a class="brand" href="index.html"><img src="media/mark.svg" alt="" width="38" height="38">The Bounded Observer</a>
<nav class="links" aria-label="Primary">__NAV__<a class="git" href="__REPO__">GitHub ↗</a></nav>
</div></header>
<main class="wrap record" id="main">
<div class="kicker">R554–R570 · 2 January 2027 · Daniel John Murray</div>
<h1>How much can one sample remember?</h1>
<p class="intro">Imagine sending a message by turning an object. You can turn all its parts together, but you can’t label each part separately. Which differences will stand out enough for the next reader to tell the orientations apart?</p>
<nav class="jumps" aria-label="On this page"><a href="#example">Try the count</a><a href="#meaning">What it means</a><a href="#studies">Explore 17 studies</a></nav>
<section aria-labelledby="example">
<h2 id="example">A sample with four components</h2>
<p>Each orbital is a place where each component can be occupied once. The bars show the expected totals for A, B, C and D across the sample. A and B match, as do C and D. The gap between the pairs is the signal.</p>
<div class="trial">
<div class="board">
<div>
<p class="prompt">Try a larger sample. Does the gap grow faster than the fluctuation scale √N?</p>
<div id="settings" hidden>__CONTROLS__</div>
<noscript><p>This example uses 64 orbitals and a gap of 32. The comparison table below gives every setting without JavaScript.</p></noscript>
</div>
<div aria-hidden="true">
<span class="tag">Mean occupations</span>
__BARS__
<p class="unit" id="unit">Each full bar represents 64 orbitals.</p>
</div>
</div>
<div class="readout" role="status" aria-live="polite" aria-atomic="true">
<div><span class="tag">Comparison scale B</span>
<strong id="scale">390,625</strong>
<span class="formula" id="formula">(1 + 32 / 8)⁸ = 5⁸</span></div>
<div><p id="totals">With 64 orbitals, A and B each average 48. C and D each average 16.</p>
<p id="explanation">The gap is 4 times the fluctuation scale. With a gap of N/2, increasing N makes the two pairs easier to distinguish.</p></div>
</div>
</div>
<p class="caution"><strong>B is a comparison scale.</strong> The theorem bounds two different capacities between constant multiples of B. The display gives neither an exact number of messages nor a measured memory size.</p>
<details>
<summary>Compare all settings and check the calculation</summary>
<table>
<caption>Comparison scale B for three choices of gap</caption>
<thead><tr><th scope="col">Orbitals N</th><th scope="col">Equal</th><th scope="col">√N apart</th><th scope="col">N/2 apart</th></tr></thead>
<tbody>__TABLE__</tbody>
</table>
<p>For every pair of components with mean difference <i>g</i>, multiply by (1 + <i>g</i> / √N)². The two within-pair differences are zero. The other four share one gap, so B = (1 + gap / √N)⁸. At a gap of √N this always gives 2⁸ = 256. At N/2 it grows with the sample.</p>
<p>For a concrete input, use independent fermion occupations. Set the first two probabilities to (1 + gap/N)/2 and the other two to (1 − gap/N)/2 on every orbital. Each probability and each vacancy probability is at least 1/4. Their products are therefore at least 1/16, supplying the lower fluctuation bound in <a href="__SRC__Draft-R570/Scale.md">Scale §1</a>. These settings are illustrative.</p>
</details>
</section>
<section aria-labelledby="meaning">
<h2 id="meaning">One sample, two possible uses</h2>
<p><strong>Send a message.</strong> A writer chooses a collective rotation. A reader tries to identify it from one sample. The first capacity counts the most messages that can be distinguished at the chosen error tolerance.</p>
<p><strong>Start with a blank register.</strong> The second capacity is the largest dimension of a quantum register that already starts close to a known zero in the accessible part of the sample. These are alternative uses. Adding the two counts would spend the sample twice.</p>
<p>R570 compares the capacities for a fixed number of components, number-preserving Gaussian states, collective operations and a lower bound on fluctuations. Keep the allowed error fixed between zero and one half. Taking the base-two logarithm puts both capacities within a constant number of bits of log₂ B. That constant can depend on the error and the model assumptions.</p>
<p>In the <a href="__SRC__Draft-R570/Site.md">four-component application</a>, N = q². Four gaps grow in proportion to N. Either capacity then grows as <strong>8 log₂ q + O(1)</strong> in bits. The formula leaves an unknown bounded offset. Access to individual modes <a href="__SRC__Draft-R570/Purity.md">changes the question</a>.</p>
<p>The <a href="__SRC__Draft-R570/Clock.md">clock construction</a> adds access to eight groups of modes. It fits a timing index and two records at sufficiently large size under specified controls. Two different dynamics can still agree on every untouched return and disagree after changing a record. That intervention is a proposed model test. The physical law that supplies the controls remains open.</p>
<nav class="jumps" aria-label="Inspect R570"><a href="__SRC__Draft-R570/Scale.md">Read the counting proof ↗</a><a href="__SRC__Draft-R570/scale.py">Run the finite checks</a><a href="__SRC__Draft-R570/Capacity.lean">Inspect 11 supporting Lean results</a></nav>
</section>
<section class="catalog" aria-labelledby="studies">
<h2 id="studies">Seventeen studies, latest first</h2>
<p>Each title opens its evidence guide. Follow the <a href="__SRC__R554-R570.md">original sequence</a> to see how the question changed. Lean checks selected mathematical steps. The general counting proof is written mathematics awaiting independent review. No physical measurement of the proposed capacities is reported here.</p>
__GROUPS__
</section>
<footer>
<nav class="jumps" aria-label="Return and reproduce"><a href="index.html">Programme home</a><a href="records553.html">Earlier studies · R546–R553</a><a href="__SRC__CHECKS.md">Reproduce the studies</a><a href="__PROOF__">Lean proof guide</a><a href="__DATA__">Study files (JSON)</a></nav>
</footer>
</main>
<script>
(() => {
  const cases = __CASES__;
  const byId = id => document.getElementById(id);
  const settings = byId("settings");
  const bars = document.querySelectorAll(".trial .component");
  function update() {
    const size = +settings.querySelector('input[name="size"]:checked').value;
    const rule = +settings.querySelector('input[name="rule"]:checked').value;
    const v = cases[size][rule];
    bars.forEach((row, i) => {
      const count = i < 2 ? v.high : v.low;
      row.querySelector("i").style.width = 100 * count / v.n + "%";
      row.querySelector("span").textContent = count;
    });
    byId("unit").textContent = "Each full bar represents " + v.n + " orbitals.";
    byId("scale").textContent = v.scale;
    byId("formula").textContent = "(1 + " + v.gap + " / " + v.root + ")⁸ = " + (1 + v.ratio) + "⁸";
    byId("totals").textContent = "With " + v.n + " orbitals, A and B each average " + v.high + ". C and D each average " + v.low + ".";
    byId("explanation").textContent = [
      "All four means match. Increasing the sample size alone adds no separation.",
      "The gap equals the fluctuation scale. The ratio stays at one as the sample grows.",
      "The gap is " + v.ratio + " times the fluctuation scale. With a gap of N/2, increasing N makes the two pairs easier to distinguish."
    ][rule];
  }
  settings.addEventListener("change", update);
  update();
  settings.hidden = false;
})();
</script>
</body></html>
"""
tokens = {
    "NAV": "".join(nav_link(*pair) for pair in PROGRAMME),
    "REPO": d.REPO, "SRC": d.PAGE_OF+RELAY, "DATA": d.RAW+INDEX,
    "PROOF": d.PAGE_OF+"proofs/relay554.md", "GROUPS": study_index(),
    "CONTROLS": controls, "BARS": bars, "TABLE": table,
    "CASES": json.dumps(cases, separators=(",", ":")),
}
for key, value in tokens.items():
    PAGE = PAGE.replace("__"+key+"__", value)
page = d.put(PAGE, TARGET.name)
for i in range(554, 571):
    if f'href="{d.PAGE_OF}{RELAY}Draft-R{i}/README.md"' not in page:
        raise SystemExit(f"Missing study guide R{i}")
if "--check" in sys.argv:
    if not TARGET.is_file() or page != TARGET.read_text("utf8"):
        raise SystemExit("Regenerate records570.html")
else:
    TARGET.write_text(page, encoding="utf8", newline="\n")
print("R570 comparison scale, 12 settings and 17 study links checked.")
