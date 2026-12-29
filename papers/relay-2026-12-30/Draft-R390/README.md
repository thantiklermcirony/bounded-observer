# R390 · What can an observer discover from one end?

**Daniel John Murray · The Bounded Observer · 29 December 2026 · Research draft**

Start with [the six-site reconstruction and finite test](Six.md). Four observers infer the wiring between their accessible sites in a model. Two networks differ only in the sign of one interaction in the hidden middle. A single observer can distinguish those two candidates by comparing two copies twice at one leaf. The power of the comparison depends on the physical preparation, controls and clock available.

## A route through the arguments

| Study | Result within the model | Main limitation |
|---|---|---|
| [A hidden source](Source.md) | Matching all grid histories of the varying R389 signal forces a cyclic spectrum. At four readings per period an ordinary visible swap needs at least four auxiliary levels. | The exact bound uses all histories on a regular grid and a specified projective update. Two triples alone cannot force it. |
| [An autonomous reader](Inside.md) | One fixed finite device can interrogate unknown, continuously moving sources at scheduled intervals and retain the recorded answers for repeated inspection. | Requires a prepared packet, memory, engineered interactions and a relative clock calibration. |
| [The cost of a reliable record](Price.md) | For a calibrated family of sources, the necessary and sufficient energy range grows as the inverse square root of the allowed probability error. | Requires success on specified inputs and both drifts over a nonzero window. A single tracial statistic can be much cheaper to imitate. |
| [Hidden delays](Alias.md) | One count stream can conceal the spectrum. Comparing several streams can reveal both motion and the clock law in specified families. | The discrete implementation uses prepared gap tapes. Continuous recovery assumes finite-state Markov clocks coupled to reservoirs and exact order probabilities. |
| [How far apart?](Range.md) | Intervening at one site changes a correlation at another. With the bond rank condition the leading order recovers shortest path length. | Commuting bonds can hide links. This gives interaction distance, with no universal light speed. |
| [Permanent local contacts](Permanent.md) | Static contacts and one local pointer replace timed intermediate operations. Reciprocal tests yield clock ratios. An oriented contact resolves global sign in the specified trees. | Provides two copies and calibrated local operations. Reconstructing a tree assumes a tree and additional restrictions on the interactions. |
| [Two hidden junctions](Six.md) | Exact reconstruction on two examples and a separate 1,000-trial decision bound for the specified rivals. | Synthetic coefficients and theoretical probabilities. No laboratory trial or independent review is claimed. |

These results do not derive the existence of the matter, clocks, or network used in the experiments. They locate specific places where a missing physical resource changes what the observer can infer.

## What is checked

[Record.lean](Record.lean) checks six statements including conservation, the slope identity and the lower bound for a stable pointer under two drifts. [Lag.lean](Lag.lean) checks four statements about the first change of two powers under opposite perturbations. [Record report](Record-log.txt) · [Lag report](Lag-log.txt). The physical realizations, finite Fourier clock bounds, reconstruction theorems, spectral arguments and error interpretation are written proofs. The Lean files cover selected arguments only.

| Check | Saved result |
|---|---|
| [Source, mixer and rank certificates](source.py) | [Report](source.txt) |
| [Autonomous reader and small simulations](inside.py) | [Report](inside.txt) |
| [Discrete and continuous clock comparisons](alias.py) | [Report](alias.txt) |
| [Graph and signed trees](rangecheck.py) | [Report](rangecheck.txt) |
| [Permanent contact coefficients](permanent.py) | [Report](permanent.txt) |
| [Inverse experiment](recover.py) | [Report](recover.txt) |
| [Finite probability and error certificate](finite.py) | [Report](finite.txt) |

## Reproduce

Extract the full archive and keep the folders Draft-R362, Draft-R365, Draft-R366, Draft-R370, Draft-R376, Draft-R383, Draft-R388 and Draft-R389 alongside this one. Use Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2 with assertions enabled. Use the [pinned formal environment](../Draft-R383/README.md) for the third command. From Draft-R390 run

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL
~~~

[Verifier](verify.py) · [Manifest](SHA256SUMS.txt). The first command checks saved file digests, dependency reports and relative document links. The second repeats all seven calculations. The third also recompiles both modules with warnings as errors in a clean temporary build directory. The historical kernel digest is an environment check. Both modules depend only on Mathlib.
