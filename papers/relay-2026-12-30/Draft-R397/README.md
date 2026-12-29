# From two questions to a law for a whole network

**Daniel John Murray · Bounded Observer R397 · 30 December 2026 · Local research draft**

[Programme overview](../Where-we-stand-R397.md) · [Previous study](../Draft-R396/README.md) · [Verification](verify.py)

Three binary questions are asked twice. For either of two possible devices, each answer changes half the time and any particular pair changes together three times in sixteen. In one device **all three can never change together**. In the other this happens **once in sixteen trials on average**. The distinction is a sign around a loop. In the model it also determines whether an irreducible realization has dimension 16 or 32, and whether it has three or four distinct energies.

The assumptions are consequential. We start in finite complex quantum mechanics with specified measurement rules, time and a fixed unknown generator. Exact timing, self-interruption and pair tests select a narrow family of motions. No spatial dimension, lattice, decomposition into sites or maximum energy is stipulated. We derive a description of the motion for that family. We have yet to explain the physical origin of those records.

## The more general result

Start here for the least restrictive version. [A test using at most six binary answers per setting](Order.md) decides an algebraic condition from exact chronological record probabilities with a tracial input. [What a pass forces](Spectrum.md) proves the corresponding quadratic representation, derives the energy counts and shows how interruptions can recover the direction of an overlap. [Several frequencies and failures](Tones.md) gives a sufficient condition and two counterexamples at its first possible failure. These papers allow more than one frequency and do not assume a known dimension or spatial metric. The general test can require arbitrarily many settings and is sensitive to exact ranks. It also allows direct double reversals.

## Reading order

1. [What can change together?](Changes.md) gives the prediction, its proof, the count test for energy and what joint records miss.
2. [Which pairs fit one motion?](Network.md) establishes a necessary and sufficient matrix test for a single irreducible block. The fields of view are compatible only if their pair data fit together.
3. [Which generator fits?](Quadratic.md) removes the extra symbols used in the calculation and determines component sizes, allowed orientations and centered energy counts. [Ten explicit blocks](blocks.txt) are built and tested in [blocks.py](blocks.py).
4. [One constant contact](Loop.md) gives a different experiment for the same triangle and a separation argument for any finite list of different joint change laws. A short run can fail badly.

For the assumptions and derivation, start with [two questions](Pair.md), [classification of a pair](Classes.md) and [a family hidden from one question](Family.md). These explain which measured quantities are inputs and which comparisons have been left for a separate check. The single fixed generator takes the place of the externally selected drives in [R396](../Draft-R396/Fringes.md).

## What the observer must be able to do

* [One constant coupling](Meter.md) recovers a pair invariant to prescribed precision. [Three register states](Three.md) suffice to distinguish the extreme cases in the average, with a finite-duration error bound.
* [Two memories and an internal clock](Example.md) implement an interruption on five endpoint examples. [A clock for a finite record](Clock.md) bounds errors of a prescribed sequence with stated hardware and speed conditions.
* [One continuing history](Tape.md) explains when a command sequence can replace independent launches in the limit. One such history may sample just one of several possible components. The finite clock does not implement the entire infinite schedule.

## What was checked

| Lean source | Named reports | Scope |
|---|---:|---|
| [Witness](Witness.lean) | 24 | Branch algebra for an interrupted question |
| [Algebra](Algebra.lean) | 18 | Single-sign identities and normal form |
| [Center](Center.lean) | 18 | Central square for two questions |
| [Joint](Joint.lean) | 25 | Joint changes and parity identities with a supplied harmonic form |
| [Network](Network.lean) | 33 | Conservation and centrality given the lifted anticommutators and derivation |
| [Order](Order.lean) | 7 | Ring identities used to test triples from chronological records |
| [Meter](Meter.lean) | 26 | Pauli square, decoding and scalar bounds |

These are **151 supporting statements**. The finite decision argument, general reconstruction, passage back to the physical algebra, dimension, determinant and partition function formulas, schedule arguments, clock and measurement estimates remain written mathematics for independent review. The calculations exercise explicit models and counterexamples. None constitutes experimental data. This work does not derive physical particles, common spacetime, gravity, the origins of life or consciousness.

## Replay

Extract the whole edition, keeping the sibling folders and the programme overview. From this folder run the following commands in a trusted environment.

```text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL
```

[The verifier](verify.py) first checks [file digests](SHA256SUMS.txt), internal links and the declared Lean reports. The second command adds 12 synthetic calculations with single-threaded numerical libraries. Each Python source has a same-name text log. For example, [the network script](network.py) checks [seven networks at seven delays](network.txt). The last command recompiles all seven Lean files with warnings as errors and compares each named report. Each Lean file has a corresponding log with the suffix -log.txt.

The reference environment used Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Exact text comparisons may be sensitive to platforms and library builds. Use an already built checkout of the [formal project](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal) at Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. The verifier checks the pins and kernel sources. No network fetch is part of the calculation.
