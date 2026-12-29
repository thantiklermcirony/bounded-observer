"""Reading order and canonical sources for the 30 December research collection."""
import discovery as d
from relay192 import heading

ROOT = 'papers/relay-2026-12-30/'
GROUPS = (
    (409, 411, 'How much can a finite test settle?'),
    (407, 408, 'How many visits reveal quantum memory?'),
    (403, 406, 'Where does a missing record go?'),
    (398, 402, 'What does it take to deliver a message?'),
    (394, 397, 'What can a local reader recover?'),
    (390, 393, 'Can we identify the parts and pay for the experiment?'),
    (386, 389, 'Where do order and duration come from?'),
    (381, 385, 'How soon can a distant change leave a local record?'),
    (377, 380, 'Can repeated answers expose a hidden memory?'),
    (375, 376, 'Can signs and bells replace a stopwatch?'),
    (371, 374, 'What can clocks reveal about matter?'),
    (367, 370, 'Where does the detector end?'),
    (363, 366, 'What do two observers learn together?'),
)
SUMMARIES = {
    363: 'Both observers see the same private counts in two models. Counting how their groups overlap rules out a division into separate systems in one model.',
    364: 'Two sequences have the same individual counts. One forces an interaction in every allowed division. The other rules out the division itself.',
    365: 'A fresh bit must cross two links. At the same interaction budget, separate timing controls allow perfect delivery. A fixed generator peaks near 90.14%.',
    366: 'Two observers can exchange a real message and still agree on every accessible test of two devices wired differently inside.',
    367: 'With two unlabelled waits and access to one qubit, phase comparisons can recover the timing ratio and hidden couplings in a class of networks.',
    368: 'Two readings per setting can reveal the network and clock ratio even when the observer starts without a calibrated detector.',
    369: 'A sensor with its own clock can make a still object appear to move. Two trusted switches help separate the motions when source and memory evolve apart.',
    370: 'In a model where the detector and the network evolve together, control of one qubit can reveal where the detector acts.',
    371: 'Two changes that differ by a factor of two give identical clock differences to first order. A calibrated local pulse separates them.',
    372: 'Keep the particle count fixed and vary the field. The size of the network and how full it is limit what can be learned about other particle counts.',
    373: 'With the stated controls, one and two particles suffice to test for a common rate when particles can hop. Static interactions can require three.',
    374: 'Two devices agree at every particle count tested separately with fresh equipment. An extra link gives transfer chances of 95.32% and 2.02%.',
    375: 'One equality between pairs of sign readings can force a rotating qubit on the accessible part of a quantum device and predict longer strings of signs.',
    376: 'In the stationary model the chance of a colour match after three bells cannot fall below 37.5%. At the limit a rotation is tied to the event rate.',
    377: 'A record looks equally likely forwards and backwards at every length. A single remembered bit can still exclude a specified class of reversible mechanisms.',
    378: 'Five agreeing votes can reuse one answer. A change in the rule for reversing a memory changes how much information a reliable instrument can retain.',
    379: 'In two calibrated models any single binary test chosen in advance can be fooled at five uses. A six-use test separates the predicted probabilities.',
    380: 'A bound on the size of hidden memory sets a budget for testing whether a device gives fresh answers. The required calls grow linearly with that bound.',
    381: 'A clear local change can disappear from a long-wave reading. A competing model shows how a distant signal can survive.',
    382: 'Different motions can give the same static response. Time the response or change the pulse to separate the explanations.',
    383: 'Two chains agree at every free clock tick. Leaving an interaction in place lets a closed device record the difference.',
    384: 'The strength of a field used to prepare the system changes the cost of measuring it. The analysis includes the case of zero field.',
    385: 'Readers start apart and must bring one answer to one place. Bounds on communication and speed set the time needed to prepare and collect the record.',
    386: 'A count that predicts its own average change can fail to predict the full distribution. A box with three directions shows the difference.',
    387: 'Under a condition on how the mean count accelerates, single changes of binary marks reveal a system of prerequisites. Counting from blank can hide the order.',
    388: 'Exchanging parts of copies can identify interactions even when local coordinate choices and some shared fields remain ambiguous.',
    389: 'A third measurement can reveal a change missed by every pair, even when the observer discards the middle answer.',
    390: 'In a six-site network a single observer at one end can distinguish two signs of a hidden interaction by comparing two copies twice.',
    391: 'Starting with binary probes, the study asks which parts of the device and which interactions can be identified from the signs alone.',
    392: 'Pricing calibration by an instantaneous rate can leave a collection of clocks nearly motionless at finite delays.',
    393: 'Even a clock that reads correctly between ticks can conceal a very different distribution of energy on rarely reached states.',
    394: 'With one physical bit per clock the deadline decides how best to spend a limited supply of contacts. One randomly chosen pair per run can test the bound.',
    395: 'After the source is gone, memory alone can certify the same cost in the model if a spare reader can share a source site.',
    396: 'Two independent systems can imitate the timing curve of one qubit with two controls. Ask a question halfway through to tell them apart.',
    397: 'Two models agree on every single and paired change. All three answers change together once in sixteen trials in one model and never in the other.',
    398: 'Erasing the last copy of a hidden bit cuts the best possible entanglement fidelity to at most half. Keeping it allows perfect recovery in the example.',
    399: 'The sender sees identical returns at every time. At the other end one reader recovers the message perfectly while the other can only guess.',
    400: 'One bit of shared order prepared along a route before a letter is chosen can turn a useless channel into a perfect messenger.',
    401: 'Two devices agree at the scheduled visits. Between them, the chance of both readers having the answer is 37.5% in one device and 47.625% in the other.',
    402: 'A perfect switch at one instant leaves the motion ambiguous. Under two resource constraints the clocks must satisfy a relation testable by waiting forwards.',
    403: 'Reading both signs admits a classical model with sixteen states. Sometimes leaving one sign unread can defeat every fixed finite classical state count.',
    404: 'Compare an uninterrupted return with a journey interrupted by a fresh pair. Two rates can certify entanglement with hidden memory if the controls are protected.',
    405: 'Two devices agree on every uninterrupted test from the specified start. Feed them fresh qubits without resetting and the predicted singlet rates are 100% and 25%.',
    406: 'To give out entangled pairs repeatedly, what must a device store? The answer changes when the register already shares information with the incoming stream.',
    407: 'Every triple of readings can fit a model with classical notes while four selected readings rule it out. The construction extends to every finite order.',
    408: 'Two devices agree at four visits. Elsewhere in the interval, one hides a pair requiring quantum memory while every triple for the other accepts classical notes.',
    409: 'Finite random visits can miss a brief reset and return. With access to the joint launch state, the worst return failure is at most three times the uniform average.',
    410: 'Pair two starts with two endings in all four ways. Under a bound on what persists between them, these comparisons constrain even deliberately matched returns.',
    411: 'Given a positive integer total N, the exchange law follows from testing all mixtures at one order, half of N rounded up plus one. For 100 the sharp cutoff is 51.',
}


