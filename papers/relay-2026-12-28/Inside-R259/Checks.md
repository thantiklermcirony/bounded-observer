# Reproduce R259

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R259. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake build InsideKernel.Law
lake env python -B /absolute/path/to/Inside-R259/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs three calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

* [Record.lean](Record.lean) and [compiler log](Record-log.txt) contain 26 statements. They include the existence of a rectangular complex matrix with orthonormal columns exactly when its width fits, the block reductions, the counted special case, the rank bound for an identity factoring through a finite space, and both sides of the 405 threshold by kernel evaluation. The reduction of an observer to the coefficient matrices, trace-distance arguments and proof of optimality over arbitrary measurements are written proofs.
* [capacity.py](capacity.py) and [log](capacity.txt) check all 77,530 triples of size, charge and cut through size 60 with integer arithmetic and exact fractions. A separate enumeration uses every binary word through length 10.
* [frames.py](frames.py) and [log](frames.txt) construct 734 nonempty optimal encodings through size 8, comparing all entries of the relevant input matrices. They check the twelve-slot example, flat Fourier witnesses for the distance and 3,112 one-bit minimax constructions.
* [copies.py](copies.py) and [log](copies.txt) check the two-copy projector, repeatability control and ranks. The binomial and four-term sums are compared with integers. Exact comparisons bracket 50%, 90%, 95% and 99% for both fixed-pair and collective measurements. These calculations can use the full outcome space algebraically without allocating a matrix for 405 packets.
* The [interactive page](index.html) is checked against Python for every setting of the 12-slot display and all budgets from 1 through 900. The browser check covers four widths. All display values are rounded.

The existing mathematical results used as starting points are cited in the papers. No priority or experimental claim is intended.
