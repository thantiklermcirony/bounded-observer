# Verification and reading limits

[Guide](README.md) · [Manifest](SHA256SUMS.txt) · [Offline verifier](verify.py)

From the extracted Inside-R219 directory use Python 3.12 with assertions enabled. The first command uses only the standard library. The others run the calculations. Browser mode additionally requires Python Playwright and a Chromium-family executable.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Numerical replay here used mpmath 1.3.0. The output comparison is at printed precision. Inspect any platform differences, including final digits. The portable check matches the manifest, local Markdown targets and saved dependency logs. Only the following mode recompiles Lean. Use the [pinned formal environment](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From its project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R219/verify.py --lean
~~~

Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e was used for the replay. The browser and Lean flags can be combined. Compilation uses temporary outputs, with warnings as errors. Each theorem has a dependency report. The verifier admits only the standard dependencies propext, Classical.choice and Quot.sound.

## Scope of formal verification

| Source | Statements | Checked ingredients |
|---|---|---|
| [Surface](Surface.lean) · [log](Surface-log.txt) | 7 | Fourth and eighth ray inequalities, visibility on the support, the hidden mass test, reciprocal and error estimates |
| [Plane](Plane.lean) · [log](Plane-log.txt) | 2 | Given the scalar surface and eighth-order tests and the geometric rigidity implication, every generator power on the observed plane agrees with the two-wave model |
| [Record](Record.lean) · [log](Record-log.txt) | 8 | Return identity, degree and storage powers, energy inequality, timing and rescaling algebra |

The Lean checks do not prove the complete measurement, device or nonlinear theorems. The analytic PDE steps, connection of integrals to the coefficient tests, estimates for recovery and physical assumptions remain written arguments for independent review.

## Calculation map

- [record.py](record.py) · [output](record.txt) reconstructs a two-wave system from 490 generated final displacement moments and tests a rescaled trial.
- [cost.py](cost.py) · [output](cost.txt) tests the readout norm and short time law. The [browser](index.html) independently computes a shorter series.
- [blind.py](blind.py) · [output](blind.txt) tests the uncalibrated pulse experiment in an isotropic restriction and checks the index and time node design.
- [identities.py](identities.py) · [output](identities.txt) checks recorder, dispersive and nonlinear identities with exact fractions and integers.

See [Experiment](Experiment.md) for normalization and numerical limitations. The scripts do not contact a device or fetch external data. Browser replay compares the norm and upper bound with Python, tests the decision at four error settings and checks page widths of 320, 390, 800 and 1280 pixels.
