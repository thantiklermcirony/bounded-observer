# R173 verification map

[Guide](README.md) · [Verifier](verify.py) · [Internal SHA-256 list](SHA256SUMS.txt)

## What the combined theorem actually proves

The archive contains **40 named Lean statements**, including intermediate algebra and calculus. [Interval.spacetime](Interval.lean) derives the squared clock factor and the interval identity for a displacement, using two normalized round trips with distinct gap ratios. It calls the route and dispersion results before reducing each moving measurement to a scalar equation.

Read the structures as part of the theorem. The input is a family of routes in a real normed space and its dual. The norm supplies an analysis topology and error bounds. It is not identified with a measured physical metric. A Clock supplies a symmetric invertible form and inverse. Positivity on tested directions and the speed range enter explicitly. No prescribed numerical form enters.

* Bench and nullTest specify linear addition of legs, a spanning assembly, access to positive comparisons and vanishing slopes on tested closed routes. The experiment has to justify that the leg data represent group travel and momentum.
* probe requires fixed-frequency tangent coverage, a symmetry check from the Hessian and injectivity of the recovered map. Ray and pairTest take the first two response equations, a common rod scaling between transverse rays and the measured nulls. The derivative lemmas verify calculus identities. The identification of these inputs from physical rays and the full-surface coverage argument are on paper.
* Run connects the rays via paths covered by the tests and differentiable energy data. It includes the Doppler equation, flight direction and rest reading. Return supplies opposite legs with the same rest frequency and the finite-speed comparison. In the code the rest gap ratio is specified by the measured squared rest phase, divided by frequency squared and rest length squared, subtracted from one. Interval.gap transports this to the moving ray. Interval.spacetime applies to every time increment on the tested rod. Extending to other rods by polarization is a written step.

| File | Count | Role | Dependency report |
| --- | ---: | --- | --- |
| [Routes](Routes.lean) | 6 | Closure, factorization, finite error, tangent symmetry | [Output](Routes-log.txt) |
| [Phase](Phase.lean) | 7 | Derivative identities, transverse cancellation and momentum map | [Output](Phase-log.txt) |
| [Shell](Shell.lean) | 5 | Inverse law and integrated dispersion | [Output](Shell-log.txt) |
| [Motion](Motion.lean) | 7 | Finite-speed scalar phase algebra, clock and interval | [Output](Motion-log.txt) |
| [Relay](Relay.lean) | 4 | Reference return, stability, energy law and moving pair coefficients | [Output](Relay-log.txt) |
| [Beats](Beats.lean) | 5 | Propagation of a reference between levels, envelope, mass and error bounds | [Output](Beats-log.txt) |
| [Interval](Interval.lean) | 6 | Chain from the supplied route and ray tests to the interval | [Output](Interval-log.txt) |

The classical orbit arguments, quantum constructions, scalar-field variations, dispersion counterexamples, conversion mechanisms and rotation interpretation have written arguments or numerical tests. Their full derivations have not been checked in Lean. The separate studies provide no independent physical confirmation of the premises of Interval.spacetime.

## Programs

| Program | Check | Saved output |
| --- | --- | --- |
| [rays.py](rays.py) | Stationary solutions by Newton iteration, oblique frames, nonlinear and Galilean controls | [Transcript](rays.txt) |
| [carriage.py](carriage.py) | Energy-conserving reflections, reversal and two action derivatives | [Transcript](carriage.txt) |
| [smooth.py](smooth.py) | Return of three smooth particles, convergence and leading interaction coefficients | [Transcript](smooth.txt) |
| [quantum.py](quantum.py) | Free reference, continuum and lattice propagators, orientation and finite counts | [Transcript](quantum.txt) |
| [bulk.py](bulk.py) | Scalar balance conditions, stiffness, curvature and two-speed fluid | [Transcript](bulk.txt) |
| [beats.py](beats.py) | Offsets in a moving energy law, charge comparisons | [Transcript](beats.txt) |
| [rotation.py](rotation.py) | Nine directed responses and rounded published phase fits | [Transcript](rotation.txt) |

## Reproduction

Using Python with assertions enabled, run from the extracted directory. The first command checks digests, local Markdown targets and saved Lean reports. The second adds all seven calculations. The third also needs Playwright and a local Chromium-family browser.

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/browser"
```

The interactive page works offline. Its replay checks 319 combinations of controls at each of four widths, including the displayed excess, inverse formulas, keyboard, presets, links, errors and overflow. The page was inspected separately at widths of 320 and 1180 pixels.

For Lean use the [pinned formal environment](https://github.com/thantiklermcirony/bounded-observer/tree/d6339a17acb6340407608318b5cdc2bb75fcf060/papers/one-law-2026-12-17/formal) after building dependencies. Set PATH and LEAN_PATH so the compiler and libraries resolve from the verifier's working directory, using absolute paths if necessary.

```text
lake env python -B "/absolute/path/to/Inside-R173/verify.py" --lean
```

The script builds in a temporary directory with warnings as errors. It checks printed dependencies against the reports, allowing only propext, Classical.choice and Quot.sound. Lean and browser flags can be combined. Reference environment with Python 3.12.14, NumPy 2.3.5, Playwright 1.66.1 with Edge, Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. Floating-point transcripts can vary with platform and rounding.
