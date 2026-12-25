# Replaying R145

[Paper](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py) · [Entropy reports](Budget/ReturnBudget-log.txt)

From an unmodified extracted directory, with assertions enabled, run

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --browser "/path/to/chromium"
```

The first uses the Python standard library to check all listed hashes, local Markdown links, statement names and saved dependency reports. The second also replays the six calculations and compares the printed output. The last adds a fresh Lean compilation and Playwright browser checks. The two optional flags work separately. Use a working Lean environment with Mathlib on the import path. The test environment used Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Playwright, Lean 4.37.0-rc2, Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e and Chromium-based Edge. Exact transcript comparison may flag numerical or compiler differences on other installations.

## Scope

* [Six Lean statements](Budget/ReturnBudget.lean) cover a noncommutative cancellation and the scalar relative entropy argument, including the zero endpoint convention. Data processing, the operator projections, propagation analysis and devices remain written mathematics.
* [Budget](Budget/check.txt) checks 24 finite examples with a smaller silent algebra, 1,152 quadrature nodes and charge weights. [Failure](Failure/check.txt) checks the obstruction exactly. [Medium](Medium/check.txt) compares 30 spin evolutions and tests the two pulses at increasing distances.
* [Clock](Clock/clock_check.txt) checks a local compression, a pointer model and repeated inspection. [Paired](Clock/paired.txt) uses the complete small two-gate Hamiltonian. [Rates](Clock/rates.txt) checks 164 binomial clock laws and evaluates bounds, including deliberately uninformative ones.
* The browser checks time ratios and finite prices. The public R144 study supplies the original single-channel echo proof. No device or human measurements enter these calculations.
