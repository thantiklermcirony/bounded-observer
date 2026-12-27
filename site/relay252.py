"""Discovery sources and reading order for the 28 December 2026 collection."""
import discovery as d
from relay192 import heading

ROOT = 'papers/relay-2026-12-28/'
GROUPS = (
    (305, 308, 'How does the reader change the signal?'),
    (301, 304, 'When does a missing signal become evidence?'),
    (297, 300, 'Which part of the past can the device recall?'),
    (294, 296, 'Can observers compare time without a shared clock?'),
    (290, 293, 'What does a perfect test cost?'),
    (287, 289, 'Can a short calibration expose a hidden memory?'),
    (283, 286, 'When does a finite source reveal its limits?'),
    (280, 282, 'Can one device explain every preparation?'),
    (276, 279, 'Can two observers keep the same record?'),
    (271, 275, 'How much hidden motion can a local experiment recover?'),
    (266, 270, 'What can moving clocks agree on?'),
    (261, 265, 'Which signals can reach a moving reader?'),
    (259, 260, 'How many records can a physical boundary conceal?'),
    (255, 258, 'Which observations distinguish models of matter?'),
    (252, 254, 'Can a few comparisons fix a scale or a shape?'),
)
SUMMARIES = {
    252: 'For ten settings, nine carefully chosen comparisons suffice in the worst case under this source model. Eight can leave the scale undetermined.',
    253: 'Two dynamics can share the same resting state. In the ring family studied here, changing one site and measuring five averages separates them.',
    254: 'Reverse a triangular route in three moving laboratories. The test constrains the shape of a propagation cone under assumptions about space and relays.',
    255: 'Two designed charged rings differ by a factor of thirteen in their responses after allowing for the energy of the intervention.',
    256: 'Two probes can agree on a static reading. Changing how long the detector listens can distinguish the responses.',
    257: 'Networks with three loops can agree on a signed projector and disagree on the energy needed to add a particle.',
    258: 'One calibrated reference level distinguishes a gapless model from two rivals that pass an earlier test.',
    259: 'Counting arrivals, recording their order and testing their relative phases give different limits on what a detector can exclude.',
    260: 'A load allowed as initial data may be impossible to hold with a specified support. A four-clock comparison tests the radial model.',
    261: 'The fastest path can catch a moving receiver even while the probability of ever reaching it becomes very small.',
    262: 'For a two-direction walk, four arrival amplitudes must obey a relation independent of the speed parameter.',
    263: 'Two freely moving waves replace a prescribed detector trajectory. The distribution of their recorded meetings depends on relative rapidity.',
    264: 'In a ten-qubit model the best way to deliver seven labels changes with the reliability of the individual transfers.',
    265: 'Two paths around a small loop test whether a travelling label can remain intact when the paths interfere.',
    266: 'Under stated calibration assumptions, comparing three carriers selects a common linear clock response in the nonconstant case.',
    267: 'Position records can reveal a clock. Separate calibrations and pair comparisons test whether its readings agree across carriers.',
    268: 'A single recorded bit can require increasing calibration precision. An exact phase in a position measurement explains why.',
    269: 'For one calibrated apparatus, two ticks and eight phase settings suffice to reconstruct a joint two-qubit state.',
    270: 'Four measured durations can rule out every ordinary norm in a specified straight-motion test, even with no source coordinates.',
    271: 'A measurement can depend on the initial entropy of the apparatus as well as its dimension. Four pure levels cross a threshold that two cannot.',
    272: 'With access to just one endpoint, two forward pulse scans can constrain hidden motion under a free path law.',
    273: 'A chain can predict the ordinary echo indefinitely and still fail a different measurement at the same endpoint.',
    274: 'In a prescribed spherical spacetime, the late spacing of optical records can retain evidence of a change in mass.',
    275: 'Two repeated operations agree in their initial response and diverge later. Testing other inputs gives a finite forecast with an error bound.',
    276: 'The emission model separates errors in what leaves from errors in when it leaves. The distinction matters when comparing two descriptions.',
    277: 'Matching a finite list of history relations can leave an error in return rates. Extra weights determine whether the rule extends.',
    278: 'A decoder that reuses a partner faces a limit when an earlier reader can keep a Bell record. Fifteen settings attain the stated minimax test.',
    279: 'A five-level energy store preserves the specified stationary comparisons. Two readings can test whether the same store survived.',
    280: 'A missing outcome and a measured intermediate state can exclude a family of passive fermion models.',
    281: 'Each preparation separately can admit a Gaussian explanation at the observed rate. Four preparations can rule out a single common device.',
    282: 'An unread marker can change which Gaussian explanations fit all the observed outcomes at their actual rates.',
    283: 'A finite apparatus can return to its starting marginal while retaining correlations across successive observations.',
    284: 'The discrepancy at adjacent boundaries can be tiny. A longer record can still expose the finite source with zero false alarms.',
    285: 'Restricting the reader changes the time cost of distinguishing a finite source. A one-unit reader faces cubic scaling in the specified test.',
    286: 'A device can match every blank emission and still fail when a signal is returned through the same local interaction.',
    287: 'In the stationary model a local support test can determine an entire emission law. The study also bounds errors with imperfect data.',
    288: 'A binary calibration experiment measures how much hidden memory can interfere with distinguishing two devices.',
    289: 'Two reversible readers can supply a parity probe for testing a shared angle. Its calibration is part of the cost.',
    290: 'With a restricted control set, an arithmetic condition on the signal overlap decides whether finite perfect identification is possible.',
    291: 'A usable record must reach a reader. The model counts the clock, its hidden states and the time required for delivery.',
    292: 'When every trial must include an intervention, a signed statistic can recover what the reader would have seen without it.',
    293: 'A reversible clock holds the source, tape, lamp and copy. The model relates hidden disagreement to the resources needed for a reversal.',
    294: 'A four-position clock obeys an intermediate-time probability bound under the stated coupling and energy restrictions.',
    295: 'Four delays and one detector impose a minimum spectral width when the return probabilities vanish.',
    296: 'Ordered reversible waits can fix a shared time scale. A finite clock changes which delays can be represented exactly.',
    297: 'One emission and two smaller emissions need not count the same states. Interactions can disguise the discrepancy.',
    298: 'Without remixing between readings, coherent evolution can force a return when enough short observations match a product law.',
    299: 'A four-state apparatus can dephase four qubits while retaining much less information than a readable four-bit transcript.',
    300: 'In the specified router, the best response to an unpredictable question imposes an algebraic constraint on the possible velocities.',
    301: 'Several emission limits can hold separately and still be incompatible in a single finite body.',
    302: 'Two devices can agree on first-flash times for 141 ticks. Controlled launches can distinguish the same pair much sooner.',
    303: 'A finite reader receives a stream from a known source. At 768 packets all 70 starting labels become distinguishable within the reported error.',
    304: 'When one lossless reversal is allowed, 16 packet slots suffice for the stated handoff protocol and 15 fail.',
    305: 'Naming a starting state and preserving its most fragile correlation are different tests. An independent private timing choice improves the second guarantee.',
    306: 'With one of fourteen sites out of reach, changing phases alone can affect the best guarantee of the charged clock experiment.',
    307: 'Seven of eleven qubits can suffice where six fail. In a second model the packet occupation itself limits Bell recovery.',
    308: 'In a tuned finite ring, three bursts of visits recover a Bell partner with 92.79% probability by the deadline. Checking every tick reaches 62.20%.',
}

ENTRIES = [dict(code=f'R{n}', folder=f'Inside-R{n}', summary=summary,
                title=heading(d.ROOT / ROOT / f'Inside-R{n}/README.md'))
           for n, summary in SUMMARIES.items()]
assert sorted(n for lo, hi, _ in GROUPS for n in range(lo, hi + 1)) == list(SUMMARIES)


def documents():
    yield 'R252–R308 · What can an observer still miss?', ROOT + 'README.md'
    yield 'R252–R308 · Research narrative', ROOT + 'R252-R308.md'
    yield 'R252–R308 · Reproduction checks', ROOT + 'CHECKS.md'
    yield 'R252–R308 · Scope of the formal proofs', 'proofs/relay252.md'
    for study in reversed(ENTRIES):
        code = study['code']
        yield f"{code} · Study guide", ROOT + code + '.md'
        directory = d.ROOT / ROOT / study['folder']
        for file in sorted(directory.rglob('*.md'), key=lambda p: (p.name != 'README.md', p.as_posix())):
            yield f"{code} · {heading(file)}", file.relative_to(d.ROOT).as_posix()
