# Reproduce R248

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R248. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake build InsideKernel.Law
lake env python -B /absolute/path/to/Inside-R248/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs six calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

| Test | What to inspect |
|---|---|
| [Lean source](Record.lean) · [Compiler report](Record-log.txt) | Sixteen statements compiled with warnings treated as errors. |
| [Full walk](walk.py) · [Output](walk.txt) | Integer numerators for finite periodic amplitudes. Norm checks including returning waves. Comparisons with 760 compressed Gram matrices and 40 paired maps use floating point. |
| [Width certificate](width.py) · [Positive vectors](vectors.json) · [Output](width.txt) | Integer bounds for 18 pairs of adjacent widths, including 241 and 242. The verifier uses only the Python standard library for this certificate. |
| [Offset certificate](offset.py) · [Positive vectors](offsets.json) · [Output](offset.txt) | Integer checks with rational cosine bounds for the two sides of the 99% threshold. The default also uses only the standard library. |
| [Calibration](phase.py) · [Output](phase.txt) | Floating checks of selected sine packets, uniform guarantees, endpoint averages, eigenvalue bounds and leading losses. The sine packet need not optimize a finite comparison. |
| [Shared links](shared.py) · [Output](shared.txt) | Tests of 90 irregular phase profiles, a matched and an unmatched launch, and transport with steady drift. Very small probabilities can round to zero. |
| [Offline chart](chart.py) · [Output](chart.txt) | Verifies the 1,737 precomputed probabilities in the page. The chart does not interpolate certificates. |

To propose new positive vectors instead of reading the saved ones, run either certificate with the optional --propose flag. This uses SciPy for the initial guess, then checks integer inequalities again. Different proposals can give slightly different outward bounds. For cross-platform use preserve file bytes on extraction. The file inventory covers the whole directory except the inventory itself and Python bytecode caches.

## Formal scope

In the [walk](Walk.md), arrival checks which escape times reach the allowed region and count_escapes proves the finite telescoping identity given the stepwise split. gaussian_residue and no_exact_plane exclude every positive ring length by the complex phase calculation. test_vector and lower_certificate verify the quadratic-form bounds for positive vectors, conditional on the stated matrix tests.

In the [front proof](Front.md), lag_estimate proves the recurrence estimate for block norms. mode_cancellation verifies the linearized eigenvector identity and corrected_mode propagates a uniform residual under a contraction. In [calibration](Phase.md), endpoints proves the decomposition of average endpoint loss. paired_loss gives the scalar squared-probability bound, and phase_loss iterates a single-step contraction.

In the [shared-reference calculation](Reference.md), shared_reference propagates a change of basis given the step intertwining, shifted_link checks a single link, centered_variance proves the finite sum of squared offsets and paired_cosines proves the scalar inequality for opposite angles.

The Fourier reduction, spectral and variational arguments, realization of a label and receiver, mode counts, asymptotic estimates and minimax proof are analytical. No assertion about the physical world follows from compilation alone.