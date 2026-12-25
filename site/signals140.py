"""Reading routes for the 25 December 2026 signal collection."""
import discovery as d

ROOT = 'papers/signal-2026-12-25/'
READ = 'docs/signal/'
URL = d.PAGE_OF + ROOT
READ_URL = d.PAGE_OF + READ
LAST = 140
CURRENT = 143
SPAN = 'R128–R140'
ARCHIVE = 'papers/Bounded-Observer-R128-R140.zip'
DOWNLOAD = d.REPO + '/raw/refs/heads/main/' + ARCHIVE
STUDIES = {
    128: ("Can a meter check its own dial?",
          "A gain change under 3% lets two laws fit the same simulated readings. Reusing three loads tests the difference. Two reminders can also share an error."),
    129: ("Can one moving line reveal a hidden chain?",
          "In a positive-coupling chain model with n sites, the starting energy and 2n exact shifts of the highest line under an endpoint load identify the chain and dial gain."),
    130: ("How many hidden levels do nine readings require?",
          "Five response levels are necessary and sufficient to reproduce nine exact shifts in the example, even though the original system has infinitely many levels."),
    131: ("Can an echo distinguish two laws?",
          "Three pairs of round trips separate two responses in a calibrated example. A shared error in the controls can hide the difference over an entire sweep."),
    132: ("What does a second recording cost?",
          "In this model, if a second independent copy never costs more than the first at any launch, it must cost exactly as much. A separate EEG audit checks signal coverage."),
    133: ("Where did the recorder get its energy?",
          "A transfer leaves the total unchanged. In a reduced gravity model, two clocks reveal the shape of the motion law. IDA separately asks what a promised reminder changes."),
    134: ("What do three clocks leave unknown?",
          "A balance of displacements still leaves a free function of rest energy. Regrouping matter and changing the number of pieces expose what the clocks miss."),
    135: ("Can a flat map represent the cost of motion?",
          "Three observers can exceed the flat limit for a squared-distance map of kinetic costs. The result concerns relative motion. The shape of space remains open."),
    136: ("What can one calibrated signal settle?",
          "Under reversible comparisons with a common affine response, one transported signal selects the relativistic energy–momentum relation in one direction."),
    137: ("Can a list of reactions fix how fast energy travels?",
          "Two patterns survive in a seven-state classification. Two machines can agree on reactions and probabilities while carrying energy at different speeds."),
    138: ("Can the same waves build a clock and carry its reading?",
          "Nine balances fix a common wave speed in a three-field model. The model supports a moving clock whose response to a probe can grow long after the first reading."),
    139: ("What must a clock supply before a probe arrives?",
          "The stronger the phase-conjugating response, the more quanta a receiver must expect even without a probe. A weak model clock can run short of energy."),
    140: ("How long can two counters keep a perfect answer?",
          "In a finite quantum model, two counters together reveal a sign that neither can read alone. The source can reclaim the energy and erase the answer."),
}
ENTRIES = [dict(code=f'R{n}', folder=f'Inside-R{n}', title=t, summary=s)
           for n, (t, s) in STUDIES.items()]
GROUPS = (
    (137, 140, 'Can one law move the clock and write the answer?'),
    (134, 136, 'What geometry do moving observers recover?'),
    (132, 133, 'Who pays for the record?'),
    (128, 131, 'How much can a calibrated instrument see?'),
)


def original(path):
    return path


def check():
    if not (d.ROOT / ARCHIVE).is_file():
        raise ValueError('Missing ' + ARCHIVE)
    for n in range(128, LAST+1):
        for part in [f'R{n}.md', f'Inside-R{n}/README.md', f'Inside-R{n}/index.html']:
            if not (d.ROOT / ROOT / part).is_file():
                raise ValueError('Missing ' + ROOT + part)


