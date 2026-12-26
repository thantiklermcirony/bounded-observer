# Verification and reading limits

[Guide](README.md) · [Manifest](SHA256SUMS.txt) · [Offline verifier](verify.py)

From the extracted Inside-R213 directory use Python 3.12 with assertions enabled. The first command uses only the standard library. The others run the calculations. Browser mode additionally requires Python Playwright and a Chromium-family executable.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Numerical replay here used NumPy 2.3.5 and SciPy 1.17.0. The output comparison is at printed precision. Inspect any platform differences, including final digits. The portable check matches the manifest, local Markdown targets and saved dependency logs. Only the following mode recompiles Lean. Use the [pinned formal environment](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From its project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R213/verify.py --lean
~~~

Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e was used for the replay. The browser and Lean flags can be combined. Compilation uses temporary outputs, with warnings as errors. Each theorem has a dependency report. The verifier admits only the standard dependencies propext, Classical.choice and Quot.sound.

## What the 61 Lean statements cover

[Alignment.lean](Alignment.lean) and its [20 dependency reports](Alignment-log.txt) verify the root identities and signs, agreement and recovery on nine labels, and the construction hiding a discrepancy for at most eight. [Readout.lean](Readout.lean) and its [11 dependency reports](Readout-log.txt) verify the tuning and amplitude inequalities, the finite doubling step, the phase bounds and a rejection criterion with errors.

[Cost.lean](Cost.lean) and [five reports](Cost-log.txt) cover the derivative and energy estimates, Grönwall argument, cost and retained sign margin. [Record.lean](Record.lean) and [15 reports](Record-log.txt) check the local level and velocity inequalities and both decisions. [Weak.lean](Weak.lean) and [10 reports](Weak-log.txt) check the weighted square estimates and decision margins for the two integrated readings.

These files take the relevant analytic relations as inputs. The field-to-norm estimates, finite propagation, record dynamics, integration by parts, wave scattering, the integral estimates that supply the error bound, the detector factorization, localization of nonlinear solutions, spectral theory, the sky optimization and the physical interpretation are arguments on paper. The dependency reports do not certify them.

## Numerical checks

| Source and recorded output | What to inspect |
| --- | --- |
| [pulse.py](pulse.py) · [run](pulse.txt) | Four profiles, exact square pulse, isolated zeros, transparent long-tail limit |
| [readout.py](readout.py) · [run](readout.txt) | Two phases and single-phase ranges, varied speeds and scales |
| [closed.py](closed.py) · [run](closed.txt) | Coupled finite differences, discrete energy, changes with mesh and seed |
| [record.py](record.py) · [run](record.txt) | 64 homogeneous preparations, radial evolution, the retained point failure and recovery on four meshes |
| [samples.py](samples.py) · [run](samples.txt) | Sample peak and number density for square-pulse examples |
| [train.py](train.py) · [run](train.txt) | Transfer powers against direct integration at growing and cancelling spacings |
| [radiation.py](radiation.py) · [run](radiation.txt) | Independent integration of rates and moments, massive threshold |
| [sky.py](sky.py) · [run](sky.txt) | Published summary inputs, constraints, extrema, robustness and M87 scenarios |
| [width.py](width.py) · [run](width.txt) | Tilted Dirac spin sums, gauge identity, rate bound and conditional distances |

The [interactive page](index.html) is offline. Browser verification runs 12 detector settings, four record pairs and five sky selections at four viewport widths. It compares the JavaScript oscillator with the Python integrator and samples the displayed models against the recomputed optimizer. Browser checks also exercise the map and local links.

No replay downloads observational events. [Sky](Sky.md) gives the sources, statistical conventions and model assumptions behind the transcribed inputs. Numerical checks cannot validate those assumptions.
