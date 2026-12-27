# Reproduce R255

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R255. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5 and SciPy 1.17.0. SciPy is needed only for --long. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --long --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake build InsideKernel.Law
lake env python -B /absolute/path/to/Inside-R255/verify.py --lean
~~~

Combine --lean, --long and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs eight calculation scripts and compares printed outputs. The --long option repeats three calculations through 18 sites with sparse methods. The other optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

* [Record.lean](Record.lean) and [its log](Record-log.txt) cover 21 statements. These include the quadratic balance, parity reduction, the explicit 3450 integer inverse, dimer energy difference, winding and seam estimates, detuning cost, inversion within the formula, derivative dependencies and the fourth moment. The seam estimate is for the representative pair of angles. The many-body spectral proofs, full number-theoretic construction, convergence, locality and empirical interpretation are outside that file.
* [local.py](local.py) and [log](local.txt) test all 4,096 six-site configurations, every allowed hopping sign and phase, the dimer, direct selected spectra, winding and local products.
* [spectrum.py](spectrum.py) gives [short](spectrum.txt) and [extended](spectrum-long.txt) energy, momentum and local overlap calculations in the transformed basis.
* [charges.py](charges.py) and [log](charges.txt) check the integer construction for a box of charge assignments and reject an unequal example.
* [twist.py](twist.py) gives [short](twist.txt) and [extended](twist-long.txt) three-setting ratios. [flux.py](flux.py) gives [short](flux.txt) and [extended](flux-long.txt) seam derivatives. Small systems also compare analytic matrix derivatives with finite differences.
* [inverse.py](inverse.py) and [log](inverse.txt) test the parameter inverse, boundary failures, two finite reconstructions and the free control with its exact cosine formula.
* [multiplet.py](multiplet.py) and [log](multiplet.txt) scan all sectors at six and ten sites, use energy to select the level, compress the physical current to the entire degenerate subspace, change basis and retest under both signs of flux.
* [bethe.py](bethe.py) and [log](bethe.txt) solve the untwisted real root equations through 258 sites. Six and ten sites also check the dense spectra and the variational trials. The longer calculations concern the one-chain reference energy only.

All numerical data describe constructed systems. Dense and sparse calculations use floating point. Linear solver residuals, agreement with explicit matrices and conservation checks are useful safeguards. They do not provide certified eigenvalue intervals. All scripts are offline and require no measurement records.
