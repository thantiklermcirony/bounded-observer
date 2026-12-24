# Reproduce R92

[Guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Earlier checks](../R91/Checks.md)

Extract into a short directory, enabling long paths where needed. Run one of the following with assertions enabled.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean --display
python -B verify.py --lean --display --browser /path/to/chromium
~~~

The portable check verifies the file manifest, the pinned 1,541-file R91 tree, local links, file coverage and the 26 recorded Lean reports. The default also runs ten calculations and compares output. The Lean option recompiles five files from source with warnings fatal, in a temporary directory, and compares their axiom reports. Only propext, Classical.choice and Quot.sound are allowed. The display flag tests the interactive mathematics. An optional browser executable adds offline layout and live JavaScript comparisons.

| Lean and log | Checked statements |
|---|---|
| [Ward](Ward/Ward.lean) · [5](Ward/Lean-log.txt) | Enthalpy, current, equal speeds, drift and pressure identities after supplying the local derivative relations. |
| [Sound](Sound/Sound.lean) · [6](Sound/Lean-log.txt) | Exact speed split, cap, inverse identity, positive square, interval and inversion. |
| [Potential](Potential/Potential.lean) · [4](Potential/Lean-log.txt) | Spatial obstruction after curvature reduction, Einstein balances, first integral and frequency incompatibility. |
| [Readout](Readout/Readout.lean) · [6](Readout/Lean-log.txt) | Mode polynomial, pole residues, observed jump factor, transport derivative, redshift and reciprocal ratios. |
| [Rotor](Rotor/Rotor.lean) · [5](Rotor/Lean-log.txt) | Visibility product and commutation estimate, energy algebra, Legendre curvature floor and spectral ratio. |

## Other verification

* [Ward](Ward/results.txt), [Sound](Sound/results.txt), [Potential](Potential/results.txt), [Readout](Readout/results.txt) and [Rotor](Rotor/results.txt) check gradients, parameter identities, chosen backgrounds, jump ratios and finite quantum bands. The gradient tests use polynomial or rational Taylor calculations. The wavefront and rotor examples also use numerical evaluations.
* [Rigidity](Rigidity/results.txt) and [Neighbour](Neighbour/results.txt) include exact ranks and the nonlinear causal correction's positive pivots. The geometric reductions, the existence of a sufficiently small neighborhood and the open-gradient classification are written arguments.
* [Sky](Sky/results.txt) and [Medium](Medium/results.txt) use the same two archived survey-summary files. The first encloses the global residuals and separate example scores. The second checks the constructed density with rational jets and a separate example subject to closed curvature. The two calculations share numerical utilities. Neither reanalyzes survey-level observations. [Radar](Radar/results.txt) uses exact integer enclosures on a synthetic example under a different expansion law.
* [Demo](Demo/results.txt) and [browser](Demo/layout.txt) check the mathematical model, live browser calculations, labels, controls and four display widths. [Open the interactive visual](Demo/index.html) locally.

The full physics is not a Lean theorem. The previous edition is pinned by content and has its own verifier. No new experiment was run. The new proof files use mathlib on LEAN_PATH. The replay environment uses Lean 4.37.0-rc2, mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e, Python 3.12.14, NumPy 2.3.5, Playwright and Chromium-based Edge. Runtimes are external. The verifier compares console text, so last-place rounding on other stacks may require review.
