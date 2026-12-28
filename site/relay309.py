"""Discovery sources and reading order for the 28 December 2026 collection."""
import discovery as d
from relay192 import heading

ROOT = 'papers/relay-2026-12-28b/'
GROUPS = ((323, 326, 'What physical operation connects the readings?'), (319, 322, 'Can calibration hide a different law?'), (315, 318, 'Can the clock control a real experiment?'), (311, 314, 'Does the proposed geometry survive a change of description?'), (309, 310, 'What survived a round trip?'))
SUMMARIES = {
    309: 'A perfect echo can hide the difference between two quantum channels. Changing the return operation can expose it.',
    310: 'A four-flight test asks what an instrument preserved about a carrier it handed on.',
    311: 'A model matches a ratio from gravity yet assigns a cost to a coordinate change.',
    312: 'Two rooms with identical averages give different readings when joined to an identical neighbour.',
    313: 'Drawing one answer and supplying a reusable record have different memory costs.',
    314: 'A reversible carrier can supply the desired weights. The proposed gravitational coupling still fails.',
    315: 'An intervening spin flip separates clocks that agree at the end of an undisturbed flight.',
    316: 'Light propagation tests what a model pays for adjusting clock weights.',
    317: 'Treating the clock and field together puts a second constraint on the proposed repair.',
    318: 'A static response can disappear when the reader must finish by a fixed deadline.',
    319: 'One detector nearly misses what four directions together reveal.',
    320: 'Rearranging layers can change a reading even when the list of clocks is unchanged.',
    321: 'Twelve readings distinguish two spatial laws under a common calibration. Frequency-specific recalibration can hide the distinction.',
    322: 'Different dynamics can agree on the entire operation at every tick of a chosen clock.',
    323: 'Making the switch dynamical reveals differences between ticks. A hidden counter limits extrapolation.',
    324: 'A trace can count an extra copy even if the state on the cut stays pure.',
    325: 'Two transfers can give identical counts at every length while only one measures the full state.',
    326: 'A shared-shot prediction fails in published trapped-ion tables. Grouping and pairing records matters.',
}

ENTRIES = [dict(code=f'R{n}', folder=f'Inside-R{n}', summary=summary,
                title=heading(d.ROOT / ROOT / f'Inside-R{n}/README.md'))
           for n, summary in SUMMARIES.items()]
assert sorted(n for lo, hi, _ in GROUPS for n in range(lo, hi + 1)) == list(SUMMARIES)


def documents():
    yield 'R309–R326 · What can observers learn from inside their world?', ROOT + 'README.md'
    yield 'R309–R326 · Research narrative', ROOT + 'R309-R326.md'
    yield 'R309–R326 · Reproduction checks', ROOT + 'CHECKS.md'
    yield 'R309–R326 · Scope of the formal proofs', 'proofs/relay309.md'
    for name in ['Inside-the-clock-R315.md', 'What-the-detector-can-miss-R319.md',
                 'How-to-tell-two-worlds-apart-R322.md', 'Which-laws-can-be-learned-R324.md']:
        yield 'R309–R326 · ' + heading(d.ROOT / ROOT / name), ROOT + name
    for study in reversed(ENTRIES):
        code = study['code']
        yield f"{code} · Study guide", ROOT + code + '.md'
        directory = d.ROOT / ROOT / study['folder']
        for file in sorted(directory.rglob('*.md'), key=lambda p: (p.name != 'README.md', p.as_posix())):
            yield f"{code} · {heading(file)}", file.relative_to(d.ROOT).as_posix()
