"""Public routes for the dated observation series. Extend STUDIES only with completed studies."""
import re
import discovery as d

ROOT = 'papers/observation-2026-12-24/'
URL = d.PAGE_OF + ROOT
READ = 'docs/observation/'
READ_URL = d.PAGE_OF + READ
STUDIES = {
    102: ('What survives in a quantum clock?',
          'Two tests of a stored clock can certify recovery of its state under the specified conditions.'),
    103: ('Can three clocks agree without a master clock?',
          'Comparing three clocks around a loop reveals disagreements that changing individual rate settings cannot remove.'),
    104: ('Is the room expanding, or is the ruler changing?',
          'Changing the volume coordinate can imitate a turnaround. What the ruler couples to determines what the observer measures.'),
    105: ('Can a finite device record the difference?',
          'A quantum device distinguishes two calibrated couplings in homogeneous models. Its own energy enters the calculation.'),
    106: ('How local is a bit?',
          'Two field states distinguishable over the whole space can be almost indistinguishable in a small causal region.'),
    107: ('How much can three readings prove?',
          'Three observations distinguish two candidate histories. A wider class of sources can imitate parts of the record.'),
    108: ('What survives the trip to another observer?',
          'An echo carries a decision between stations. A separate inverse test bounds the differences that clock error can hide.'),
    109: ('Can gravity miss a stored record?',
          'Two states share the same gravitational history until a controlled probe reveals the difference.'),
    110: ('Can the clock carry its own reference?',
          'A gravitating clock detects a stored sign. A second reading suppresses a shared calibration error.'),
    111: ('What if every test has the same blind spot?',
          'A comparison reaches two receivers. A separate experiment probes an interaction invisible throughout the original family of planar histories.'),
    112: ('When do two readings distinguish a law from a launch condition?',
          'A single ruler reading has an exact match under a different law. An earlier reading resolves the ambiguity. A separate receiver records the wave.'),
    113: ('Can the clocks hide the law they measure?',
          'Two identical records can conceal a change in both the law and the measuring material. Splitting one clock preserves mean pressure and reveals the difference.'),
    114: ('How many clocks does it take to identify a law?',
          'Four exact readings can hide the difference between two interactions. A fifth separates them. The general count depends on the allowed waves.'),
    115: ('Can a different world give the same answers?',
          'An unknown elastic material can mimic the entire metric of one run. Changing the waves or observing their local dynamics can expose the difference.'),
    116: ('Which wave laws preserve a shared record?',
          'Six directions test whether every mode shares a cone at one background. Agreement over a range of loads restricts the gradient law to a family determined through order four.'),
}
LAST = max(STUDIES)
SPAN = f'R102–R{LAST}'
ARCHIVE = f'papers/Bounded-Observer-R102-R{LAST}.zip'
DOWNLOAD = d.REPO + '/raw/refs/heads/main/' + ARCHIVE
ENTRIES = [
    dict(code=f'R{n}', folder=f'Inside-R{n}', title=title, summary=summary)
    for n,(title,summary) in STUDIES.items()
]
GROUPS = (
    (109, LAST, 'Which interactions can a detector reveal?'),
    (105, 108, 'What can a local instrument measure and send?'),
    (102, 104, 'Which comparisons survive a change of clock?'),
)
NEXT = dict(code='after-R110', folder='Next-observation',
            title='Two local observations can replace a stored prediction',
            summary='A second observation supplies a reference in the stationary model of R110.')


def original(path):
    """Resolve bundled copies. R105/Source is itself a study, never a duplicate."""
    return re.sub(r'^.*/Source/(?=Inside-R[0-9]+/|Next-observation/)', '', path)


def check():
    root = d.ROOT / ROOT
    required = ['README.md', 'CHECKS.md', 'Next-observation/README.md',
                'Inside-R111/Across/README.md', 'Inside-R112/Receiver/README.md', 'Inside-R112/Meter/index.html']
    for n in range(102, LAST+1):
        required += [f'R{n}.md', f'Inside-R{n}/README.md', f'Inside-R{n}/index.html']
    for part in required:
        if not (root / part).is_file():
            raise ValueError('Missing public source '+ROOT+part)
    if not (d.ROOT / ARCHIVE).is_file():
        raise ValueError('Missing public archive '+ARCHIVE)


