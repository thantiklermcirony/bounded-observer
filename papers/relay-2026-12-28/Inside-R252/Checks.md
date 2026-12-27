# Reproduce R252

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R252. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14, NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake build InsideKernel.Law
lake env python -B /absolute/path/to/Inside-R252/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs four calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

* [Record.lean](Record.lean) and [compiler output](Record-log.txt) contain 17 statements. The first three connect ratios, overlaps and populations to scalars. The next four cover weighted variance, equality and a tail estimate. Three cover a pair and its scale correction. Two give a real matrix perturbation and the shifted equation. The last five address missing overlaps, common scaling, response order, the change across a cut and the exceptional determinant sign. The full complex spectral argument, rank proof, generic lower bound, count coverage and determinant expansion are on paper.
* [learn.py](learn.py) and [results](learn.txt) construct the ground states by diagonalisation. Reconstruction receives the two probabilities per setting and the squared overlaps with one reference. It checks 128 complex models with up to four visible levels and two invisible directions against all withheld overlaps, visible energies, weights and strength ratios. The 60 ring cases use the special equal-weight formula. Redundant settings, identical settings and refusal of a three-line system with two readings have separate regression tests.
* [cuts.py](cuts.py) and [results](cuts.txt) use rational arithmetic to check the two-setting example and all 57 nontrivial cuts up to complement in five examples of sizes 2 through 6. The code checks positive pivots, strictly positive residuals and unchanged within-group entries. It evaluates the exceptional polynomial at five distinct points. Section 5 of [the proof](Tree.md) supplies the degree bound.
* [exact.py](exact.py) and [results](exact.txt) compare the two three-site chains in fractions. [rivals.py](rivals.py) and [results](rivals.txt) preserve the tested states while the spectrum changes, bound a hypothetical count example and add an arbitrarily weak extra line in three numerical tests.
* The [browser experiment](index.html) is offline. Its three panels calculate graph sizes, the three-setting determinant and the 64-site two-energy formula. The verifier checks widths 320, 390, 800 and 1280 pixels, all graph sizes, every middle slider position and 404 ring inputs per width.

## Limits found while checking

An early direct comparison near a coincident line reported a spurious splitting near 0.00000027 for a 32-site ring at strength 0.012. Subtraction of nearly equal numbers followed by a square root amplifies roundoff. The ring script checks the squared splitting to absolute tolerance 0.0000000001. The page treats a remainder-to-port ratio below 0.000000000001 as zero for display. Neither choice is a physical resolution limit.

The original numerical solver assumed independent columns. It failed for two settings at one visible energy and could report eigenvalues of a compression when a direction was missing. The current demonstration uses pivoted QR, a relative diagonal tolerance of 0.00000000001 and a port residual tolerance of 0.0000001. It flags incomplete and unstable cases and checks those examples. Positive weights below resolution can still go undetected. These thresholds do not certify exact rank from approximate measurements.

No external referee or laboratory data are represented here.
