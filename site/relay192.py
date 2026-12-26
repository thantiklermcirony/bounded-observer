"""Reading order and discovery sources for the 26 December study collection."""
import re
import discovery as d

ROOT = 'papers/relay-2026-12-26/'
GROUPS = (
    (233, 236, 'Which gravity law can moving observers test?'),
    (230, 232, 'How does the choice of clock change the answer?'),
    (226, 229, 'What can matter record about spacetime?'),
    (222, 225, 'Can measurements select a geometry?'),
    (218, 221, 'How much can a physical recorder learn?'),
    (214, 217, 'Can a moving clock hold together and still be read?'),
    (210, 213, 'When do interactions reveal different speeds?'),
    (206, 209, 'How much of the laboratory must be included?'),
    (202, 205, 'Which signals can hide from a single instrument?'),
    (199, 201, 'What fixes the energy law of a particle?'),
    (195, 198, 'Does a stable clock imply a common speed?'),
    (192, 194, 'Can observers recover geometry by comparing records?'),
)
SUMMARIES = {
    192: "In a finite coherent model, two currents whose order matters can fix the Lorentz form of admissible frame comparisons.",
    193: "Thirteen settings in three dimensions align the geometry of connected sectors under the proposed interaction and calibration assumptions.",
    194: "A four-level battery that pays on every success at a 50% success rate must shift at least one threshold probability by one part in fourteen or more.",
    195: "One slope can hide two different limiting speeds in the spectral comparison. A second slope exposes the exchange.",
    196: "A working clock can be protected even when a cheaper way to carry its message exists. Emission of a wave gives a different test.",
    197: "In an analytic model, exact energies at low momentum can constrain radiation when the clock reaches the threshold for emission.",
    198: "Four momentum choices suffice to recover the three-dimensional speed geometry within a given family. Small momenta make the reconstruction less accurate.",
    199: "A field can accurately record a charge’s velocity even when no member of the proposed relativistic family fits the energy law.",
    200: "In a smooth class, preserving the leading distinction between nearby motions during a collision selects a relativistic square root.",
    201: "A finite propagation range and probability conservation can select the usual energy law within the candidate family. Extra modes can remain hidden.",
    202: "A new reaction can leave every reading at one source unchanged. A second source exposes the change in an exact example.",
    203: "A signal can move too fast for a stable laboratory to follow it. Compare the bounds on signals and clocks in a two-field model.",
    204: "Removing a detector setting leaves all 48 best pair scores unchanged in a reanalysis of published qubit data. A predicted score for mixtures changes sharply.",
    205: "Two fields may share the same spectrum. Fix a wave packet and a spin component to count how many independent responses remain.",
    206: "In a relativistic model, how many particles each independent reader needs to learn a bit depends on the range of relative motions.",
    207: "A third particle can give an internal direction to an experiment that would miss part of the collision law with an isolated pair.",
    208: "A known link between probe energy and coupling helps separate the stopping time from the dynamics in a quantum model.",
    209: "Under additional field and locality assumptions, finite capacity in a bounded room limits the number of independent light species.",
    210: "A detector can absorb a balancing charge. Requiring strict localization and a hard energy cap on every outcome can prevent preparation from vacuum.",
    211: "Two instruments miss a directional effect in an example where adding a third can change the point-limit reading by a factor of 256.",
    212: "Two motions agree on energy, stress and propagation speed. Reversing a gradient exposes their different deflections.",
    213: "A travelling pulse can reveal that two interacting fields have different limiting speeds. The test requires calibrated detectors.",
    214: "A field at the end of a linear chain can reveal the propagation laws and coupling magnitudes of hidden fields.",
    215: "Two bound fields can share a bit while exchanging charge and allowing disturbances to travel at different speeds.",
    216: "In an interacting model, one charge budget for minimum-cost records over the entire range of motion selects a shared geometry.",
    217: "Self-attraction can keep the clock together at unequal speeds. Requiring every field to convey a readable round trip puts a stronger limit on motion.",
    218: "Twenty-one measurements recover two coupled fields in a specified family. A hidden third field can agree on all 21. One carefully chosen integral can check for this ambiguity.",
    219: "A classical recorder pushes on the waves it measures. Its stored history can still reveal their propagation laws in the experiment’s own units.",
    220: "In the short-time limit of a three-link model, retaining the arriving wave shape raises decision accuracy from 69.68% to 89.34%.",
    221: "An internal clock can run a quantum reader and leave a separate decision available for a prescribed finite time.",
    222: "An identical counterweight can make two rival motion laws pass the same test. Sharing the recoil reveals the difference in the model.",
    223: "A tetrahedral range of velocities can mimic relativistic motion along a line. The distinction depends on which changes of motion are allowed.",
    224: "Requiring the detector’s own material to appear in a local response can exclude the tetrahedral rival under explicit collision and causal assumptions.",
    225: "A proposed sign test on a response and its frequency spectrum selects a Lorentz interval up to scale under spanning and regularity conditions.",
    226: "With Einstein gravity assumed, a counted material stream can distinguish clocks that agree on the directions of signals and two wave records.",
    227: "In a coupled model, one wave counts ticks and thirteen others write marks. The marks recover changes in elapsed time per tick.",
    228: "Changing the starting motion of waves can disguise the law of gravity while their total energy stays fixed.",
    229: "Allowing the expansion to vary across the room exposes curvature information missing from uniform histories.",
    230: "Giving each falling clock equal weight differs from giving each volume equal weight. The energy bound in the first comparison restricts a class of gravity equations.",
    231: "An alternative gravity law can require less energy than the clocks themselves carry. Adding ordinary matter cannot repair the deficit.",
    232: "Two geometries give identical readings on density clocks in an example. Light and a transverse ruler resolve the ambiguity.",
    233: "Six independent pressure changes at fixed spatial data and consistency across nearby slices lead to the Einstein form under local recovery assumptions.",
    234: "Demanding reliable energy totals for regions chosen after recording the geometry can select the Einstein energy expression up to two constants.",
    235: "A clock comparison must control errors on the scale of the squared route size in the proposed test. Rapid waves can escape finite sampling.",
    236: "In a reduced quantum model, the detector’s phase records which wave was present. At fixed sensitivity and bounded energy density the required action scales as the square of the wave number.",
}


def heading(path):
    page = path.read_text(encoding='utf-8-sig')
    heading = re.search(r'^#\s+(.+)$', page, re.M)
    return re.sub(r'^R\d+ · ', '', heading[1]) if heading else path.stem


ENTRIES = [dict(code=f'R{n}', folder=f'Inside-R{n}', summary=summary,
                title=heading(d.ROOT / ROOT / f'Inside-R{n}/README.md'))
           for n, summary in SUMMARIES.items()]
assert sorted(n for lo, hi, _ in GROUPS for n in range(lo, hi + 1)) == list(SUMMARIES)


def documents():
    yield "R192–R236 · Geometry, matter and gravity", ROOT + 'README.md'
    yield "R192–R236 · Scope of the formal proofs", 'proofs/relay192.md'
    for study in reversed(ENTRIES):
        code = study['code']
        yield f"{code} · Study guide", ROOT + code + '.md'
        directory = d.ROOT / ROOT / study['folder']
        for file in sorted(directory.rglob('*.md'), key=lambda p: (p.name != 'README.md', p.as_posix())):
            yield f"{code} · {heading(file)}", file.relative_to(d.ROOT).as_posix()
