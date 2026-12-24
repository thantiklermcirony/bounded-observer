[All studies](../README.md) · [Original source](../../../papers/observation-2026-12-24/Inside-R104/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Reproduce R104

[Research guide](README.md) · [Verifier](../../../papers/observation-2026-12-24/Inside-R104/verify.py) · [Manifest](../../../papers/observation-2026-12-24/Inside-R104/SHA256SUMS.txt) · [Lean source](../../../papers/observation-2026-12-24/Inside-R104/Bridge.lean) · [Axiom report](../../../papers/observation-2026-12-24/Inside-R104/Bridge-log.txt)

Extract the archive and enter Inside-R104. No previous working directory, web service or network download is required for replay once the dependencies are installed. Leave Python assertions on.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --browser /path/to/chromium
~~~

- Portable mode checks hashes, local Markdown targets, display delimiters and the saved reports of 18 Lean statements with Python alone.
- The default also runs seven check scripts and compares outputs to the saved text. The reference environment used Python 3.12, NumPy 2.3.5 and SymPy 1.14.0. Floating point library differences may affect final digits. Inspect discrepancies before drawing conclusions.
- Lean mode additionally rebuilds with warnings as errors. The reference setup used Lean 4.37.0-rc2 with mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and dependencies on LEAN_PATH.
- Browser mode uses Playwright and the supplied Chromium-family executable. The page is self-contained. Four widths, 108 combinations of parameters, reset and local links are checked. The two additional modes can be combined.

## What has been formalized?

| Lean statements | Scope |
|---|---|
| through_divergence, scalar_response | Abstract linear factorization and reduction of matrix entries after basis and pair tests |
| cross_vanishes, scale_rigid | Incompatible index symmetries and the mixed derivative identity on components |
| shift, lapse | Polynomial momentum translation and cancellation of a common nonzero factor |
| flat_law, no_turn, focusing | Flat Hamiltonian algebra, exclusion of zero expansion at positive total density and the isotropic sign inequality given the current and evolution equations |
| factor_deriv, peak_mismatch, stiff_peak | Derivative of the density polynomial, mismatch bound and sign at the peak |
| same_constraint, triple_ratio | Constraint and reading identities after the physical identifications are supplied |
| affine_blind, three_errors | Cancellation of affine log drift and the box error bound |
| minimum_margin, intervals_disjoint | Positive apparatus contributions in the density comparison and disjoint error intervals given the two analytic estimates |

The Lean kernel has not verified the field variation, elliptic realization, integration of differential identities, canonical field transformation, wave scattering, interpretation of observables or scientific conclusions. These are written arguments. Checking a dependency list alone cannot validate a physical assumption.

## What has been calculated?

The [gravity matrices](../../../papers/observation-2026-12-24/Inside-R104/Gravity/results.txt), [wave blocks](../../../papers/observation-2026-12-24/Inside-R104/Waves/results.txt) and [symbol derivatives](../../../papers/observation-2026-12-24/Inside-R104/Turn/results.txt) include exact symbolic calculations. The periodic tests have analytic leading signs and separate numerical evaluations. The [volume table](../../../papers/observation-2026-12-24/Inside-R104/Volume/results.txt) recomputes the constraint and Jacobian, the clock ratios and the second periodic example, and finite-source trajectories with phase windows. The remaining [scalar clocks](../../../papers/observation-2026-12-24/Inside-R104/Closure/results.txt), [quadratic orderings](../../../papers/observation-2026-12-24/Inside-R104/Ordering/results.txt) and [pressure marker](../../../papers/observation-2026-12-24/Inside-R104/Marker/results.txt) combine exact examples and finite numerical checks. They have separate physical assumptions. No astronomical data are used.

The archive contains the R104 study. Its references point to the [pinned R101 edition](https://github.com/thantiklermcirony/bounded-observer/tree/971555ab80befa53dc4dec4a5db85d62d68847a5/papers/return-2026-12-24/R101) and the literature. R102 and R103 remain separate local studies.
