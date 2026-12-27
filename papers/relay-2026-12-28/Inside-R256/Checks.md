# Reproduce R256

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R256. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake build InsideKernel.Law
lake env python -B /absolute/path/to/Inside-R256/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs four calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

* [Record.lean](Record.lean) and [dependency output](Record-log.txt) cover 23 statements. The most important are both_bounds for arbitrary finite weighted sums and swing_strict for strict decrease of the rescaled difference. Other steps cover the static constraints, gap identities, residual moments and inversion of the calibration. The operator derivation, sharpness constructions, continuous root existence and minimality results are mathematical arguments on paper.
* [tail.py](tail.py) and [its output](tail.txt) check 3,000 exact rational residual quadratics plus finite limiting sequences. The final roots and weights use floating point.
* [chain.py](chain.py) and [its output](chain.txt) recover the two demonstration chains, check both ground-energy curvatures and compare the full spin matrices in 240 further cases. All field and bond entries in this output are before the common factor one half.
* [bath.py](bath.py) and [its output](bath.txt) check 480 full spin and environment matrices with parity and transition weights.
* [response.py](response.py) and [its output](response.txt) compute the two example crossings and the endpoint sequences. They check the signs with finite integration time and compare 2,000 additional finite distributions with the analytical inequalities. The bound printed there concerns the missing time interval alone.
* The browser checks use the parameters from the spin calculation as an independent numerical reference for the two curves. They check the controls, both tail rules and the layout at four widths.

These are synthetic data. No biological, human-subject or external experimental data enter any calculation.
