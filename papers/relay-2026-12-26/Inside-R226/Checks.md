# Verification and reading limits

[Guide](README.md) · [Manifest](SHA256SUMS.txt) · [Offline verifier](verify.py)

From the extracted Inside-R226 directory use Python 3.12 with assertions enabled. The first command uses only the standard library. The others run the calculations. Browser mode additionally requires Python Playwright and a Chromium-family executable.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Numerical replay here used NumPy 2.3.5. The output comparison is at printed precision. Inspect any platform differences, including final digits. The portable check matches the manifest, local Markdown targets and saved dependency logs. Only the following mode recompiles Lean. Use the [pinned formal environment](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From its project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R226/verify.py --lean
~~~

Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e was used for the replay. The browser and Lean flags can be combined. Compilation uses temporary outputs, with warnings as errors. Each theorem has a dependency report. The verifier admits only the standard dependencies propext, Classical.choice and Quot.sound.

## Formal scope

The 27 statements in [Rulers.lean](Rulers.lean) have [saved dependency reports](Rulers-log.txt). They cover the following parts.

* Evaluation, degree and five-point vanishing of quartics. The warped-scale contradiction and the fixed-coupling coefficient comparison in [Joint](Joint.md).
* The two derivatives of a squared factor, rigidity of the normalized quartic coefficients in a finite affine chart, the resulting two scalar invariants, identities for the four-ruler example, the two wave refits and a strict residual sign.
* A two-row linear uniqueness test, scalar multiplier uniqueness, integer critical degrees and cancellation of an additive common force.
* The odd-degree obstruction over real polynomials, its cubic and linear cases, the dust wave refit and derivative cancellation, the three-event weighted residual, its lower bound and attainment.

The Lean file starts from the indicated algebraic inputs. It does not formalize differential geometry, the extraction of those inputs from experiments, completeness of the projective argument including infinity, the distributional support theorem, the Einstein or matter equations, or a theorem about nature. There is no single Lean theorem proving the whole chain.

* The polynomial degree restriction on dimensions at least four, five-dimensional scalar refit and the expanding-to-contracting rate identity.

## Replays and limits

| Script and saved output | What it checks |
| --- | --- |
| [carrier.py](carrier.py) · [output](carrier.txt) | Exact proper-time change, wave operators, current and sharp fit error at the chosen three events, including the all-column perturbation threshold. |
| [dimension.py](dimension.py) · [output](dimension.txt) | Rational samples of the expanding and contracting five-dimensional backgrounds, comoving counts and normalized wave equations. |
| [joint.py](joint.py) · [output](joint.txt) | Exact first and second metric jets, curvature, scalar and angular fields, stress and two normalized probe rows at rational points. Includes the negative-energy comparison with no angular term. |
| [scale.py](scale.py) · [output](scale.txt) | Rational interpolation, polynomial roots, coefficient refits, positive mass squares and held-out events. |
| [amplitude.py](amplitude.py) · [output](amplitude.txt) | Numerical derivatives, internal and spacetime curvature, critical power and a failed common-scale test. |
| [paths.py](paths.py) · [output](paths.txt) | Rank of a finite directional design, force separation, bounded errors, loops and wave comparison. |
| [tides.py](tides.py) · [output](tides.txt) | Shape and curvature calculations, resolution limits, hidden layers and focusing. |
| [gravity.py](gravity.py) · [output](gravity.txt) | Directional certificate, finite beams and counterexamples with moving readers. |

Browser mode checks both records, two presets and independently computed values at several parameter settings. It tests all 199 displayed curvatures of the second experiment and checks for horizontal overflow at four widths. Everything is local. No result here uses patient records, new astronomical data or a quantum experiment.

The sample calculations test formulas at controlled inputs. Agreement in them cannot establish generality of a differential argument. The claims in [Carrier](Carrier.md) need independent checking of the inference from current equality and the passage from local to global scale. [Joint](Joint.md) fixes the same covariant stress or uses a specified wave map. [Gravity](Gravity.md) instead investigates a physical condition for the gravitational law. No replay supplies the missing experimental evidence.
