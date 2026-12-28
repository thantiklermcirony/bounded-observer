# Reproduce R342

[Guide](README.md) · [Proofs](Clock.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Extract the complete archive. Keep Inside-R341 and Inside-R342 side by side. Run the following from Inside-R342 with assertions enabled. The scripts work offline. The reference numerical environment is Python 3.11.9 and NumPy 2.3.3. The published data and licenses remain with the unchanged [reference study](../Inside-R341/Sources.md).

* **python -B verify.py --portable** uses the standard library. It checks hashes, links, formula delimiters, stored axiom reports and the [preceding interval certificate](../Inside-R341/cert.py). It reruns the error and harmonic bounds.
* **python -B verify.py** adds all four NumPy replays. Output is compared with the stored text reports.
* **python -B verify.py --browser PATH** adds [140 checks](view.txt) of the [interactive page](index.html) using [Playwright](check_view.py) with a Chromium executable. Set BROWSER_PYTHON if using a separate Python for that part.
* To rebuild the two Lean sources use the [pinned project](https://github.com/thantiklermcirony/bounded-observer/tree/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/one-law-2026-12-17/formal) with Mathlib built. From that project run **lake env python -B PATH/verify.py --lean** with an absolute path to Inside-R342. The verifier runs Lean with warnings as errors. The reference uses Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. The environment is not bundled.

## Scope of the machine proofs

[Size.lean](Size.lean) and [its report](Size-log.txt) cover seven statements. The central theorem timed takes a nonzero launch, symmetry of the finish map, an isometry on the phase circle, orthogonal ranges for the two parts, exact finish tests, infinitude of the phase circle and nonzero detected extremes. It proves the lower bound $2N+1$ including the polynomial step. The bank theorem checks the $2N$ lower bound inside a common subspace, given membership of both chains. The scalar probability coefficient argument leading to nonzero extremes is on paper.

[Clock.lean](Clock.lean) and [its report](Clock-log.txt) cover seven statements including launch orthogonality and multiple orthogonal starts at a fixed phase. The axiom reports use only propositional extensionality, classical choice and quotient soundness. The 14 declarations include lemmas. They are not 14 distinct physical laws.

The equality structure, no-reset argument, matching constructions, tree counts, interruption bound, exchange test and determinant inequality are paper arguments. The software tests cases and certificates within these arguments. No formal proof of the physical applicability of the premises is claimed.

## Six reports

| Script | Report | What it checks |
|---|---|---|
| [margin.py](margin.py) | [Margins](margin.txt) | Rational and directed interval transfer of the R341 lower witnesses to harmonic floors, then hypothetical bounds at five early probability caps. |
| [errors.py](errors.py) | [Finite errors](errors.txt) | Sixteen rational dimension exclusions and a cyclic example. |
| [small.py](small.py) | [Timed minimum](small.txt) | Fixed matrices, terminal projections, extreme coefficients and all 273 prior measurements. |
| [cycle.py](cycle.py) | [Time and return](cycle.txt) | Three other designs, trace identity and orbit tests on archived schedules and random controls. |
| [archive.py](archive.py) | [Histories](archive.txt) | Both memory rules, one through five answers and the intervening leaf test. |
| [compare.py](compare.py) | [Two copies](compare.txt) | Whole-step overlaps and antisymmetric probabilities for eight pairs of examples. |

For a separate test, pass the path to Inside-R341 as the sole argument to any script in the table except errors.py, which takes no arguments. The [earlier checks](../Inside-R341/Checks.md) document the original source comparisons, conditioning of the fits and verification of the printed measurements. All additional hardware and phase tests here are simulated.