def portal():
    return f'''<section id="observation" class="dated24">
<div class="featured22"><div>
<p><strong>R111 to R116 · What can a record tell us about the law?</strong></p>
<h2>Do both waves slow down?</h2>
<p><strong>R116.</strong> Two laws predict exactly the same speed for one signal in every direction. Bring in a second signal. The chance that a shared quantum record changes now differs between the laws. Under specific assumptions, preserving the record on six rays at each background constrains the whole gradient dependence of the action.</p>
<div class="rail22"><a href="records/Inside-R116/index.html">Compare both signals</a><a href="{READ_URL}R116.md">Latest guide</a><a href="{READ_URL}Inside-R116/Material/Kernel.md">What Lean checked</a></div>
<p><strong>R115.</strong> An unknown elastic material can compensate for a different interaction along an entire expansion history. Repeat the experiment with a different mix of waves and the same material. The two responses expose the interaction under the stated conditions.</p>
<div class="rail22"><a href="records/Inside-R115/index.html">Predict an unused reading</a><a href="{READ_URL}R115.md">Earlier guide</a><a href="{READ_URL}Inside-R115/Twins/README.md">Two launches</a></div>
<p><strong>R114.</strong> Four clock durations agree exactly in two model worlds. The fifth differs by just 6.386 × 10⁻³⁹ cycles. A second test holds the waves fixed and changes what the observer knows. The count rises from ten early readings to seventeen.</p>
<div class="rail22"><a href="records/Inside-R114/index.html">The fifth reading</a><a href="{READ_URL}R114.md">Short guide</a><a href="{READ_URL}Inside-R114/Finite/README.md">Proof of the count</a></div>
<p><strong>R113.</strong> If all the clocks are active in one world and only half in another, two records can match exactly even when a matter interaction exists in just one world. A split clock identifies the interaction, launch rate and active fraction within the model.</p>
<div class="rail22"><a href="records/Inside-R113/index.html">Split the clock</a><a href="{READ_URL}R113.md">Start here</a><a href="{READ_URL}Inside-R113/Trigger/README.md">Exact match</a></div>
<p>Suppose all the fields in an experiment vary only in time and along one spatial axis. Two different matter laws give identical equations on every such history. Changing the direction of a wave exposes the extra interaction.</p>
<div class="rail22"><a href="records/Inside-R111/index.html">Turn the wave</a><a href="{READ_URL}Inside-R111/README.md">Why the term vanishes</a><a href="{READ_URL}Inside-R111/Across/README.md">Linear pulse calculation</a></div>
</div><div class="bars22">
<b>R112 · The wave also gravitates</b>
<p>Two laws can give exactly the same final distance between two marks. <a href="records/Inside-R112/Meter/index.html">Take an earlier reading</a> and both the law and the initial expansion rate become identifiable within the tested family.</p>
<p>In a separate nonlinear model a receiver reads a local field. Even allowing an offset of ±0.0004, the two ranges stay apart.</p>
<img src="media/r112-ranges.svg" width="760" height="234" style="width:100%;height:auto" alt="Predicted field with offset. For η = 12 the range is 0.0076 to 0.0098. For η = 0 it is 0.0108 to 0.0130. The threshold is 0.0103."/>
<small>Conservative bounds for the receiver in model units. The interactive plot gives tighter bounds. These predictions await experimental testing.</small>
<div class="rail22"><a href="records/Inside-R112/index.html">Try R112</a><a href="{READ_URL}R112.md">Short guide</a><a href="{READ_URL}Inside-R112/README.md">Full study</a></div></div></div>
<h2>{SPAN} · Which laws can an observer distinguish?</h2>
<div class="rail22"><a href="{READ_URL}README.md">Reading order</a><a href="{URL}CHECKS.md">Reproduce the checks</a><a href="{d.PAGE_OF}proofs/observation.md">Lean proofs</a><a href="{READ_URL}Next-observation/README.md">After R110</a><a href="#find">Search files</a><a href="{DOWNLOAD}">Collection ZIP</a></div>
@OBSERVATIONROWS@
</section>'''
