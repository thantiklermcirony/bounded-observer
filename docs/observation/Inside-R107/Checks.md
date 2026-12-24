[All studies](../README.md) · [Original source](../../../papers/observation-2026-12-24/Inside-R107/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Reproduce R107

[Guide](README.md) · [Verifier](../../../papers/observation-2026-12-24/Inside-R107/verify.py) · [Manifest](../../../papers/observation-2026-12-24/Inside-R107/SHA256SUMS.txt) · [Lean](../../../papers/observation-2026-12-24/Inside-R107/Bridge.lean) · [Dependency report](../../../papers/observation-2026-12-24/Inside-R107/Bridge-log.txt) · [Galaxy inputs](../../../papers/observation-2026-12-24/Inside-R107/Ages/ages.csv)

Unpack the archive and run these commands from Inside-R107 with assertions enabled. After installing dependencies no network or earlier research package is required.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --browser /path/to/chromium
~~~

* Portable mode uses only standard Python to check the manifest, local Markdown targets, basic math delimiters and the saved Lean dependency summary.
* The default also replays eight scripts and compares each transcript. Reference versions are Python 3.12, NumPy 2.3.5 and SymPy 1.14.0. Floating-point library differences may alter the last digits. Inspect the computations if transcripts differ.
* Lean mode adds a fresh compilation with warnings as errors. Use Lean 4.37.0-rc2 with mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and its dependencies on LEAN_PATH.
* Browser mode needs Playwright and a local Chromium-family executable. The verifier compares the calculated ratios, minimum factor, two decisions and tolerance warnings across 380 settings at four viewport widths. It also tests resets and the local navigation links. Lean and browser options may be combined.

## Formal scope

The 22 declarations print their dependencies. Only propext, Classical.choice and Quot.sound are allowed. None imports the experimental findings as evidence.

| Lean statements | Steps checked |
|---|---|
| common_gain, straight, turn_identity, turn_score, turn_gap | Common scale cancellation, affine case and the robust positive lower gap given the squared relations and convex sign |
| bin_rule, decision_band, finite_budget | Conversion of the square-root decision to rational comparisons, threshold separation and probability arithmetic |
| backreaction, pressure | Algebraic consequences of the stated log perturbations and stress estimates |
| calibration, additive, cross_ratio, scale_blind | Cancellation in a gain-modulated kernel, ordered differences and the four-point identity |
| quadratic_record, source_ambiguity, energy_sign | Invariant of a quadratic and the effective violation of the null energy condition on a stated interval |
| age_interval, running_max_bound | Pairwise necessity and feasibility algebra for interval tests |
| chord_minimax | Given a minorant with bounded gap and a supporting chord witnessing the largest excursion, the uniform error certificate for any indexed family of such chord constraints |
| three_readings, strong_flag | Identity and separation behind the second register |

The proof of existence of the finite envelope, smooth scalar construction, field theory, measurement model, dynamical equations, pulse and spectral bounds, operator estimates and identification of observables are written arguments. The formal checks do not establish those premises, an experimental success probability, physical closure or priority.

## Audit trail

| Replay | What it checks |
|---|---|
| [Reader](../../../papers/observation-2026-12-24/Inside-R107/Reader/check.py) · [results](../../../papers/observation-2026-12-24/Inside-R107/Reader/results.txt) | Rational scale, signal, energy, timing and error budgets. Small pointer simulations and a template grid supplement the analytic inequalities. |
| [Matter](../../../papers/observation-2026-12-24/Inside-R107/Reader/matter.py) · [results](../../../papers/observation-2026-12-24/Inside-R107/Reader/matter.txt) | Symbolic Friedmann, conservation and scalar identities. Threshold for the second bit. |
| [Envelope](../../../papers/observation-2026-12-24/Inside-R107/Reader/envelope.py) · [results](../../../papers/observation-2026-12-24/Inside-R107/Reader/envelope.txt) | Independent exact chord and lower-hull algorithms on 3,381 records, including irregular times. |
| [Vacuum](../../../papers/observation-2026-12-24/Inside-R107/Vacuum/check.py) · [results](../../../papers/observation-2026-12-24/Inside-R107/Vacuum/results.txt) | Rational control of special pulses, signal, dephasing, finite spatial size and field energy in a driven problem. |
| [Calibration](../../../papers/observation-2026-12-24/Inside-R107/Calibration/check.py) · [results](../../../papers/observation-2026-12-24/Inside-R107/Calibration/results.txt) | Synthetic kernel identities, clock degeneracy and interval error bounds. |
| [Clock](../../../papers/observation-2026-12-24/Inside-R107/Clock/check.py) · [results](../../../papers/observation-2026-12-24/Inside-R107/Clock/results.txt) | Integer and rational truncation and energy budgets for an alternative two-dial protocol and simulated source. |
| [Loading](../../../papers/observation-2026-12-24/Inside-R107/Loading/check.py) · [results](../../../papers/observation-2026-12-24/Inside-R107/Loading/results.txt) | Bounds, finite radial profiles, classical evolutions and an ideal Gaussian noise example. |
| [Ages](../../../papers/observation-2026-12-24/Inside-R107/Ages/check.py) · [results](../../../papers/observation-2026-12-24/Inside-R107/Ages/results.txt) | Exact interval optimization on the two stellar calibrations in [Table 4](https://arxiv.org/pdf/1201.3609#page=22). No covariance likelihood or extra pooled data. |

The internal manifest excludes itself. A separate checksum and clean unpacked replay are kept alongside the archive. A checksum detects changes relative to its manifest. It provides no scientific validation.
