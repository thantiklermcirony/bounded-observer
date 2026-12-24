# R120 verification guide

[Overview](README.md) · [Interactive paper](index.html) · [Replay script](verify.py) · [Checksums](SHA256SUMS.txt)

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
| [Load](Inverse/Load.lean) · [5 reports](Inverse/Load-log.txt) | Even cube interpolation, compensated pressure, area identity, shearing test, lapse. |
| [Meter](Meter/Meter.lean) · [9 reports](Meter/Meter-log.txt) | Kinetic determinant, angular energies, flux to flag identity, inversion, separation and finite mixtures. |
| [Harmonic](Meter/Harmonic.lean) · [7 reports](Meter/Harmonic-log.txt) | Complete arithmetic equivalence between the transparency condition after scattering reduction and the generated integer sequence, including descent. |
| [Clock](Record/Clock.lean) · [10 reports](Record/Clock-log.txt) | Scalar parts of the packet, moment, dispersion and calibration arguments. |
| [Link](Bridge/Link.lean) · [8 reports](Bridge/Link-log.txt) | Endpoint inversion, independent hidden energy, intercept, hidden-copy obstruction and agreement equation. |
| [Finite](Finite/Finite.lean) · [7 reports](Finite/Finite-log.txt) | Trigonometric and scalar inequalities used in finite detector and return estimates. |

The script matches theorem declarations and dependency reports and inspects their listed axioms. There is no claim of a machine-checked derivation of field dynamics, inverse scattering, density-operator tomography, null Lagrangian classification or the full resource theorem. In particular the integer proof starts after the condition for transparency has been obtained analytically.

## Reproducing the estimates

| Calculation | Output | Coverage |
|---|---|---|
| [Directional load](Inverse/check.py) | [Transcript](Inverse/check.txt) | Exact ranks and polynomial identities, finite simulated campaigns with gravitational backreaction. |
| [Angular apparatus](Meter/check.py) | [Transcript](Meter/check.txt) | Kinetic metric, matched charges, wave solution, nine direct integrations, 45 finite interactions, harmonic enumeration and exact statistical tails. |
| [Band bounds](Meter/bounds.py) | [Transcript](Meter/bounds.txt) | Rational enclosures used before the Lean comparison. |
| [Packets](Record/check.py) | [Transcript](Record/check.txt) | Finite expansion, exact decision ceilings, Fourier synthesis, mixed-state recovery checks and a linear-dispersion counterexample. |
| [Sweep](Record/sweep.py) | [Transcript](Record/sweep.txt) | Three-grid two-mode reconstruction, 360 perturbations, a discretized hidden direction. |
| [Gravity readout](Bridge/check.py) | [Transcript](Bridge/check.txt) | Endpoint and filtered-speed algebra, spectator recovery, finite trials, packet simulation. |
| [Local density](Bridge/local.py) | [Transcript](Bridge/local.txt) | Rational error bounds including marker energy, phase integral, two grids, and every point of [the plotted data](curves.js). |
| [Two preparations](Bridge/dual.py) | [Transcript](Bridge/dual.txt) | Flag probabilities to inverse speed moment to coupling, withheld preparation, spectator change. Reads the verified classical transcript for comparison. |
| [Finite reader](Finite/check.py) | [Transcript](Finite/check.txt) | Exact rational performance checks, finite area grids, entropy and determinant tests, reversible readers, failed coarse grid. |

All inputs are mathematical preparations or simulations. Replaying the numerical checks tests the implementation and the examples. Independent experimental confirmation is outstanding.
