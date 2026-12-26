# Reproducing R200

[Guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Use Python 3.12 with assertions enabled. The portable check needs only the standard library. The default adds all six calculations, using NumPy. A browser run also needs the Python Playwright package and a Chromium-family executable. From the extracted directory run

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

For a fresh Lean check, use the [pinned formal environment](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From that project run

~~~console
lake env python -B /absolute/path/to/Inside-R200/verify.py --lean
~~~

The environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. Browser and Lean flags can be combined. The verifier checks all listed bytes, internal Markdown link targets and saved dependency reports. Lean mode recompiles in a temporary directory with warnings treated as errors. Numerical reports compare at the printed precision. Last-digit differences across numerical libraries should be inspected.


## The formal chain

The primary Lean endpoint is [Transfer.fromPairs](Transfer.lean). It quantifies over a connected open set in three dimensions. It assumes the group-velocity and Hessian identifications, positive curvature, differentiability and the limiting comparison formulas with a positive common calibration. It then uses asymptotic two-way comparison inequalities to obtain one positive mass and fixed origins on the whole patch.

| Source and dependency record | Declarations | Scope |
|---|---:|---|
| [Motion.lean](Motion.lean) · [log](Motion-log.txt) | 5 | Polarization, the scalar derivative, symmetry of mixed derivatives, constancy on a connected patch and integration of the energy. |
| [Record.lean](Record.lean) · [log](Record-log.txt) | 8 | Product and normalization derivatives, contrast as a symmetric form and reduction to the positive energy sheet. |
| [Transfer.lean](Transfer.lean) · [log](Transfer-log.txt) | 4 | Equality from limits, propagation of errors, the finite channel obstruction and the combined mass theorem. |
| [Weight.lean](Weight.lean) · [log](Weight-log.txt) | 5 | Double eigenvalue at a regular point, a normal-geodesic identity and the fourth-order obstruction given the Taylor coefficients. |

The verifier compares theorem names, counts and printed dependencies. The allowed standard axioms are propositional extensionality, classical choice and quotient soundness. The 22 declarations include intermediate lemmas. The code does not formalize a derivation of soft records from quantum field theory, existence of accessible channels, the Taylor or angular integral limits, the full harmonic classification, the transitive-group classification or the empirical assumptions.

## Computational reports

The reference environment uses Python 3.12.14 with NumPy 2.3.5. All input numbers and source links for the historical comparison are in the package. Raw experimental events are unavailable here. No network connection is needed for the replay.

| Program · saved report | Coverage |
|---|---|
| [collision.py](collision.py) · [output](collision.txt) | 250 exact-law comparisons, 150 perturbed examples, 240 small-error polarization tests and 200 tests of a control that can access a second register. |
| [finite.py](finite.py) · [output](finite.txt) | Rational enclosures for energy, speed, contrast, limiting overlap and transfer cost in the R199 example. |
| [weight.py](weight.py) · [output](weight.txt) | Change of coordinates, differentiated angular metric, 61 tests of the step surface and three finite fourth-order series checks. |
| [anisotropy.py](anisotropy.py) · [output](anisotropy.txt) | 640 frame comparisons, collision and derivative checks, and 1,920 signed step tests. |
| [soft.py](soft.py) · [output](soft.txt) | 120 current integrals, 400 recoil cases, 150 neutral-target comparisons and the costs and biases of selection. |
| [evidence.py](evidence.py) · [output](evidence.txt) | Published electron and ion readings, model exclusions, a free-scale alternative, a blind orientation and 160 synthetic recoil identities. |

The [interactive test](index.html) uses the square root and a perturbed law with an additive term equal to 0.10 times momentum squared. The fixed third display summarizes the conservative R199 bounds. Browser mode checks 952 settings for each continuous model, the fixed example, the energy match, both contrasts, their ratio and local links at four screen widths. It recomputes the contrasts using the hyperbolic cosine from the velocities. The interface uses rapidity differences and inverse hyperbolic sine. The variable models are illustrations. The fixed lower ratio is certified by the separate rational calculation.
