# Reproducing R234

[Guide](README.md) · [Manifest](SHA256SUMS.txt) · [Replay script](verify.py)

Extract the archive. From Inside-R234, use Python with assertions enabled. The four calculations use only the standard library. The reference replay used Python 3.12.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Portable mode checks the file manifest, saved theorem reports, Markdown links, formula delimiters and the visual's constants. Default mode also recomputes every saved calculation. Numerical quadratures and printed decimals may be platform sensitive. Investigate differences before relying on a replay. The browser option requires Python Playwright with a compatible Chromium-family executable. It checks 200 ripple and sampling settings at each of four viewport widths, using separate quadrature, analytic error bounds and sample reconstruction. The visualization runs locally without network access.

For a fresh Lean run use the [reference formal project](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R234/verify.py --lean
~~~

The build used Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. Combining --lean and --browser is supported. Compilation uses a temporary folder, with warnings treated as errors.

## What the 14 declarations establish

[Lean source](Record.lean) · [Dependency reports](Record-log.txt)

| Declarations | Scope |
|---|---|
| communication | Continuity of a map of metric spaces is equivalent to a robust finite output codebook at every tolerance on every compact prior. This is the general, two-directional communication result used in the paper. |
| common_record, half_gap | Necessary spread bounds for any two real readings sharing a message. |
| expand | A separately affine function is exactly reproduced by successive binary interpolation on any duplicate-free finite list of coordinates. |
| scaling, selected_cell, obstruction, symbol_gain | Unique exponent boundary, lower bound for one selected region, contradiction for nonvanishing signals, and the final growth comparison after the derivative estimate. |
| pulse, spatial_projection, time_average, conservation | Scalar identities after the curvature reduction and the last algebraic step of the conservation test. |
| ripple_average, ripple_floor | Rationalization and lower bound of the explicit periodic average after the trigonometric integration. |

The verifier allows only standard propext, Classical.choice and Quot.sound dependencies. The differential geometry, limit arguments for oscillating functions, smooth locality, matter and preparation model, and clock certificates are **outside** this Lean proof. In particular the classification theorem as a whole is a written proof for review.

## Independent calculations to inspect

| Paper | Code and captured output | Scope |
|---|---|---|
| [Resolution](Resolution.md), [Duration](Duration.md), [Ripples](Ripples.md) | [ripples.py](ripples.py) · [results](ripples.txt) | Rational enclosures, direct quadrature and detector checks. |
| [Energy](Energy.md) | [energy.py](energy.py) · [results](energy.txt) | Pressure dimensions, polynomial coefficients, rank and countermodel. |
| [Stability](Stability.md) | [stability.py](stability.py) · [results](stability.txt) | Exact rational finite observer comparisons. |
| [Mode](Mode.md) | [mode.py](mode.py) · [results](mode.txt) | Constraint algebra and validated interval computation on a continuous parameter range. The paper is needed for the exterior range and physical assumptions. |

Everything here concerns mathematical models. There are no human measurements, instrument calibrations or observational data in this package. Automated cross-checks do not replace external scientific review.
