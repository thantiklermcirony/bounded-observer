# R167 verification and scope

[Overview](README.md) · [Verifier](verify.py) · [Checksums](SHA256SUMS.txt)

All numerical examples are constructed. No measured data enter this package. The term proof below refers to a mathematical implication under explicit conditions. Physical applicability requires independent evidence.

## Formal coverage

The verifier matches all theorem names against the dependency reports. It rejects admissions and checks that the reported dependencies are contained in propext, Classical.choice and Quot.sound. Counts include supporting lemmas.

| Source | Count | Checked statements | Output |
| --- | ---: | --- | --- |
| [Balance](Balance.lean) | 6 | Scalar entropy gap, stochastic sums, local log tests and strict equality | [Report](Balance-log.txt) |
| [Ledger](Ledger.lean) | 9 | Projection completeness, unitary weights, conservation and the direct implication from the pinned One Law plus labelled tests | [Report](Ledger-log.txt) |
| [Rate](Rate.lean) | 6 | Scalar induction and convergence for the continuing input schedule given its accounting and residual inequalities | [Report](Rate-log.txt) |
| [Rotor](Rotor.lean) | 7 | Recurrence, group averaging, uniform visit hypothesis and phase changes | [Report](Rotor-log.txt) |
| [Internal](Internal.lean) | 7 | Matrix conjugation on trajectories, sign of the generator, scalar time mixture and separation | [Report](Internal-log.txt) |
| [Twin](Twin.lean) | 6 | Proportionality from weighted discrepancies, relative amplitude polynomial, detection inequality and reference calibration identity | [Report](Twin-log.txt) |
| [Edge](Edge.lean) | 5 | Tilt bounds from endpoint and radial inequalities, separation and sampled thresholds | [Report](Edge-log.txt) |

The 46 results do not constitute an end-to-end formalization. In particular the [uniform positivity theorem](Interior.md), the quantum entropy inequalities and sharp limit in [Equilibrium](Equilibrium.md), identification of the factors, the joint generator construction, finite accuracy estimates, the control costs and the geometric reconstruction are written proofs. The hypotheses providing the preparations and instruments are physical assumptions. The [three-direction classification](Edge.md) and [propagation proof](Route.md) are written arguments. All tests here use constructed systems.

## Replay map

| Study | Code | Saved transcript |
| --- | --- | --- |
| Charge counting and finite error examples | [access](access.py) | [results](access.txt) |
| Equilibrium, relative entropy and asymptotic coefficient | [rebuild](rebuild.py) | [results](rebuild.txt) |
| Four sites and a change bit | [compare](compare.py) | [results](compare.txt) |
| Symmetry comparison and detection | [twin](twin.py) | [results](twin.txt) |
| All 35 generator coordinates and omitted interaction | [inverse](inverse.py) | [results](inverse.txt) |
| Reversible controller and equilibrium by averaging | [rotor](rotor.py) | [results](rotor.txt) |
| Record accuracy, preparation and control | [records](records.py) | [results](records.txt) |
| Earliest signal, two paths and three contact graphs | [route](route.py) | [results](route.txt) |
| Tilted preparations and missing brackets | [edge](edge.py) | [results](edge.txt) |
| Cone, redshift and failure tests | [gravity](gravity.py) | [results](gravity.txt) |

The comparison and two-register replays import the matrices from [rebuild](rebuild.py). The inverse replay uses trace probabilities with the independently checked bit formula. Its finite bounds are conditional on the supplied discrepancy tolerances. For numerical stability the verifier uses single-threaded BLAS. Different systems can produce small changes in the final printed decimal places.

## How to reproduce

Use the extracted directory with byte-preserved files and assertions enabled. Run the first command with Python alone. The second adds all ten numerical replays. The third adds the offline [interactive example](index.html) at four screen widths using a local Chromium-family browser and the Python Playwright package.

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/browser"
```

For actual recompilation use the [pinned One Law Lean project](https://github.com/thantiklermcirony/bounded-observer/tree/d6339a17acb6340407608318b5cdc2bb75fcf060/papers/one-law-2026-12-17/formal). The upstream sources and Mathlib are external dependencies. From that project's formal directory with its dependencies available, run

```text
lake build InsideKernel.Law
lake env python -B "/absolute/path/to/Inside-R167/verify.py" --lean
```

Ensure the Lean binary on PATH and the compiled dependencies on LEAN_PATH match the pinned project. If a local build exports relative paths, resolve them against that formal directory before running the script. The verifier compiles into a temporary directory, checks output against the saved dependency reports and uses warnings as errors. The browser option can be combined with the Lean option.

The reference environment used Python 3.12.14, NumPy 2.3.5, Playwright 1.66.1 with Edge, Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. The 29 Lean sources in the local InsideKernel dependency matched the pinned project as text. Matrix calculations use floating point unless the study specifies integer or rational arithmetic. Compare tolerances and transcript formatting before interpreting any discrepancy on a different system.
