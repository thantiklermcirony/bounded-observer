# What was checked?

[Guide](README.md) · [Paper](Inside-ports.pdf) · [Typesetting source](Paper.tex) · [Build script](print_paper.py) · [Verifier](verify.py)

## Where the formal result begins

The integrated statement is [Lines.select](Lines.lean). It takes a nonempty set of transition frequencies for each comparison with a reference label. A successful reading at a given time means all frequencies of a comparison agree with the measured phase modulo integers, and all the R33 word tests have a common finite gain at that time. The gains and phase tables may differ between stops. The theorem gives an equivalence with one common slope multiplying each log probability ratio, with no remaining integer ambiguity.

The physical interpretation requires positive normalized probabilities. Lean’s real logarithm is total. The proof of how a physical channel and faithful shared state give the phase tests, the passage to supported matrix elements, the operator commutant, and the entropy and locality interpretations are written arguments. The named statements do not certify those assumptions about the world.

| Lean source and compiler reports | Count | Scope |
|---|---:|---|
| [Gain](Gain.lean) · [log](Gain-log.txt), [Turns](Turns.lean) · [log](Turns-log.txt), [TimeLaw](TimeLaw.lean) · [log](TimeLaw-log.txt), [Orbit](Orbit.lean) · [log](Orbit-log.txt) | 20 | Unchanged R33 dependencies. Scalar comparisons, additive tests and the single-stop phase theorem |
| [Motion](Motion.lean) · [log](Motion-log.txt) | 3 | Arithmetic of rationally independent times, uniqueness and the frequency-list version |
| [Schedule](Schedule.lean) · [log](Schedule-log.txt) | 3 | Independence of the actual square-root schedule and application to the frequency-list law |
| [Lines](Lines.lean) · [log](Lines-log.txt) | 3 | Transition sets and the combined equivalence at three arbitrary independent times and the specified schedule |
| [OneStop](OneStop.lean) · [log](OneStop-log.txt) | 4 | Chord inequality, finite average and optimal one-stop bound given the measured-component inequality |
| [Witness](Witness.lean) · [log](Witness-log.txt) | 5 | Uniform three-sine certificate, parity variance and the failure bound given the spectral reduction |
| [Lifts](Lifts.lean) · [log](Lifts-log.txt) | 3 | Arithmetic for the local bandwidth gap and common mean once the support witnesses are supplied |
| [Spread](Spread.lean) · [log](Spread-log.txt) | 5 | Global quadratic bound on cosine from the derivative signs, its finite average and minimization of the angle squared |
| [Overlap](Overlap.lean) · [log](Overlap-log.txt) | 5 | Symmetric Gram quadratic bound, the row and weight arithmetic, score of four equal magnitudes and the midpoint interval. The reduction from a channel and gate construction are written arguments. |

No theorem in this package uses an axiom outside propext, Classical.choice and Quot.sound. The verifier builds the imports into a fresh temporary directory with warnings treated as errors and compares axiom reports. The mathematical interpretation of an experiment is outside that check.

## Calculations and controls

| Calculation | Evidence |
|---|---|
| [Stops](motion.py) · [transcript](motion.txt) | False positive, six-bit drifting clock, entangled input under a noncommuting two-qubit generator with an independent mixed helper |
| [Ports](local_cost.py) · [transcript](local_cost.txt) | Exact conditional moments and Fourier magnitudes, opposite halfway signs, local support checks and 1,944 two-port examples |
| [Parity](parity.py) · [transcript](parity.txt) | Weighted generator residual, pair control, direct diagonalization and full Pauli check of the broad hidden alternative, auxiliary reset-inclusive statistics |
| [One stop](one_stop.py) · [transcript](one_stop.txt) | Bound and attainment, 240 seeded dense controls at four settings each, six broad controls, exact binomial tail calculations |
| [Detector](readout.py) · [transcript](readout.txt) | 64-state preparation and inverse measurement, 201 checks of coefficient inference and exact decision inequalities |
| [Variance](variance.py) · [transcript](variance.txt) | Exact-attainment construction checked numerically at 1,010 parameter choices, 320 random control readings, inversion and sampling tails |
| [Overlap](overlap.py) · [transcript](overlap.txt) | Direct five-qubit preparation and verification, 205 Gram matrices and matching gates, 615 noisy or unitary controls, hidden and disclosed choices and two binomial tails |

Counts include related cases. All state evolutions are numerical, with tolerances visible in the source. The local cost controls and sampling tails use rational arithmetic. The statistics assume independent, identically distributed trials at the specified settings. No data are imported from a physical apparatus.

## Environment and reproduction

Python 3.12, NumPy 2.3.5, Lean v4.37.0-rc2 and [Mathlib at 6ab08a03](https://github.com/leanprover-community/mathlib4/tree/6ab08a033f29692d52a38863426c26b85ddbd89e). Make the compiled libraries and dependencies available on LEAN_PATH. Use an unmodified extraction with the original line endings. Last digits in floating-point transcripts may vary across platforms.

Rebuild the paper separately with pdfLaTeX, ReportLab and pypdf by running `python -B print_paper.py`. The default target lies outside the checked directory. The [interactive experiment](index.html) runs offline.
