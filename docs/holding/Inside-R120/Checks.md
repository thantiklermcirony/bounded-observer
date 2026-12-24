[All studies](../README.md) · [Original source](../../../papers/records-2026-12-25/Inside-R120/Checks.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# R120 verification guide

[Overview](README.md) · [Interactive paper](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R120/index.html) · [Replay script](../../../papers/records-2026-12-25/Inside-R120/verify.py) · [Checksums](../../../papers/records-2026-12-25/Inside-R120/SHA256SUMS.txt)

Extract to a clean directory. Run from **Inside-R120** with assertions enabled. The first command requires only the Python standard library. The browser is optional. Open the HTML with its adjacent data file to explore the results offline.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --lean --browser "path to Chromium executable"
~~~

The portable check verifies the digest manifest, local Markdown links and saved Lean reports. The default mode also reruns nine numerical and symbolic scripts, comparing each transcript. The third command adds Lean compilation with warnings as errors. The last adds Chromium tests of the offline controls and links at widths 320, 390, 768 and 1200.

Reference environment uses Python 3.12.14, NumPy 2.3.5, SciPy 1.17.0, Lean 4.37.0-rc2, and mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. Include the precompiled mathlib and dependency library paths in LEAN_PATH. Browser checks use Python Playwright and a local Chromium-family browser. Exact transcript comparisons can detect harmless differences in final digits across environments. Inspect those before accepting a changed run. Keep generated files elsewhere.

## 46 Lean statements

| Source and dependencies | Scope |
|---|---|
| [Load](../../../papers/records-2026-12-25/Inside-R120/Inverse/Load.lean) · [5 reports](../../../papers/records-2026-12-25/Inside-R120/Inverse/Load-log.txt) | Even cube interpolation, compensated pressure, area identity, shearing test, lapse. |
| [Meter](../../../papers/records-2026-12-25/Inside-R120/Meter/Meter.lean) · [9 reports](../../../papers/records-2026-12-25/Inside-R120/Meter/Meter-log.txt) | Kinetic determinant, angular energies, flux to flag identity, inversion, separation and finite mixtures. |
| [Harmonic](../../../papers/records-2026-12-25/Inside-R120/Meter/Harmonic.lean) · [7 reports](../../../papers/records-2026-12-25/Inside-R120/Meter/Harmonic-log.txt) | Complete arithmetic equivalence between the transparency condition after scattering reduction and the generated integer sequence, including descent. |
| [Clock](../../../papers/records-2026-12-25/Inside-R120/Record/Clock.lean) · [10 reports](../../../papers/records-2026-12-25/Inside-R120/Record/Clock-log.txt) | Scalar parts of the packet, moment, dispersion and calibration arguments. |
| [Link](../../../papers/records-2026-12-25/Inside-R120/Bridge/Link.lean) · [8 reports](../../../papers/records-2026-12-25/Inside-R120/Bridge/Link-log.txt) | Endpoint inversion, independent hidden energy, intercept, hidden-copy obstruction and agreement equation. |
| [Finite](../../../papers/records-2026-12-25/Inside-R120/Finite/Finite.lean) · [7 reports](../../../papers/records-2026-12-25/Inside-R120/Finite/Finite-log.txt) | Trigonometric and scalar inequalities used in finite detector and return estimates. |

The script matches theorem declarations and dependency reports and inspects their listed axioms. There is no claim of a machine-checked derivation of field dynamics, inverse scattering, density-operator tomography, null Lagrangian classification or the full resource theorem. In particular the integer proof starts after the condition for transparency has been obtained analytically.

## Reproducing the estimates

| Calculation | Output | Coverage |
|---|---|---|
| [Directional load](../../../papers/records-2026-12-25/Inside-R120/Inverse/check.py) | [Transcript](../../../papers/records-2026-12-25/Inside-R120/Inverse/check.txt) | Exact ranks and polynomial identities, finite simulated campaigns with gravitational backreaction. |
| [Angular apparatus](../../../papers/records-2026-12-25/Inside-R120/Meter/check.py) | [Transcript](../../../papers/records-2026-12-25/Inside-R120/Meter/check.txt) | Kinetic metric, matched charges, wave solution, nine direct integrations, 45 finite interactions, harmonic enumeration and exact statistical tails. |
| [Band bounds](../../../papers/records-2026-12-25/Inside-R120/Meter/bounds.py) | [Transcript](../../../papers/records-2026-12-25/Inside-R120/Meter/bounds.txt) | Rational enclosures used before the Lean comparison. |
| [Packets](../../../papers/records-2026-12-25/Inside-R120/Record/check.py) | [Transcript](../../../papers/records-2026-12-25/Inside-R120/Record/check.txt) | Finite expansion, exact decision ceilings, Fourier synthesis, mixed-state recovery checks and a linear-dispersion counterexample. |
| [Sweep](../../../papers/records-2026-12-25/Inside-R120/Record/sweep.py) | [Transcript](../../../papers/records-2026-12-25/Inside-R120/Record/sweep.txt) | Three-grid two-mode reconstruction, 360 perturbations, a discretized hidden direction. |
| [Gravity readout](../../../papers/records-2026-12-25/Inside-R120/Bridge/check.py) | [Transcript](../../../papers/records-2026-12-25/Inside-R120/Bridge/check.txt) | Endpoint and filtered-speed algebra, spectator recovery, finite trials, packet simulation. |
| [Local density](../../../papers/records-2026-12-25/Inside-R120/Bridge/local.py) | [Transcript](../../../papers/records-2026-12-25/Inside-R120/Bridge/local.txt) | Rational error bounds including marker energy, phase integral, two grids, and every point of [the plotted data](../../../papers/records-2026-12-25/Inside-R120/curves.js). |
| [Two preparations](../../../papers/records-2026-12-25/Inside-R120/Bridge/dual.py) | [Transcript](../../../papers/records-2026-12-25/Inside-R120/Bridge/dual.txt) | Flag probabilities to inverse speed moment to coupling, withheld preparation, spectator change. Reads the verified classical transcript for comparison. |
| [Finite reader](../../../papers/records-2026-12-25/Inside-R120/Finite/check.py) | [Transcript](../../../papers/records-2026-12-25/Inside-R120/Finite/check.txt) | Exact rational performance checks, finite area grids, entropy and determinant tests, reversible readers, failed coarse grid. |

All inputs are mathematical preparations or simulations. Replaying the numerical checks tests the implementation and the examples. Independent experimental confirmation is outstanding.
