[All studies](../README.md) · [Original source](../../../papers/observation-2026-12-24/Inside-R116/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# R116 verification guide

[Main paper](README.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R116/index.html) · [Verifier](../../../papers/observation-2026-12-24/Inside-R116/verify.py) · [Checksums](../../../papers/observation-2026-12-24/Inside-R116/SHA256SUMS.txt)

Use Python 3.12 with NumPy 2.3.5, with assertions enabled. To check file integrity, local Markdown targets and the saved theorem dependencies with the standard library, run the portable command. To repeat calculations use the second command. The third includes both Lean builds. Browser testing uses the Python Playwright package and an installed Chromium browser. Supply the executable path in the last command.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --lean --browser "path to browser executable"
~~~

The Lean environment used here is Lean 4.37.0-rc2 and mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e on LEAN_PATH. The verifier invokes Lean with warnings treated as errors. The browser replay tests 320, 390, 768 and 1200 pixel widths. It exercises the controls, both laws and a separate formula comparison for 3,751 points. A text mismatch can indicate different floating point or toolchain versions. Inspect it before counting a pass.

| Evidence | What it covers |
|---|---|
| [Bridge.lean](../../../papers/observation-2026-12-24/Inside-R116/Bridge.lean) · [17 reports](../../../papers/observation-2026-12-24/Inside-R116/Bridge-log.txt) | The fifth derivative kernel for arbitrary field count above one, a sharp finite-sum purity bound and its attaining weights, two polynomial line obstructions. |
| [Time.lean](../../../papers/observation-2026-12-24/Inside-R116/Physical/Time.lean) · [5 reports](../../../papers/observation-2026-12-24/Inside-R116/Physical/Time-log.txt) | Incommensurability, trigonometric alternatives and both timing cutoffs. |
| [Matrix replay](../../../papers/observation-2026-12-24/Inside-R116/Physical/check.py) · [Results](../../../papers/observation-2026-12-24/Inside-R116/Physical/check.txt) | Quantized modes, exchange and optimal errors, a failure of equal-time comparison, recovery of four thermal weights. |
| [Precision](../../../papers/observation-2026-12-24/Inside-R116/Physical/precision.py) · [Results](../../../papers/observation-2026-12-24/Inside-R116/Physical/precision.txt) | Exact rational purity examples, ideal detection counts and a missed thermal distinction. |
| [Six rays](../../../papers/observation-2026-12-24/Inside-R116/Six/check.py) · [Results](../../../papers/observation-2026-12-24/Inside-R116/Six/check.txt) | Tilted matrices, directional counterexample and conditioning bounds. |
| [Material algebra](../../../papers/observation-2026-12-24/Inside-R116/Material/check.py) · [Results](../../../papers/observation-2026-12-24/Inside-R116/Material/check.txt) | Tangent kernels at selected dimensions, determinants and principal symbols. |
| [Polynomial laws](../../../papers/observation-2026-12-24/Inside-R116/Material/polynomial.py) · [Results](../../../papers/observation-2026-12-24/Inside-R116/Material/polynomial.txt) | Counts, sample grids, scalar line obstructions and the three-form response. |

The general classification, change of variables, exact equilibrium inversion, stability theorem and measurement model have written arguments. The Lean checks concern the parts specified above. The numerical checks exercise finite examples. No laboratory measurements are included.
