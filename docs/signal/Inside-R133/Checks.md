[All studies](../README.md) · [Original source](../../../papers/signal-2026-12-25/Inside-R133/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Reproduce R133

[Overview](README.md) · [Interactive page](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R133/index.html) · [Verifier](../../../papers/signal-2026-12-25/Inside-R133/verify.py) · [Manifest](../../../papers/signal-2026-12-25/Inside-R133/SHA256SUMS.txt)

Extract the complete package to a clean folder. Run from Inside-R133 with Python assertions enabled.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --lean --browser "path to Chromium executable"
~~~

Portable mode checks local Markdown links, SHA-256 digests and the saved dependency reports. The default adds eleven standard-library Python calculations against their saved output. The third command recompiles the eight Lean files with warnings treated as errors. The fourth adds interactive tests at widths 320, 390, 768 and 1200 using Python Playwright and a local Chromium-family browser. No other edition or remote data is required.

Reference environment is Python 3.12.14, Lean 4.37.0-rc2 and compiled mathlib at revision 6ab08a033f29692d52a38863426c26b85ddbd89e available via LEAN_PATH. Floating diagnostics can depend on the host math library. The exact rational calculations and proofs are distinct from them.

| Source | Printed reports | Formal scope |
|---|---:|---|
| [Bridge](../../../papers/signal-2026-12-25/Inside-R133/Bridge/Bridge.lean) | 11 | Inverse differentiation, proportional increments, derivative stability, rescaling and examples |
| [Swap](../../../papers/signal-2026-12-25/Inside-R133/Swap/Swap.lean) | 17 | Charge accounting, comparison, finite separation, parity obstruction and ordered means |
| [Clock](../../../papers/signal-2026-12-25/Inside-R133/Clock/Clock.lean) | 20 | Derivative calibration algebra, cubic readings, error, probability and power bounds |
| [Floor](../../../papers/signal-2026-12-25/Inside-R133/Floor/Floor.lean) | 11 | A recurrent walk forces a nonnegative superharmonic sequence to be constant, quantitative version and quadratic orbit |
| [Composition](../../../papers/signal-2026-12-25/Inside-R133/Composition/Composition.lean) | 15 | Cost comparisons, quadratic implication, finite error, separation and counterexample arithmetic |
| [Blind](../../../papers/signal-2026-12-25/Inside-R133/Blind/Blind.lean) | 24 | Exchange relations, auxiliary levels, residue tests, reconstruction and uncertainty bounds |
| [Writer](../../../papers/signal-2026-12-25/Inside-R133/Writer/Writer.lean) | 13 | Conversion and supply, pulse derivative and endpoint, clock slopes, pointwise equivalence, constancy on rectangles and exact example |
| [Echo](../../../papers/signal-2026-12-25/Inside-R133/Echo/Echo.lean) | 7 | Geometric remainder, displacement bounds and low-order potentials |
| **Total** | **118** | Printed theorem dependencies across eight files |

The reports are checked against the declared names. The only admitted dependencies in these reports are subsets of propext, Classical.choice and Quot.sound. Counted statements include supporting algebra. The phase filter identity and its concrete recurrence proof, graph and determinant arguments, finite-window extension of the Montel argument, clock model, physical accessibility and reconstruction from sampled data are not fully formalized. The documents identify the assumptions and counterexamples. Passing a check does not establish those premises in nature.

The [IDA reanalysis](Return/README.md) uses aggregate counts in the offline run. An optional **python -B Return/check.py --fetch** rechecks the two public CSV files against pinned digests and recomputes the counts. This is an exploratory reuse of Dupre and Ball's study. The [first study calculation](Return/First.md) and [repeated-visit procedure](Timing/README.md) have software tests and written derivations only. No clinical validation is implied. Both HTML labs are included in the browser replay.

The writer's pulse, inverse criterion on connected domains, continuous composition, stock interpretation, quantum transport and experimental interpretation require the written arguments beyond the individual Lean lemmas.
