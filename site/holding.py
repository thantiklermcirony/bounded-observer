"""Reading routes for the 25 December 2026 edition."""
import discovery as d

ROOT = 'papers/records-2026-12-25/'
READ = 'docs/holding/'
URL = d.PAGE_OF + ROOT
READ_URL = d.PAGE_OF + READ
LAST = 127
SPAN = 'R117–R127'
ARCHIVE = 'papers/Bounded-Observer-R117-R127.zip'
DOWNLOAD = d.REPO + '/raw/refs/heads/main/' + ARCHIVE
STUDIES = {
    117: ("When a detector returns to normal, has the observer changed?",
          "Reversing two questions can change a stored qubit even when the detector statistics reset. A separate gate reveals the rotation."),
    118: ("Can a signal be read and returned?",
          "The energy distribution on correct answers decides when the best phase reader can also restore the input in this model."),
    119: ("What can one instrument measure?",
          "A hidden offset can undermine a phase comparison. The gravitational slope test needs a field equation and a calibration."),
    120: ("Can two readings test gravity?",
          "An internal wave writes two angular records. Their timing and a separate pressure test compare a coupling in the same simulated geometry."),
    121: ("How long can a record last?",
          "Material pointers can keep moving after a signal slows down. Supplying more readers costs resources in this homogeneous model."),
    122: ("Will the answer get back?",
          "A message can arrive after the last chance for a reply. An alternative expansion history changes the inferred travel range."),
    123: ("What lasts after the message?",
          "Two histories leave the same final message. A physical record of the arrival time preserves a distinction that the message loses."),
    124: ("What survives a change of record?",
          "An extra independent bit halves a squared distance while leaving decisions intact. A capped decision cost gives a different test."),
    125: ("What does a fifth reader expose?",
          "Sixteen readers can pass every four-way independence check and always form the correct majority. Five-way checks force some ties or losses."),
    126: ("When do two clocks agree?",
          "For a common event, the radiation clock and net crossing agree in a reduced gravity model. A late reading need not reveal the first crossing."),
    127: ("Can a detector keep an answer without choosing when to look?",
          "An untimed reading and retention of the first answer require different controls. A reversible register needs exactly 170,001 levels for 17 answers through 10,000 visits."),
}
ENTRIES = [dict(code=f'R{n}',folder=f'Inside-R{n}',title=t,summary=s) for n,(t,s) in STUDIES.items()]
GROUPS = (
    (124, 127, 'Which event did the record preserve?'),
    (120, 123, 'Can the instrument and the signal share a universe?'),
    (117, 119, 'What does a reader change?'),
)


def original(path):
    return path


def check():
    if not (d.ROOT / ARCHIVE).is_file():
        raise ValueError('Missing '+ARCHIVE)
    for n in range(117, LAST+1):
        for part in [f'R{n}.md',f'Inside-R{n}/README.md',f'Inside-R{n}/index.html']:
            if not (d.ROOT / ROOT / part).is_file():
                raise ValueError('Missing '+ROOT+part)


def portal():
    return f'''<section id="holding" class="dated24">
<div class="featured22"><div>
<p><strong>25 December 2026 · {SPAN}</strong></p>
<h2>Can you trust the first click?</h2>
<p><strong>R127.</strong> Two detectors click on the first pass with a probability above 99.97%. Inspect them over a very long interval instead. In the largest simulated box one shows a click 50% of the time, the other 88.25%. A phase applied before the switch separates their histories.</p>
<div class="rail22"><a href="records/Inside-R127/index.html">Change the inspection</a><a href="{READ_URL}R127.md">Latest guide</a><a href="{READ_URL}Inside-R127/Bench/README.md">Two-lane simulation</a></div>
<p>A different recorder has to keep the first of 17 answers while further signals arrive. Under fixed reversible updates and with a pure blank, exactly 170,001 levels suffice for 10,000 visits. The proof gives both the lower bound and a device that meets it.</p>
<div class="rail22"><a href="{READ_URL}Inside-R127/Visits/README.md">Memory bound</a><a href="{READ_URL}Inside-R127/Return/README.md">Detector model</a><a href="{READ_URL}Inside-R127/Mirror/README.md">A fragile symmetry</a></div>
</div><div class="bars22">
<b>How did we get here?</b>
<p><a href="records/Inside-R117/index.html">R117</a> asks how a detector can look unchanged while its stored state rotates. <a href="records/Inside-R122/index.html">R122</a> asks when a message makes it through but its reply cannot.</p>
<p>In <a href="records/Inside-R125/index.html">R125</a>, groups of four among sixteen readers can appear independent while the majority is always right. Each reader has 75% accuracy. A fifth check exposes the limit.</p>
<p><a href="records/Inside-R126/index.html">R126</a> compares two clocks for the same event. A late record can still miss the first crossing.</p>
<small>These are conditional results. The models assume quantum probabilities, calibrated controls and, where used, the gravitational equations.</small></div></div>
<h2>{SPAN} · When does a measurement become a record?</h2>
<div class="rail22"><a href="{READ_URL}README.md">Reading order</a><a href="{URL}CHECKS.md">Reproduce the checks</a><a href="{d.PAGE_OF}proofs/holding.md">Lean statements</a><a href="#find">Search files</a><a href="{DOWNLOAD}">Collection ZIP</a></div>
@HOLDINGROWS@
</section>'''


