# How many readings reveal quantum memory?

**Daniel John Murray · Bounded Observer R407 · 30 December 2026 · AI-assisted local research draft**

[Seven-page paper](Snapshots.pdf) · [Programme overview](../Where-we-stand-R407.md) · [Four-time design](Design.md) · [Prior work](Context.md) · [Replay](../R407-replay.txt) · [Earlier results](../Draft-R406/README.md)

Imagine getting a complete description of what a qubit does at any three instants you choose. Every triple fits a model where the qubit travels on and the apparatus saves only classical notes. Pick the right four instants together and **no** such common explanation works. There is an explicit construction at every finite order. For a closed finite device, give the same reader enough time and only two instants will eventually suffice.

## Read in order

| Manuscript | What to check | Calculation and transcript |
| --- | --- | --- |
| [Hierarchy](Hierarchy.md) | Allowed hidden record, parent measurements, simulator for every shorter tuple and an exclusion inequality | [Source](hierarchy.py) · [Log](hierarchy.txt) |
| [Clock](Clock.md) | One Hamiltonian over a whole interval. Two routes to the entire half-line and a finite closed obstruction | [Joint Hamiltonian](dilation.py) · [Log](dilation.txt) |
| [Contrast](Contrast.md) | Exact classical ceiling from the first displacement and later equatorial contrasts. An explicit tree attains it | [Source](contrast.py) · [Log](contrast.txt) |
| [Design](Design.md) | Four-time binary decision with an explicit calibration budget. All error rates are prospective | [Source](design.py) · [Log](design.txt) |
| [Recurrence](Recurrence.md) | A late Bell return constrains every earlier tuple in all finite visible dimensions. A counterexample limits the distance measure | [Source](recurrence.py) · [Log](recurrence.txt) |
| [Rotor](Rotor.md) | A rotating direction lowers the closed finite implementation cost. A finite open implementation has a fixed dimension, with rates and waits that depend on order | [Source](rotor.py) · [Log](rotor.txt) |
| [Costs](Costs.md) | Matching logarithmic growth for a specified survival switch. General optimality remains open | [Source](clocks.py) · [Log](clocks.txt) |

[Context](Context.md) credits earlier work and lists questions for review. The inequality for one selected tuple and the existence of simulators for all smaller tuples are two separate results. A violation in a lab would directly test the former. The latter is proved here for the constructed trajectories. A different device requires its own calibration or argument.

## Reproduce

Run `python -B verify.py --numeric` here with assertions enabled. Add `--lean PATH` for the pinned formal project with built dependencies. The local replay used Python 3.11.9, NumPy 2.3.3, a single BLAS thread, Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. Last digits may depend on the numerical libraries. [The verifier](verify.py) checks local links, file digests and named Lean declarations. [Paper source](paper_source.py) uses ReportLab, Cambria and Calibri. Rebuild it in a copy with the font directory as the first argument.

* [Threshold.lean](Threshold.lean) and [its report](Threshold-log.txt) cover the planar generator sum and response, strict reciprocal thresholds, a positive rotor margin, the derivative numerator identity and the scalar recurrence implication.
* [Four.lean](Four.lean) and [its report](Four-log.txt) verify the polynomial majorant, three-axis moments, branch inequality and aggregation to the classical probability ceiling.

The instrument, dilation, spectral and resource arguments are written mathematics. These ten supporting statements do not formally verify the full paper. The calculations are synthetic. No physical experiment, independent acceptance, priority or completion of the overall programme is claimed.