def portal():
    return f'''<section id="signal" class="dated24">
<div class="featured22"><div>
<p><strong>25 December 2026 · {SPAN}</strong></p>
<h2>When does a perfect answer disappear?</h2>
<p><strong>R140.</strong> A source starts with one quantum of energy. It can send out a pair of waves along two paths. Each counter alone tells you nothing about the relative sign of those paths. Compare the counters and you can read the sign whenever the pair is present.</p>
<div class="rail22"><a href="records/Inside-R140/index.html">Choose when to look</a><a href="{READ_URL}R140.md">R140 guide</a><a href="{READ_URL}Inside-R140/Pair/README.md">Follow the energy</a></div>
<p>At one instant near 7.273 in the model’s time units, the two counters give the right answer with certainty. A single look within 0.1 of that instant succeeds at least 99.8% of the time. Wait until time 20 without looking earlier and only about 57.6% of runs yield an answer. The same interaction that writes the record can undo it.</p>
<div class="rail22"><a href="{READ_URL}Inside-R140/Memory/README.md">Check the perfect instant</a><a href="{READ_URL}Inside-R140/Cost/README.md">Test the source budget</a><a href="{READ_URL}Inside-R140/Evidence/README.md">Compare two optical experiments</a></div>
</div><div class="bars22">
<b>How did we get here?</b>
<p><a href="records/Inside-R130/index.html">R130</a> asks how much can hide behind one moving line. <a href="records/Inside-R135/index.html">R135</a> asks when three energy readings defeat a flat map of motion.</p>
<p><a href="records/Inside-R138/index.html">R138</a> builds a clock from the waves that carry its reading. <a href="records/Inside-R139/index.html">R139</a> finds a response the weak clock cannot sustain on its own quantum budget.</p>
<p>In a separate human study design, <a href="ida-lab.html">IDA</a> asks whether a reminder makes it easier to set a task aside and still return to it.</p>
<small>The finite model assumes quantum dynamics and prepared counters. How a local reader could secure the answer and choose the right instant remains open. The optical experiments test related measurements.</small></div></div>
<h2>{SPAN} · From a calibrated signal to a shared record</h2>
<div class="rail22"><a href="{READ_URL}README.md">Reading order</a><a href="{URL}CHECKS.md">Reproduce the checks</a><a href="{d.PAGE_OF}proofs/signal.md">Lean statements</a><a href="#find">Search files</a><a href="{DOWNLOAD}">Collection ZIP</a></div>
@SIGNALROWS@
</section>'''


def chart():
    """Use the one-quantum spectrum, with independent checks from Memory."""
    import json
    import math
    import re
    page = d.ROOT / ROOT / 'Inside-R140'
    raw = (page/'index.html').read_text(encoding='utf8')
    spectrum = json.loads(re.search(r'const spec=(\[.*?\]);', raw)[1].replace('[.', '[0.').replace(',.', ',0.'))
    def chance(t):
        return 1 - sum(c*math.cos(t*w) for w,c in spectrum)**2
    log = (page/'Memory/check.txt').read_text(encoding='utf8')
    rows = re.findall(r'(?m)^ +([\d.]+) +([\d.]+) +[\d.]+$', log)
    if len(rows)!=10 or any(abs(chance(float(t))-float(k))>1e-8 for t,k in rows):
        raise ValueError('Check R140 curve against counter replay')
    def xy(t):
        return 81+27.5*t,288-194*chance(t)
    pts=' '.join('%.2f,%.2f'%xy(k/30) for k in range(721))
    elements=['''<svg xmlns="http://www.w3.org/2000/svg" width="800" height="370" viewBox="0 0 800 370" role="img" aria-labelledby="title desc">
<title id="title">The chance of reading the sign</title>
<desc id="desc">The one-quantum model has a perfect reading near time 7.273. The chance falls to 57.6 per cent at time 20. Each inspection assumes no earlier look.</desc>
<rect width="800" height="370" rx="14" fill="#102f36"/>
<g font-family="Arial, sans-serif" fill="#f4f4ea">
<text x="32" y="40" font-size="23" font-weight="bold">Can the two counters still give an answer?</text>
<text x="32" y="66" font-size="16" fill="#c1dfd8">One quantum  /  Chance of a readable sign at first inspection</text>
<path d="M81 94H741 M81 191H741 M81 288H741" stroke="#698481" stroke-dasharray="4 5"/>
<g font-size="16" text-anchor="end"><text x="68" y="100">100%</text><text x="68" y="197">50%</text><text x="68" y="293">0%</text></g>''',
        f'<polygon points="81,288 {pts} 741,288" fill="#8de0cc" opacity=".09"/><polyline points="{pts}" fill="none" stroke="#95ecd6" stroke-width="3.4"/>']
    for t in range(0,25,4):
        elements.append(f'<text x="{xy(t)[0]}" y="314" font-size="16" text-anchor="middle">{t}</text>')
    for t,label in [(7.27270023,'100%'),(20,'57.6%')]:
        x,y=xy(t)
        elements.append(f'<circle cx="{x:.2f}" cy="{y:.2f}" r="6.5" fill="#ffb98c" stroke="#102f36" stroke-width="2"/><text x="{x:.2f}" y="{y+46:.2f}" font-size="20" font-weight="bold" fill="#ffbd97" text-anchor="middle">{label}</text>')
    elements.append('<text x="411" y="347" text-anchor="middle" font-size="16">Time in the finite model</text></g></svg>')
    return '\n'.join(elements)+'\n'