def chart():
    """Use the simulated L=512 continuous means, never the point samples."""
    transcript = (d.ROOT / ROOT / 'Inside-R127/Bench/chain.txt').read_text(encoding='utf8')
    rows = transcript.strip().splitlines()[-2:]
    curves = {float(row.split()[0]):[float(x) for x in row.split()[1:-1]] for row in rows}
    if set(curves)!={0,0.5} or any(len(y)!=6 or min(y)<0 or max(y)>1 for y in curves.values()):
        raise ValueError('Check the R127 time-window data')
    lines = ['''<svg xmlns="http://www.w3.org/2000/svg" width="800" height="352" viewBox="0 0 800 352" role="img" aria-labelledby="title desc">
<title id="title">How often is the detector on?</title>
<desc id="desc">Simulated mean from launch. In a box of length 512 both runs begin near 77% over the first round trip. After 100,000 trips the run with a quarter-turn phase is at 76.52%, and the run without it is at 50.00%.</desc>
<rect width="800" height="352" rx="16" fill="#f6f4ed"/>
<g font-family="system-ui,Segoe UI,sans-serif" fill="#123936">
<text x="23" y="35" font-size="23" font-weight="650">How often is the detector on?</text>
<text x="776" y="34" text-anchor="end" font-size="16" font-weight="600">R127   ·   SIMULATION   ·   L = 512</text>''']
    for percent in (0,25,50,75,100):
        y=258-percent*2
        lines.append(f'<path d="M78 {y}H592" stroke="#c0cec6"/><text x="67" y="{y+6}" font-size="16" text-anchor="end">{percent}%</text>')
    for i,label in enumerate(['1','10','100','1,000','10,000','100,000']):
        x=84+i*100
        lines.append(f'<text x="{x}" y="283" text-anchor="middle" font-size="17">{label}</text>')
    for alpha,color,name in [(0,'#99381c','No phase tag'),(0.5,'#00645c','Quarter-turn tag')]:
        points=[(84+i*100,258-200*v) for i,v in enumerate(curves[alpha])]
        coords=' '.join(f'{x},{y:.3f}' for x,y in points)
        lines.append(f'<polyline points="{coords}" stroke="{color}" stroke-width="3.8" fill="none"/>')
        for x,y in points:
            if alpha:
                lines.append(f'<circle cx="{x}" cy="{y:.3f}" r="5" fill="#f6f4ed" stroke="{color}" stroke-width="3"/>')
            else:
                lines.append(f'<rect x="{x-5}" y="{y-5:.3f}" width="10" height="10" fill="{color}"/>')
        lines.append(f'<g fill="{color}"><text x="621" y="{y-5:.3f}" font-size="23" font-weight="700">{curves[alpha][-1]:.2%}</text><text x="621" y="{y+17:.3f}" font-size="17" font-weight="600">{name}</text></g>')
    lines.append('''<text x="24" y="326" font-size="17" font-weight="600">Mean from launch to the indicated number of round trips</text>
<text x="774" y="326" font-size="16" text-anchor="end">Log time scale</text>
</g></svg>''')
    return '\n'.join(lines)+'\n'
