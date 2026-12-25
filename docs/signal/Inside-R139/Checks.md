[All studies](../README.md) · [Original source](../../../papers/signal-2026-12-25/Inside-R139/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Reproduce R139

[Paper](README.md) · [Interactive comparison](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R139/index.html) · [Manifest](../../../papers/signal-2026-12-25/Inside-R139/SHA256SUMS.txt) · [Verifier](../../../papers/signal-2026-12-25/Inside-R139/verify.py)

Extract to a clean directory. From Inside-R139, with Python assertions enabled, choose a command.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --lean --browser "path to Chromium executable"
~~~

Portable verification uses the Python standard library and checks file digests, internal Markdown links, math delimiters and saved dependency reports. The default adds nine Python replays using NumPy. The optional switches add Lean kernel checks and browser tests. The reference environment uses Python 3.12.14, NumPy 2.3.5, Lean 4.37.0-rc2, mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e compiled and available on LEAN_PATH, and Playwright with a Chromium executable. No network is needed once dependencies are installed. Exact text comparisons of rounded floating point numbers may depend on platform and numerical libraries. On the reference machine the full replay can take a few minutes.

## Lean scope

| File | Statements | Formal coverage |
|---|---:|---|
| [Rule](../../../papers/signal-2026-12-25/Inside-R139/Rule/Rule.lean) | 6 | Carrier factors, energy coefficient, solvability algebra, scaling and threshold inequalities |
| [Gain](../../../papers/signal-2026-12-25/Inside-R139/Gain/Gain.lean) | 11 | Calibrated ratios, two transport substitutions, upper and lower comparison inequalities, linear bound and budget implication from an overlap and finite energy |
| [Cost](../../../papers/signal-2026-12-25/Inside-R139/Readout/Cost.lean) | 9 | Finite-coordinate Cauchy bounds, capped optimization, readout probabilities and repeated coherence identities |

The 26 statements include intermediate steps. Dependencies are restricted to subsets of propext, Classical.choice and Quot.sound. [Rule log](../../../papers/signal-2026-12-25/Inside-R139/Rule/Rule-log.txt) · [Gain log](../../../papers/signal-2026-12-25/Inside-R139/Gain/Gain-log.txt) · [Cost log](../../../papers/signal-2026-12-25/Inside-R139/Readout/Cost-log.txt). Lean does not check the entire paper. In particular the differential equation estimates, integral comparisons, quantum preparation and physical interpretations are written arguments. The code and data are tested separately.

## Python runs

* [Gain](../../../papers/signal-2026-12-25/Inside-R139/Gain/check.py) evolves the limiting two-wave equations by transport and local mixing. It compares the projected response against the analytical lower bound.
* [Packets](../../../papers/signal-2026-12-25/Inside-R139/Packets/check.py) independently evolves the transverse wave equations with exact free rotations and potential kicks, different resolutions, a box change and a failed coefficient control.
* [Rule](../../../papers/signal-2026-12-25/Inside-R139/Rule/check.py) imports the two solvers and compares five exact potentials at the same calibrated weak vertices.
* [Readout](../../../papers/signal-2026-12-25/Inside-R139/Readout/check.py) computes the sharp sector budget, searches 6,561 allocations and exponentiates finite trilinear Hamiltonians with coherent and dephased sources.
* [Reference](../../../papers/signal-2026-12-25/Inside-R139/Reference/check.py) checks sign decoding and finite reference bounds.
* [Clock](../../../papers/signal-2026-12-25/Inside-R139/Clock/check.py) propagates one Hamiltonian including cursor, data and files. It tests direct evolution, bit accuracy, coherence, return, reversal and exact binomial tails.
* [Evidence](../../../papers/signal-2026-12-25/Inside-R139/Evidence/check.py) uses transcribed positions in published figures. The optional source audit needs a separately obtained copy of the linked article PDF. The default checks the calculations on the saved coordinates.
* [Floquet](../../../papers/signal-2026-12-25/Inside-R139/Floquet/check.py) solves a harmonic matching problem and checks the modes against a separate direct time evolution.
* [Curve](../../../papers/signal-2026-12-25/Inside-R139/Floquet/curve.py) reuses the direct solver for the signed readings on every cycle. [All samples](../../../papers/signal-2026-12-25/Inside-R139/Floquet/curve.txt).

Transcripts are next to each script. Browser checks at widths 320, 390, 768 and 1200 cover both sampling choices, selected signed samples, all five potentials, 24 file settings, internal links, page errors and horizontal overflow. The manifest excludes itself. The archive has a separate SHA-256 digest.
