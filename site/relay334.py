"""Reading order and canonical sources for the 29 December research collection."""
import discovery as d
from relay192 import heading

ROOT = 'papers/relay-2026-12-29/'
GROUPS = (
    (361, 362, 'Review drafts · How do we check the questions?'),
    (358, 360, 'What must the observers share before they separate?'),
    (354, 357, 'Can the detector check its own clock and map?'),
    (350, 353, 'Can the apparatus choose and time its own test?'),
    (346, 349, 'When has the observer learned everything accessible?'),
    (341, 345, 'How much physical equipment does one curve require?'),
    (338, 340, 'Can a signal supply its own reference?'),
    (334, 337, 'Can a local comparison reveal a larger world?'),
)
SUMMARIES = {
    334: 'Keeping a label and keeping one yes-or-no answer about it preserve different choices for future observers.',
    335: 'Rankings through tick four admit shared instructions in this model. At tick five the readings rule them out.',
    336: 'Interference between local paths constrains long waves on a periodic triangular surface with known connectivity.',
    337: 'Two rules agree on a three-by-three grid. Enlarge the grid or change the sign at the boundary to separate them.',
    338: 'In a four-mode model two waits link a test of common speed to a limit on the message a signal can carry.',
    339: 'A particular exchange of copies uses every energy level once. The copies supply a reference if the observer can prepare them together.',
    340: 'When nine readers each retain a perfect record, four operations touching at most two readers each cannot connect the two recorded alternatives.',
    341: 'One qubit can reproduce a published 60-qubit phase curve if it can use the unknown phase 60 times. The curve alone leaves the mechanism ambiguous.',
    342: 'In a 60-use example a reversible machine that signals completion at the earliest tick requires at least 121 independent complex directions.',
    343: 'Compare repeated access to a phase with receiving copies of a state. The same readings can require very different physical supplies.',
    344: 'A source and a joint reader can divide the work of producing correlations in different ways. Change their connections to test what each supplied.',
    345: 'A finite model puts a measured bit and its reader under the same microscopic rules. What lets a second site show the answer?',
    346: 'Changing when a record is kept exposes two devices that agree on earlier measurements.',
    347: 'With repeatable preparation and complete data, a stopping test can settle all future probabilities at a port while leaving hidden copies unresolved.',
    348: 'Identical individual readings can hide differences that appear when two actions are applied in opposite orders.',
    349: 'Two layouts agree on tests of any two marked bonds. With a third the same sequence gives return probabilities of 7.91% and 71.19%.',
    350: 'On four sites two bits distinguish a triangle, a star and a path. They predict a global change before anyone doubles the marked weights.',
    351: 'A fixed graph carries the input and programme. Preparing it and reading it remain separate requirements.',
    352: 'Matching private records can describe one shared system or two copies. A bound on the available space can distinguish them.',
    353: 'Even perfectly balanced choices can mislead if the source has a copy. Check what the selector reveals and which states the calibration reaches.',
    354: 'On a finite surface a travelling signal changes which triangles meet. An observer near its starting point can detect a change.',
    355: 'Two different energies produce identical position records. Letting part of a wave run longer reveals a difference.',
    356: 'On three connected sites the rank of a table of histories and follow-up tests distinguishes two kinds of motion without a stopwatch.',
    357: 'Three timing models fit the same early readings. Intervene between bells to test which clock produced the record.',
    358: 'Three pairs of observers agree on a two-state description. The fourth comparison can rule out a common explanation of that kind.',
    359: 'Statistically independent answers can require interaction when the physical resources available to the two devices are limited.',
    360: 'The same answer sheets can cost different amounts of shared preparation depending on when the observers receive their questions.',
    361: 'Review draft. Can the observers check what their apparatus knew in advance? Follow the paths of their questions and the timing of the last contact.',
    362: 'Review draft. Reverse the question labels on one side. The local statistics stay the same, yet the predicted win rate drops from 96.23% to 69.04% in this quantum model.',
}


def entry(n, summary):
    code = f'R{n}'
    folder = ('Inside-' if n <= 360 else 'Draft-') + code
    guide = ('' if n <= 360 else 'Where-we-stand-') + code + '.md'
    supplements = sorted(p.name for p in (d.ROOT / ROOT).glob('*-' + code) if p.is_dir() and p.name != folder)
    return dict(code=code, folder=folder, guide=guide, supplements=supplements,
                summary=summary, title=heading(d.ROOT / ROOT / folder / 'README.md'))


ENTRIES = [entry(n, summary) for n, summary in SUMMARIES.items()]
assert sorted(n for lo, hi, _ in GROUPS for n in range(lo, hi + 1)) == list(SUMMARIES)


def original(part):
    return part not in ('Inside-R335/Local.lean', 'Inside-R335/Local-log.txt')


def proof_count(index):
    paths = [t['path'][len(ROOT):] for t in index['theorems']
             if not t.get('private') and t['path'].startswith(ROOT)]
    if not {s['folder'] for s in ENTRIES}.issubset({p.split('/')[0] for p in paths}) or not all(map(original, paths)):
        raise ValueError('Check R334–R362 coverage in proofs/build_index.py')
    return len(paths)


def documents():
    yield 'R334–R362 · When the question belongs to the experiment', ROOT + 'README.md'
    yield 'R334–R362 · Research narrative', ROOT + 'R334-R362.md'
    yield 'R334–R362 · Reproduction checks', ROOT + 'CHECKS.md'
    yield 'R334–R362 · Scope of the formal proofs', 'proofs/relay334.md'
    yield 'R334–R362 · Reading guide', 'docs/relay334/README.md'
    guides = {study['guide'] for study in ENTRIES}
    for page in sorted((d.ROOT / ROOT).glob('*.md'), key=lambda p: p.name):
        if page.name not in guides | {'README.md', 'R334-R362.md', 'CHECKS.md'}:
            yield 'R334–R362 · ' + heading(page), ROOT + page.name
    for study in reversed(ENTRIES):
        code = study['code']
        yield f'{code} · Study guide', ROOT + study['guide']
        for folder in [study['folder'], *study['supplements']]:
            directory = d.ROOT / ROOT / folder
            for file in sorted(directory.rglob('*.md'), key=lambda p: (p.name != 'README.md', p.as_posix())):
                yield f'{code} · {heading(file)}', file.relative_to(d.ROOT).as_posix()
