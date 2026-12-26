# Reproducing R233

[Guide](README.md) · [Manifest](SHA256SUMS.txt) · [Replay script](verify.py)

Extract the archive and work from Inside-R233. Run with Python assertions enabled. The reference environment uses Python 3.12. The seven calculations require only the standard library.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Portable mode checks the hash manifest, saved Lean reports, local links, formula delimiters and the figure constants. Normal mode also recomputes all seven calculation reports. Rounded transcendental and quadrature values can vary on another platform. Inspect any mismatch. Browser mode requires Python Playwright and an installed Chromium-family browser. It checks 644 spatial configurations and 606 pressure substitutions per viewport at widths 320, 390, 800 and 1280 pixels, including horizontal fit.

For a fresh proof replay use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. Run from that project directory.

~~~console
lake env python -B /absolute/path/to/Inside-R233/verify.py --lean
~~~

The reference environment uses Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. The --lean and --browser options can be used together. The verifier compiles [Record.lean](Record.lean) in a temporary directory with warnings treated as errors and compares all 20 [dependency reports](Record-log.txt). Allowed standard dependencies are propext, Classical.choice and Quot.sound.

## What Lean checks

| Declarations | Scope |
|---|---|
| integrate, upper_cos, upper_sin, lower_cos, curved_gap | Derivative comparison, polynomial trigonometric bounds and the spherical gap. |
| sphere_certificate, hyperbolic_certificate, geometric_input | Spherical and hyperbolic curvature estimates given the stated geometric inequalities, and numerical conversion to the expansion test. |
| mixed_cancel, resolve, no_hessian | The scalar cancellation from commuting mixed derivatives, the explicit six-element basis for symmetric matrices and vanishing of a bilinear form tested on all pairs of basis elements. |
| doubling, rate, paired_readings | Product formula, mismatched clock-bank bound given a lower sine bound and absolute amplitude error, and coefficient rearrangement. |
| chord, gap_control, density_separation | The global convexity bound forces control between the sample points. The stronger local convexity condition then precludes all four readings being close to the reference. Includes the stated spacing and tolerance constants. |
| scales, inventory, pressure_directions | Propagation of the two secant errors to the coupling and curvature, the inventory inequality and exact arithmetic of the six pressure directions. |

The last step of the Hessian argument cannot certify its assumptions. In particular Lean has not checked the functional calculus on germs, graph variations, classification of the flux, evolution or physical preparation. The field equations, geometric embedding steps, continuous transport, statistical assumptions, gate construction and much of the analysis of the clocks also rely on written mathematics. No end-to-end formal theorem of gravity or the wider programme is asserted.

## Computed evidence

| Program and report | Independent question |
|---|---|
| [intrinsic.py](intrinsic.py) · [outputs](intrinsic.txt) | Ranks of the coordinate, curvature, tilt and stress matrices. Positive stream weights, and the two normal energies at fixed geometry. |
| [bridge.py](bridge.py) · [outputs](bridge.txt) | Twelve beams plus dust, energy budget, three-window calibration estimates and latch comparison. |
| [geometry.py](geometry.py) · [outputs](geometry.txt) | Rational error constants and numerical configurations for both signs of curvature, including the four-site ambiguity. |
| [light.py](light.py) · [outputs](light.txt) | Compensated source, label permutations, early arrival cones, finite counts and illustrative detector failures. |
| [clock.py](clock.py) · [outputs](clock.txt) | Link decision constants and clock aliases, return deadline and combined error budget. |
| [expansion.py](expansion.py) · [outputs](expansion.txt) | Exact guard inequalities, reciprocal stress checks, phase samples and integration by parts. |
| [density.py](density.py) · [outputs](density.txt) | Bounds on the effective samples, phase winding and precision scaling, plus local nearly matching histories. |

All measured-looking values are calculations within specified models. The programs do not download or analyze observational data.
