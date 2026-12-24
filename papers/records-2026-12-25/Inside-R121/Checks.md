# R121 verification guide

[Overview](README.md) · [Interactive paper](index.html) · [Replay script](verify.py) · [Checksums](SHA256SUMS.txt)

Extract to a clean directory. Run from **Inside-R121** with assertions enabled. The first command requires only the Python standard library. The browser is optional. Open the HTML to explore the results offline.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --lean --browser "path to Chromium executable"
~~~

The portable check verifies the digest manifest, local Markdown links and saved Lean reports. The default mode also reruns seven calculation scripts, comparing each transcript. The third command adds Lean compilation with warnings as errors. The last adds Chromium tests of the offline controls and links at widths 320, 390, 768 and 1200.

Reference environment uses Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Lean 4.37.0-rc2, and mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. Include the precompiled mathlib and dependency library paths in LEAN_PATH. Browser checks use Python Playwright and a local Chromium-family browser. Exact transcript comparisons can detect harmless differences in final digits across environments. Inspect those before accepting a changed run. Keep generated files elsewhere.

## 44 Lean statements

| Source and dependency report | What the file proves |
|---|---|
| [Lasting](Latch/Lasting.lean) · [10 reports](Latch/Lasting-log.txt) | Algebra, late probability implications and the final decision separation conditional on the analytic input bounds. |
| [Curvature](Horizon/Curvature.lean) · [7 reports](Horizon/Curvature-log.txt) | Affine cancellation, gap curvature, scalar remainder, dimension and power comparisons. |
| [Winding](Freeze/Winding.lean) · [9 reports](Freeze/Winding-log.txt) | Filter, inverse coefficient, energy and displacement identities. |
| [Cone](Stability/Cone.lean) · [9 reports](Stability/Cone-log.txt) | Selected wave, cost and tracking inequalities. |
| [Copies](Copies/Copies.lean) · [9 reports](Copies/Copies-log.txt) | Positive completion, root, phase, equality and numerical margin. |

The verifier checks the theorem names and reported dependencies and rejects proof placeholders in the Lean files. The mathematical analysis of operators, the field reductions, assumptions about control, and physical identification of the models are outside those declarations.

## Seven calculations

| Source | Transcript | What to inspect |
|---|---|---|
| [Pointer bounds](Latch/bounds.py) | [Output](Latch/bounds.txt) | Fraction enclosures of the scalar inputs, packet width, norm errors, gate errors and exact binomial tails. |
| [Comparison packet](Latch/check.py) | [Output](Latch/check.txt) | Two Fourier grids and 256 noncommuting matrix tests. This samples the comparison dynamics. |
| [Many readers](Latch/many.py) | [Output](Latch/many.txt) | Endpoint inequalities and sample resource scalings. |
| [Clock criterion](Horizon/check.py) | [Output](Horizon/check.txt) | Stable rationalized phase differences, light distance and a log correction. |
| [Winding scan](Freeze/check.py) | [Output](Freeze/check.txt) | Loaded packets, sensitivity, second-order transfer and coefficient inversion. |
| [Stability](Stability/check.py) | [Output](Stability/check.txt) | Hessians, stress variations, propagation speeds, packet estimates and classical tracking. |
| [Copying](Copies/check.py) | [Output](Copies/check.txt) | Kinetic metrics, phase budgets and majority errors from the full symmetric state. |

The interactive page displays rounded estimates for the single-reader packet and analytic cost formulas for the family. The readout bounds are conservative. The displayed geometric locations are a schematic with bars proportional to RMS bounds. Every numerical observation here comes from a specified mathematical example.
