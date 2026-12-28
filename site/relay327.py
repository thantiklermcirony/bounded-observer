"""Reading order and canonical sources for the third 28 December collection."""
import discovery as d
from relay192 import heading

ROOT = 'papers/relay-2026-12-28c/'
GROUPS = (
    (331, 333, 'Can two observers agree on a map?'),
    (329, 330, 'What happened between ticks?'),
    (327, 328, 'What did the memory already contain?'),
)
SUMMARIES = {
    327: 'A device that first disagrees on the sixth tick needs a sufficiently ordered starting memory. An eight-level example attains the bound.',
    328: 'A prepared copy and a live reader reproduce the same message. Change one letter after launch to test which device used the source.',
    329: 'Two quantum clocks agree at every tick. Halfway to the first tick the chance of finding the light on is one in nine for one clock and certain for the other.',
    330: 'A switch writes a record of an energy difference. In the model the time needed to resolve it grows exponentially with distance.',
    331: 'Two arrangements preserve both frequency lists while changing how fast the waves travel in a given direction.',
    332: 'Under a common response rule, adding a site while preserving the old shares selects a triangular report. A power calibration remains free.',
    333: 'Two models give all six rankings equal probability on every triangle. Compare neighbours to see what the middle reading reveals.',
}

ENTRIES = [dict(code=f'R{n}', folder=f'Inside-R{n}', summary=summary,
                title=heading(d.ROOT / ROOT / f'Inside-R{n}/README.md'))
           for n, summary in SUMMARIES.items()]
assert sorted(n for lo, hi, _ in GROUPS for n in range(lo, hi + 1)) == list(SUMMARIES)


def original(part):
    """R332 preserves its own copy for replay. Index those sources once under R331."""
    return not part.startswith('Inside-R332/R331/')


def proof_count(index):
    paths = [t['path'][len(ROOT):] for t in index['theorems']
             if not t.get('private') and t['path'].startswith(ROOT)]
    folders = {p.split('/')[0] for p in paths}
    if folders != {s['folder'] for s in ENTRIES} or not all(map(original, paths)):
        raise ValueError('Check R327–R333 coverage and the R331 copy in proofs/build_index.py')
    return len(paths)


def documents():
    yield 'R327–R333 · What do we learn by comparing records?', ROOT + 'README.md'
    yield 'R327–R333 · Research narrative', ROOT + 'R327-R333.md'
    yield 'R327–R333 · Reproduction checks', ROOT + 'CHECKS.md'
    yield 'R327–R333 · Scope of the formal proofs', 'proofs/relay327.md'
    guides = {study['code'] + '.md' for study in ENTRIES}
    for page in sorted((d.ROOT / ROOT).glob('*.md'), key=lambda p: p.name):
        if page.name not in guides | {'README.md', 'R327-R333.md', 'CHECKS.md'}:
            yield 'R327–R333 · ' + heading(page), ROOT + page.name
    for study in reversed(ENTRIES):
        code = study['code']
        yield f'{code} · Study guide', ROOT + code + '.md'
        directory = d.ROOT / ROOT / study['folder']
        for file in sorted(directory.rglob('*.md'), key=lambda p: (p.name != 'README.md', p.as_posix())):
            if original(file.relative_to(d.ROOT / ROOT).as_posix()):
                yield f'{code} · {heading(file)}', file.relative_to(d.ROOT).as_posix()
