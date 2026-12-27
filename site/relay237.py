"""Reading order and discovery sources for the 27 December study collection."""
import discovery as d
from relay192 import heading

ROOT = 'papers/relay-2026-12-27/'
GROUPS = (
    (250, 251, 'Can a missing signal tell us what exists?'),
    (247, 249, 'Who pays to send and receive a message?'),
    (245, 246, 'Can a finite detector test a light cone?'),
    (242, 244, 'What does the measuring apparatus remember?'),
    (239, 241, 'Which laws can carry the same message?'),
    (237, 238, 'Where and when can an observer give an answer?'),
)
SUMMARIES = {
    237: 'In a quantum field model, knowing a wave’s initial sign gives no clue which field carried it. Yet that knowledge can shorten the wait for a reliable local decision.',
    238: 'A clock and a memory compare two rotations that leave the same gravitational record. Preparing the instruments together can improve the comparison at fixed reference energy.',
    239: 'Two models give the same signal, memory and spacetime geometry. Changing the clock rate can distinguish them. The hyperbolic geometry in one derivation describes field values.',
    240: 'One bit answers a question chosen in advance. In the eight-signal example, choosing any of sixteen comparisons after the signals disappear requires seven bits.',
    241: 'If the channel is causal and passive, an exchange between signals can force a positive delay. This conflicts with a prediction of the proposed quantum reduction.',
    242: 'A tilted signal destabilizes an earlier model of the measuring grid. Under the revised assumptions, reaching the speed bound at one density can force equality across a range.',
    243: 'How far the dial travels before it returns sets the minimum memory dimension for a family of phase comparisons. A finite set of settings can test the requirement.',
    244: 'In a model with gravity, the relative motion of two rods can identify which law governed a pulse after the pulse has stopped. The clock pays more as the candidate list grows.',
    245: 'A finite detector can imitate a causal boundary at selected points. A test using 49 readings can exclude a specified class of detectors with at most thirteen dimensions. The data are hypothetical.',
    246: 'For a restricted family of waves, two corrected moments bound the distance from an ellipsoid. Measurements in a few directions can leave large deviations between them.',
    247: 'A moving detector can charge its battery while the change in its motion is hard to detect. In a discrete example, recording one parity bit exposes the loss on every trial.',
    248: 'A fixed finite sender eventually loses the fastest route. In the same model, widening the sender and receiver with distance can make arrival at the earliest deadline nearly certain.',
    249: 'A carrier acts as its own clock and delivers an unknown qubit to a single memory. In a 256-step model, one inspection anywhere in the stated time window succeeds with probability above 99%.',
    250: 'Two receivers agree for a prepared wave. Change the launch or monitor returns and the difference becomes visible. The minimum number of hidden modes depends on which tests are allowed.',
    251: 'Two rings can have the same ground state and the same mean cost for every local phase kick while their waves travel at different speeds. A finite detector can miss the slower wave.',
}

ENTRIES = [dict(code=f'R{n}', folder=f'Inside-R{n}', summary=summary,
                title=heading(d.ROOT / ROOT / f'Inside-R{n}/README.md'))
           for n, summary in SUMMARIES.items()]
assert sorted(n for lo, hi, _ in GROUPS for n in range(lo, hi + 1)) == list(SUMMARIES)


def documents():
    yield 'R237–R251 · Detectors, records and hidden motion', ROOT + 'README.md'
    yield 'R237–R251 · Reproduction checks', ROOT + 'CHECKS.md'
    yield 'R237–R251 · Scope of the formal proofs', 'proofs/relay237.md'
    for study in reversed(ENTRIES):
        code = study['code']
        yield f"{code} · Study guide", ROOT + code + '.md'
        directory = d.ROOT / ROOT / study['folder']
        for file in sorted(directory.rglob('*.md'), key=lambda p: (p.name != 'README.md', p.as_posix())):
            yield f"{code} · {heading(file)}", file.relative_to(d.ROOT).as_posix()
