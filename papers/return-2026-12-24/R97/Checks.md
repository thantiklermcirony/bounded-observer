# Reproduce R97

[Map](README.md) · [Verifier](verify.py) · [Checksums](SHA256SUMS.txt) · [Earlier research](../R96/Checks.md)

Extract the ZIP and open Inside-R97. Preserve file endings. Use Python with assertions enabled. The replay runs offline after the dependencies are installed.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --joined --display --browser /path/to/chromium
python -B verify.py --lean
~~~

The portable run uses only the standard library. It checks the manifest, file coverage, local Markdown and HTML link targets, all 124 inherited R96 files by digest, and the format and permitted axioms in 46 saved Lean reports. Default mode also replays twelve calculation scripts and compares complete text outputs. Display mode adds independent simulator checks. The browser option runs the offline Playwright layout and interaction suite with a Chromium executable.

## Lean coverage

Set LEAN_PATH to the compiled libraries of mathlib and dependencies. The verifier works in a temporary directory. Joined mode imports Mathlib once and concatenates nine theorem bodies in dependency order, checking the reports. The separate build also checks the file imports. Both promote warnings to errors. All listed reports permit only propext, Classical.choice and Quot.sound.

| Lean source and output | Count | Coverage |
|---|---:|---|
| [Lines](../R96/Lines/Lines.lean) · [log](../R96/Lines/Lean-log.txt) | 5 | Inherited photon, mass and paired-level relations |
| [Compare](../R96/Compare/Compare.lean) · [log](../R96/Compare/Lean-log.txt) | 4 | Inherited cross-ratio and internal to external identities |
| [Label](Label/Label.lean) · [log](Label/Lean-log.txt) | 5 | Weight, mixture, detector cancellation and external comparison |
| [Bank](Bank/Bank.lean) · [log](Bank/Lean-log.txt) | 8 | Bank weights, contrast, efficiency and zero identities |
| [Still](Still/Still.lean) · [log](Still/Lean-log.txt) | 5 | Contrast, widths, gap shape, ratio and drift |
| [Sweep](Sweep/Sweep.lean) · [log](Sweep/Lean-log.txt) | 4 | Defect, recursion, smoothing kernel and shell bound |
| [Limit](Limit/Limit.lean) · [log](Limit/Lean-log.txt) | 4 | Common factor, probability bounds, realization and no common sine zero |
| [Mask](Mask/Mask.lean) · [log](Mask/Lean-log.txt) | 6 | Three-point uniqueness, injectivity, masking and charge separation |
| [Gains](Gains/Gains.lean) · [log](Gains/Lean-log.txt) | 5 | Solving the strength equation and separating the alternative gains |

The analytic classification, waiting-law tail argument, Hamiltonian reductions, numerical controls and physical interpretation remain outside these formal statements. A joined file checks module compatibility. It cannot discharge the hypotheses of the model. Earlier research beyond the two inherited modules is pinned rather than recompiled here.

## Computations

* [Label](Label/check.py) · [output](Label/results.txt)
* [Bank](Bank/check.py) · [output](Bank/results.txt)
* [Still](Still/check.py) · [output](Still/results.txt)
* [Twin](Twin/check.py) · [output](Twin/results.txt)
* [Calibrate](Calibrate/check.py) · [output](Calibrate/results.txt)
* [Clock](Clock/check.py) · [output](Clock/results.txt)
* [Bath](Bath/check.py) · [output](Bath/results.txt)
* [Alias](Alias/check.py) · [output](Alias/results.txt)
* [Sweep](Sweep/check.py) · [output](Sweep/results.txt)
* [Gap](Gap/check.py) · [output](Gap/results.txt)
* [Limit](Limit/check.py) · [output](Limit/results.txt)
* [Gains](Gains/check.py) · [output](Gains/results.txt)
* [Demo](Demo/check.py) · [output](Demo/results.txt)

[Browser results](Demo/layout.txt) cover five widths. The checks use Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0, python-flint 0.9.0, mpmath, Playwright 1.66.1 and Microsoft Edge. Lean 4.37.0-rc2 uses mathlib commit 6ab08a033f29692d52a38863426c26b85ddbd89e. A mismatch at the last displayed digit may require review on a different stack.
