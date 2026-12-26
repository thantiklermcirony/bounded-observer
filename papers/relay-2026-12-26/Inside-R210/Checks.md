# Reproducing R210

[Guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Use Python 3.12 with assertions enabled. The portable check needs only the standard library. The default adds all seven calculations, using NumPy and SciPy. A browser run also needs the Python Playwright package and a Chromium-family executable. From the extracted directory run

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

For a fresh Lean check, use the [pinned formal environment](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From that project run

~~~console
lake env python -B /absolute/path/to/Inside-R210/verify.py --lean
~~~

The environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. Browser and Lean flags can be combined. The verifier checks all listed bytes, internal Markdown link targets and saved dependency reports. Lean mode recompiles in a temporary directory with warnings treated as errors. Numerical reports compare at the printed precision. Last-digit differences across numerical libraries should be inspected.

## What the checker covers

There are 35 declarations with saved dependency reports. Only the Lean option performs a fresh compilation.

| File | Count | Claim checked | Report |
| --- | ---: | --- | --- |
| [Transfer](Transfer.lean) | 3 | Elimination of drift, its numerical lower bound and the KS contradiction for the stated input intervals | [Log](Transfer-log.txt) |
| [Shell](Shell.lean) | 5 | Scalar ray inequalities and uniqueness of coefficients for two distinct roots | [Log](Shell-log.txt) |
| [Locality](Locality.lean) | 9 | Positive-error aperture inequality, finite shell cost and obstruction on dyadic scales, conditional on the integral estimates | [Log](Locality-log.txt) |
| [Barrier](Barrier.lean) | 7 | Finite spectral sums, growth between two readings, and vanishing of positive-energy weights in the equality case | [Log](Barrier-log.txt) |
| [Budget](Budget.lean) | 11 | Energy tail iteration and finite bounds with an extra charge cost, assuming the spectral event inequalities | [Log](Budget-log.txt) |

The verifier compares names and saved outputs and limits the reported axioms to propositional extensionality, classical choice and quotient soundness. The continuum arguments in [Shell](Shell.md), [Locality](Locality.md), [Barrier](Barrier.md), [Device](Device.md), [Clock](Clock.md), [Pair](Pair.md) and [StressInverse](StressInverse.md) are written mathematical arguments. They require review. Neither the analytic hypotheses nor the experimental data were derived in Lean.

## Numerical checks

* [Transfer](transfer.py) evaluates the energy prediction and the printed-error boxes. It checks that the three-error KS diagonal box is inside the larger Lean hypothesis box. [Results](transfer.txt)
* [Lattice](lattice.py) checks doubling along three rays with rational interval endpoints. The source is [MILC Table 6](https://arxiv.org/pdf/hep-lat/9712010#page=21). Inputs are [pions](Table6.csv) and [selected rho energies](Transfer.csv). [Method](Transfer.md) · [Results](lattice.txt)
* [Shell](shell.py) reconstructs from 66 variances in 120 synthetic tests with coordinate changes, different speeds and mixtures. The finite mode sums test the moment algebra. They do not satisfy or verify the continuous causal assumptions. [Results](shell.txt)
* [Locality](locality.py) tests Poisson weights, strip geometry, positive spectral mixtures, scalar optimization, finite lower sums and compact-filter factors. [Results](locality.txt)
* [Device](device.py) checks reversible recoil blocks and a failed no-recoil alternative, finite battery examples, four clock chains and energy cost bounds. The finite-dimensional cases check gate algebra. A discrete swap is not a source in infinite space. [Results](device.txt)
* [Pair](pair.py) compares coherent-state readouts with 150 direct projections and checks detector gains and wrong-speed examples in the limiting formulas. It does not simulate propagation or hardware. [Results](pair.txt)
* [Stress](stress.py) checks the inverse multiplicities at supplied onsets, integrated scalar formulas, the exact determinant of the printed matrix, 3,276 cycle traces and a sign ambiguity. It does not extract data from a stress experiment. [Results](stress.txt)

The [viewer](index.html) is self-contained. The browser run compares the inputs with both tables and every combination of the four ray settings and 81 slider positions with 32-corner extrema. It checks 1,400 lower bounds per width against the unique stationary point of the cost function. Four window widths are tested. The display rounds the logarithmic lower bound down to four significant figures. Numerical outputs here are diagnostics. Formal verification of the selected lattice contradiction uses the wider rational bounds directly.
