# Verification and reading limits

[Guide](README.md) · [Manifest](SHA256SUMS.txt) · [Offline verifier](verify.py)

From the extracted Inside-R211 directory use Python 3.12 with assertions enabled. The first command uses only the standard library. The others run the calculations. Browser mode additionally requires Python Playwright and a Chromium-family executable.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Numerical replay here used NumPy 2.3.5, SciPy 1.17.0 and SymPy 1.14.0. The output comparison is at printed precision. Inspect any platform differences, including final digits. The portable check matches the manifest, local Markdown targets and saved dependency logs. Only the following mode recompiles Lean. Use the [pinned formal environment](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From its project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R211/verify.py --lean
~~~

Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e was used for the replay. The browser and Lean flags can be combined. Compilation uses temporary outputs, with warnings as errors. Each theorem has a dependency report. The verifier admits only the standard dependencies propext, Classical.choice and Quot.sound.

## Forty formal statements

| Source | Count | Exact scope | Log |
| --- | ---: | --- | --- |
| [Balance](Balance.lean) | 11 | Positive triangle relations, separable gains, symmetrization and unique bilinear extension for spanning inputs | [Report](Balance-log.txt) |
| [Lift](Lift.lean) | 12 | Graph inclusions, uniqueness of shifted solutions, commutant orbits and extension from a core under explicit abstract premises | [Report](Lift-lean.txt) |
| [Growth](Growth.lean) | 8 | Dominant exponential, two tails and constancy of finite sums of the specified form | [Report](Growth-log.txt) |
| [Detector](Detector.lean) | 9 | Geometry of each displaced pair and strict factor 217 for integrable averages with a shared finite positive measure | [Report](Detector-log.txt) |

The continuum field statements are analytical arguments. In particular no Lean theorem here constructs the quantum fields, proves the modular or complex continuation theorems, proves the entire growth implication, or verifies the interpretation of detector readings. The formal count records components, including intermediate lemmas.

## Six calculations and one interactive experiment

| Source | Content | Output |
| --- | --- | --- |
| [skew.py](skew.py) | Exact two-plane generation of all six generators, gain correction, all four omissions | [Numbers](skew.txt) |
| [scaling.py](scaling.py) | Angular integration, power comparisons, Gaussian pulse costs | [Numbers](scaling.txt) |
| [cycles.py](cycles.py) | Exact triangles, independent Bessel integrals, drift and gain recovery | [Numbers](cycles.txt) |
| [screen.py](screen.py) | Real records, finite tilt errors and disjoint products on synthetic frequencies | [Numbers](screen.txt) |
| [detectors.py](detectors.py) | Rational aperture bounds and finite space and time averaging | [Numbers](detectors.txt) |
| [interaction.py](interaction.py) | Independent numerical evaluation of a published form factor and reconstruction of a phase in one space dimension | [Numbers](interaction.txt) |

The [interactive page](index.html) runs offline. Browser mode compares displayed values against independent formulas at four screen widths, tests the controls, checks the linked local targets and checks for page errors and horizontal overflow. The arc in the detector thought experiment corresponds to the normalized factor $(\cos^2\theta+\sin^2\theta/c^2)^{-4}$ for fixed nonzero mixing. The bar comparison uses the massless examples. There are no new experimental measurements, clinical data or fits to natural constants in this package.
