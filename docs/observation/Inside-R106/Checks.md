[All studies](../README.md) · [Original source](../../../papers/observation-2026-12-24/Inside-R106/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Reproduce R106

[Research guide](README.md) · [Verifier](../../../papers/observation-2026-12-24/Inside-R106/verify.py) · [Manifest](../../../papers/observation-2026-12-24/Inside-R106/SHA256SUMS.txt) · [Lean](../../../papers/observation-2026-12-24/Inside-R106/Bridge.lean) · [Dependency report](../../../papers/observation-2026-12-24/Inside-R106/Bridge-log.txt) · [Graph coordinates](../../../papers/observation-2026-12-24/Inside-R106/Lab/figure4d.csv)

Unpack the archive and run from Inside-R106 with assertions enabled. The checks run offline after installation. No earlier package is needed.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --browser /path/to/chromium
~~~

* Portable mode uses the Python standard library to check the file manifest, relative Markdown targets, basic math delimiters and saved dependency reports.
* The default adds ten script replays with transcript comparisons. Reference versions are Python 3.12, NumPy 2.3.5 and SymPy 1.14.0. Numerical library differences can affect the last printed digits. Finite reads the separately replayed Leak results. The programs perform independent checks on selected steps, without parsing mathematical prose.
* The Lean option recompiles the source with warnings as errors and compares all 23 dependency reports. Use Lean 4.37.0-rc2 with mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and its dependencies on LEAN_PATH.
* The browser option uses Playwright with a Chromium-family browser. It checks the information scale, root overlap, classifier and ceiling against separate Python formulas at 200 settings across four screen widths, with resets and relative links. Both options can be combined.
* Lab uses graph coordinates, with provenance and the source link in [its chapter](Lab/README.md). Optional source verification uses a separately obtained publisher PDF and pypdf. No network or PDF is needed for the packaged replay.

## Formal scope

| Lean statements | Verified content |
|---|---|
| squeezing, rotation_test | Determinant-one two-mode matrix algebra and the zero mixing criterion |
| count_error, phase_loss | Threshold consequences under the stated probability and error bounds |
| flux_shift, field_odd | Sharp-flux square completion and antisymmetric phase |
| sum_cost, one_arm, silent_sensing | Scalar energy inequality, two-arm consequence and zero response under the sensitivity bound |
| three_pulses, projection, angular_mean | Quadratic echo residual, a two-coefficient projection bound and finite angular averaging identity |
| local_number, local_energy, short_torus | Resource inequalities from stated moment and spectral bounds |
| invisible_residue, extension_min, local_test, local_saturation | Real inner-product proof behind the two views of local information, given an orthogonal decomposition |
| ball_bound, same_constant, active_reading, torus_bit | Lower bound from Cauchy–Schwarz, matching Gaussian constant, phase tradeoff and numeric probability threshold |

The dependency audit allows only propext, Classical.choice and Quot.sound. The Maxwell dynamics, field quantization and localization, fractional operators, Gaussian statistics, existence of the projections used, inverse spectral theorem, gravity estimates and physical interpretations are **written arguments**. This file does not claim Lean certification of them.

## What to inspect first

1. [Diamond](Diamond/README.md) equates an infimum over classical outcome overlaps with a coherent extension cost. Check the local observable class, midpoint approximation and edge divergence. The two profiles differ both in achievable Fisher information and radiative cost.
2. [Patch](Patch/README.md) uses zero-extended interval forms. The polynomial replay checks degrees through ten, an independent Fourier calculation and a localized periodic energy example. It does not numerically prove completeness.
3. [Leak](Leak/README.md) and [Inverse](Inverse/README.md) use outward integer enclosures. Their code is part of the trusted arithmetic. [Finite](Finite/README.md) combines rational budgets with a written operator proof. The full Hilbert space is not constructed in memory.
4. [Cost](Cost/README.md) distinguishes finite analytic lower bounds from limiting formulas and numerical quadrature. [Reach](Reach/README.md) treats classical localization and a specific presence test. [Shift](Shift/README.md) checks algebra and Fourier components in a chosen material background.
5. [Lab](Lab/README.md) treats the published graph as input. Its uncertainty exercises are conditional sensitivity checks, not confidence intervals computed from raw trials.

The output of a clean unpacked replay and the digest of the zip itself are distributed beside the archive. The internal manifest excludes only itself. Hash comparison detects file changes relative to that manifest. It does not authenticate the author or test the physical premises.

6. [Line](Line/README.md) checks the radial projection moments, the norms used in the variance bound, quadrature and a sufficient independent sample size. The new signed proper-time comparison is a calculation on prescribed backgrounds.
