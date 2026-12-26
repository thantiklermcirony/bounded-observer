# Reproducing the measurement tests

[Guide](README.md) · [Manifest](SHA256SUMS.txt) · [Verifier](verify.py)

Extract the archive and work inside Inside-R235. Use Python with assertions enabled. Python 3.12.14 was used in the reference replay. The six calculations use the standard library alone.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Portable mode checks the manifest, theorem dependency reports, formula delimiters and local links. Default mode also recalculates all six saved Python reports. Python Playwright and an installed Chromium-family browser are needed for the browser option only. At each of four viewport widths it checks 216 input settings and four presets. The check compares the page with a separate endpoint calculation, using an analytic integral for the isotropic term and a finer grid for the oscillatory term. Numeric results can vary across platforms. Inspect any discrepancies in the printed digits. The verification script treats differences as failures.

For a fresh proof run use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R235/verify.py --lean
~~~

The reference build uses Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. The --lean and --browser options can be combined. Compilation uses a temporary directory with warnings treated as errors.

## What the 20 Lean statements cover

[Lean source](Record.lean) · [Dependency reports](Record-log.txt)

| Declarations | Formal statement |
|---|---|
| finite_probes | On a compact prior, continuous individual scalar queries that jointly distinguish the values of a continuous response admit a finite menu with a common positive separation threshold at every requested accuracy. |
| timing_error, timing_resolution, half_gap | Basic paired errors, precision scaling and two-input lower bound. |
| recover_time_space, recover_space, recover_cross, recover_spatial_gradient, displaced_reading | Reconstruction identities for the fan and cancellation of common second-order terms after differencing. |
| product_estimate, rotation_det, wave_density, energy_split | Product inequality and scalar parts of the circular-wave identities. |
| balanced, share | Balanced actions and the two-channel decoder. |
| common_loss, binary_variance, residual_centering | Squared loss, variance of a bit and finite-sum centering underlying the sampling result. |
| cell_resource, lost_signal | Last arithmetic step of the passive cell bound and cancellation identity. |

Only propext, Classical.choice and Quot.sound are allowed as dependencies in the reports. The formalization is partial. It excludes Lorentzian optimization, the full geometry and stability proofs, analytical limits, infinite-dimensional inverse problems, the gravitating device and quantum evolution inequalities. The included [R234 analytical basis](Base.md) reproduces sections 1–7 with links adapted. Its earlier Lean results are outside this count.

## Calculation coverage

| Program and results | Scope |
|---|---|
| [clocks.py](clocks.py) · [report](clocks.txt) | 72 rational timelike fans, 288 endpoint simulations, concentration exponents. |
| [transport.py](transport.py) · [report](transport.txt) | Integrated metric, frequency products, 240 coordinate parallel-transport simulations. |
| [inversion.py](inversion.py) · [report](inversion.txt) | Exact transport identities, equal-moment constructions and quadrature checks. |
| [sampling.py](sampling.py) · [report](sampling.txt) | Finite estimator bias and variance, 10,920 exact synthetic inputs on 252 adaptive paths. |
| [device.py](device.py) · [report](device.txt) | 80 Ricci substitutions, 7,344 rational decoder cases, mode and passive cell simulations. |
| [force.py](force.py) · [report](force.txt) | 100 saturating qubit examples, 80 noncommuting control sequences and four nonlinear couplings. |

These checks exercise parts of the arguments. None is a laboratory test or a formal verification of an entire physical claim. The research requires independent review.