def entry(n, summary):
    code = f'R{n}'
    folder = 'Draft-' + code
    supplements = sorted(p.name for p in (d.ROOT / ROOT).glob('*-' + code) if p.is_dir() and p.name != folder)
    return dict(code=code, folder=folder, guide=f'Where-we-stand-{code}.md', replay=f'{code}-replay.txt',
                supplements=supplements, summary=summary, title=heading(d.ROOT / ROOT / folder / 'README.md'))


ENTRIES = [entry(n, summary) for n, summary in SUMMARIES.items()]
assert sorted(n for lo, hi, _ in GROUPS for n in range(lo, hi + 1)) == list(SUMMARIES)


def original(part):
    return True


def proof_count(index):
    paths = [t['path'][len(ROOT):] for t in index['theorems']
             if not t.get('private') and t['path'].startswith(ROOT)]
    # Some studies have written arguments and numerical checks only.
    expected = {folder for s in ENTRIES for folder in [s['folder'], *s['supplements']]
                if any((d.ROOT / ROOT / folder).rglob('*.lean'))}
    if expected != {p.split('/')[0] for p in paths}:
        raise ValueError('Check R363–R411 coverage in proofs/build_index.py')
    return len(paths)


def documents():
    yield 'R363–R411 · What can a finite observer establish?', ROOT + 'README.md'
    yield 'R363–R411 · Reproduction checks', ROOT + 'CHECKS.md'
    yield 'R363–R411 · Scope of the formal proofs', 'proofs/relay363.md'
    guides = {study['guide'] for study in ENTRIES}
    for page in sorted((d.ROOT / ROOT).glob('*.md'), key=lambda p: p.name):
        if page.name not in guides | {'README.md', 'CHECKS.md'}:
            yield 'R363–R411 · ' + heading(page), ROOT + page.name
    for study in reversed(ENTRIES):
        code = study['code']
        yield f'{code} · Study guide', ROOT + study['guide']
        for folder in [study['folder'], *study['supplements']]:
            directory = d.ROOT / ROOT / folder
            for file in sorted(directory.rglob('*.md'), key=lambda p: (p.name != 'README.md', p.as_posix())):
                title = heading(file)
                if file.name != 'README.md' and title == study['title']:
                    title += ' · Main argument'
                yield f'{code} · {title}', file.relative_to(d.ROOT).as_posix()
