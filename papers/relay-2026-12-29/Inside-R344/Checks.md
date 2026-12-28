# Reproducing R344

[Guide](README.md) · [Programme](Overview.md) · [File digests](SHA256SUMS.txt) · [Original data sources](../Inside-R341/Sources.md)

Extract the whole study. Keep Inside-R341, Inside-R342, Inside-R343 and Two-copies-R343 beside Inside-R344. Leave the pinned inputs unchanged. Use Python 3.11 with assertions enabled. These are offline checks after the dependencies are installed. The HTML comparison can be opened directly.

| Command from Inside-R344 unless otherwise stated | Coverage |
|---|---|
| **python -B verify.py --portable** | Standard library. File digests and local links, stored Lean reports, reference depth and exchange calculations, orientation, cycle, trial bounds, local schedules and the two additional small-subsystem studies. |
| **python -B verify.py** | Adds direct numerical calculations with NumPy. Reference environment Python 3.11.9 and NumPy 2.3.3. |
| **python -B verify.py --browser PATH** | Adds the offline comparison at nine widths with Playwright and a Chromium executable at PATH. Optionally set BROWSER_PYTHON to a separate Python executable with NumPy and Playwright. The browser replay used Python 3.12 and Edge. |
| **lake env python -B PATH/verify.py --lean** | Run in the [formal project](https://github.com/thantiklermcirony/bounded-observer/tree/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/one-law-2026-12-17/formal) with the pinned Mathlib built and PATH replaced by the absolute Inside-R344 directory. Adds all seven Lean files, warnings as errors, comparing every printed dependency report. |

The reference toolchain is Lean 4.37.0-rc2, Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. A saved report checks what was recorded. Run Lean to rebuild the proofs. The distribution includes the sources, test material and logs. It requires a separately installed Lean environment. File hashes check byte consistency. A local manifest alone cannot establish authorship.

## Exactly what Lean covers

| Source | Statements | Checked part |
|---|---:|---|
| [Rewire](Rewire.lean) · [log](Rewire-log.txt) | 7 | One two-label block, both outcomes and the condition on a diagonal wire. |
| [Marginal](Marginal.lean) · [log](Marginal-log.txt) | 10 | Scalar contrasts, feasible mixing, pair cancellation and strict three-site separation. |
| [Coherent](Coherent.lean) · [log](Coherent-log.txt) | 8 | Matrix interference identities for two pointer paths. |
| [Filter](Filter.lean) · [log](Filter-log.txt) | 5 | Phase filtering and the two extremes. |
| [Moments](Moments.lean) · [log](Moments-log.txt) | 10 | Moment uniqueness, union size, marked node and score algebra. |
| [Contact](Contact.lean) · [log](Contact-log.txt) | 8 | Two-component calibration and contrast identities. |
| [Echo](Echo.lean) · [log](Echo-log.txt) | 7 | Root-of-unity obstruction and the threshold counterexample. |

These 55 statements support larger paper arguments. The full apparatus, the many-copy contraction, physical reductions, exact steering cost, noise model, schedules and interpretation of the experimental curve are outside the combined scope of those statements.

## Reproduction map

| Calculation | Report | Role |
|---|---|---|
| [Depth](../Inside-R343/depth.py) and [exchange](../Two-copies-R343/pair.py) | [Depth](../Inside-R343/depth.txt) and [exchange](../Two-copies-R343/pair.txt) | Earlier input bounds and an alternative comparison. |
| [Wiring](rewire.py) | [442 examples](rewire.txt) | Direct matrix tests through four copies. The proof for all copies is in [Rewire](Rewire.md). |
| [Small inputs](small.py) and [binary strings](strings.py) | [Three-spin gap](small.txt) and [joint events](strings.txt) | Integer support checks, exact binomial tails, interval feasibility and cancellation tests. |
| [Orientation](orientation.py) | [Directed bounds](orientation.txt) | Rational enclosures from all 122 rows, carrying angle and printed error allowances. |
| [Pointer](flag.py) and [cycle](cycle.py) | [Matrix replay](flag.txt) and [cycle bounds](cycle.txt) | Compare step sizes, mode recovery and the short-period failure. |
| [Encounter](contact.py) | [Calibration and resonance](contact.txt) | Floating-point validation of sample channels, rotations and 4,385 short-period ratios. |
| [Uncertainty](robust.py) | [Rational bounds](robust.txt) | Checks the numerical implications of the independent-trial and calibration premises. |
| [Locality](local.py) | [Schedules and counts](local.txt) | Finite tree enumeration, logical circuits, interference and a travelling register. |
| [Browser](check_view.py) | [Browser replay](view.txt) | Compares chart data to the simulated matrices, exercises the two cycles and checks navigation. |

All new measurements here are proposals. The printed curves were already used in earlier studies. Reusing them tests derivations and possible alternative explanations. It does not generate independent evidence.
