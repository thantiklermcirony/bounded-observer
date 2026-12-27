# Reproduce R268

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R268. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5 and SciPy 1.17.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake build InsideKernel.Law
lake env python -B /absolute/path/to/Inside-R268/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs twenty calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

Four new calculations are followed by sixteen replays retained from R267 and its dependencies.

| Script | Subject | Log |
|---|---|---|
| [shell.py](shell.py) | Matched phase and calibration at fixed coefficients | [shell.txt](shell.txt) |
| [fixed.py](fixed.py) | Unfiltered asymptotics and inverse frequencies | [fixed.txt](fixed.txt) |
| [recover.py](recover.py) | Fast phase masks and resolution | [recover.txt](recover.txt) |
| [meeting.py](meeting.py) | Monitored fast clocks with two detectors | [meeting.txt](meeting.txt) |
| [counts.py](counts.py) | Reconstruction and two-tick joint test | [counts.txt](counts.txt) |
| [parity.py](parity.py) | Position-only two-carrier records | [parity.txt](parity.txt) |
| [precision.py](precision.py) | Trial budgets and crossover | [precision.txt](precision.txt) |
| [cost.py](cost.py) | Free-flight parity response | [cost.txt](cost.txt) |
| [exchange.py](exchange.py) | Comparison preserving species counts | [exchange.txt](exchange.txt) |
| [charge.py](charge.py) | Conserved pulse and actuator loophole | [charge.txt](charge.txt) |
| [noise.py](noise.py) | Approximate agreement at three speeds of propagation | [noise.txt](noise.txt) |
| [stay.py](stay.py) | Earlier calibrated stay step | [stay.txt](stay.txt) |
| [beat.py](beat.py) | Earlier angle clock | [beat.txt](beat.txt) |
| [contact.py](contact.py) | Earlier weak single-clock experiment | [contact.txt](contact.txt) |
| [twin.py](twin.py) | Earlier four clock outcomes | [twin.txt](twin.txt) |
| [implementation.py](implementation.py) | Earlier matched-derivative comparison | [implementation.txt](implementation.txt) |
| [scale.py](scale.py) | Earlier rate tests | [scale.txt](scale.txt) |
| [three.py](three.py) | Earlier three-carrier comparison | [three.txt](three.txt) |
| [meet.py](meet.py) | Base spectral law | [meet.txt](meet.txt) |
| [archive.py](archive.py) | Base finite detector | [archive.txt](archive.txt) |

The browser tests compare every saved row with the score display, then check the continuous phase panel against direct stationary roots from the velocity quadratic. They exercise 56 speed and angle pairs at each of 320, 390, 800 and 1280 pixels. The page runs offline. Large tick estimates are rounded.

## Formal scope

[Record.lean](Record.lean) and its [20 dependency reports](Record-log.txt) cover the angle transformation and feasibility, velocity bound and quadratic, lifted root algebra, paired actions, discrete dispersion, overlap and visibility reductions, separation of three curvature parameters, elementary parity identities, and an analytic result. In particular **clockDerivative** proves the derivative in the rest angle of the arcsine formula, and **normalized_clock_slow** applies the mean value theorem to prove strict separation from the square-root rate. In that statement r is positive with r squared equal to one minus speed squared.

The unitary walk, measurement, inverse stationary branches and hypotheses entering those calculations are specified in the papers. The Fourier and stationary phase limits, identifiability, resolution and catalogue bounds, renewal argument and physical interpretation include arguments outside Lean. No simulations are laboratory observations.

## Study trail

The main studies are [Shell](Shell.md), [Fixed](Fixed.md), [Recover](Recover.md) and [Meeting](Meeting.md). Preceding notes from R267 and earlier are retained for context. Their guide links now return to this edition. See [Basis](Basis.md) for the path from the original return law and [Parity](Parity.md) for the earlier bounded exposure theorem. All estimates and simulations state their own scaling regimes.

## Earlier Lean sources

For the inherited papers this archive also includes [R266 formal work](Record266.lean) with [its 29 dependency reports](Record266-log.txt) and [R267 formal work](Record267.lean) with [its 28 dependency reports](Record267-log.txt). Lean replay checks these separately. They are excluded from the new statement count.
