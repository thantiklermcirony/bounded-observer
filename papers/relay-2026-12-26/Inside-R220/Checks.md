# Verification and reading limits

[Guide](README.md) · [Manifest](SHA256SUMS.txt) · [Offline verifier](verify.py)

From the extracted Inside-R220 directory use Python 3.12 with assertions enabled. The first command uses only the standard library. The others run the calculations. Browser mode additionally requires Python Playwright and a Chromium-family executable.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Numerical replay here used mpmath 1.3.0, NumPy 2.3.5 and SciPy 1.17.0. The output comparison is at printed precision. Inspect any platform differences, including final digits. The portable check matches the manifest, local Markdown targets and saved dependency logs. Only the following mode recompiles Lean. Use the [pinned formal environment](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From its project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R220/verify.py --lean
~~~

Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e was used for the replay. The browser and Lean flags can be combined. Compilation uses temporary outputs, with warnings as errors. Each theorem has a dependency report. The verifier admits only the standard dependencies propext, Classical.choice and Quot.sound.

## Scope of formal verification

| Lean source | Statements | What was checked |
|---|---:|---|
| [Evidence](Evidence.lean) · [log](Evidence-log.txt) | 7 | Return recursion, overlap deficit, split algebra, block discriminant, tangent identity, single-block penalty and finite summed lower bound including zero-mass blocks |
| [Endpoint](Endpoint.lean) · [log](Endpoint-log.txt) | 8 | Mixture and normalization algebra, Painlevé rescaling given derivative scaling, dual square, trial bound, infimum and extremality implications given analytic inputs, and the coarse numerical endpoint interval given the shape bounds |

These 15 statements leave the channel construction, trace norm optimization, asymptotics, compactness, differential equations, polynomial checks, controls, clock and spring arguments outside Lean. The rational certificate uses Python integers and fractions. Its separate checker accepts the saved coefficients without importing any optimization library. All proof drafts require independent review.

## Numerical and exact replays

| Source and output | What the script exercises |
|---|---|
| [shape.py](shape.py) · [log](shape.txt) | Both global polynomial signs, trial integration and rational endpoint comparisons using [shape.json](shape.json) |
| [sectors.py](sectors.py) · [log](sectors.txt) | 42 explicit reduced-density comparisons against the block formula, Gaussian limits, finite parameter examples up to 100 million particles with truncated count tails |
| [pulse.py](pulse.py) · [log](pulse.txt) | Contraction, first return, direct and stored amplitudes, two-link filter crossover and comparison to independent exponential quadrature |
| [timing.py](timing.py) · [log](timing.txt) | Generated probabilities, inverse recovery, detector drift and short-duration tests |
| [control.py](control.py) · [log](control.txt) | Static auxiliary modes, leakage and rotation at five deadlines |
| [springs.py](springs.py) · [log](springs.txt) | Canonical oscillator dynamics, variances, local detection and energy powers |

Browser mode checks [the offline experiment](index.html) at four viewport widths, all readout choices, a range of signal strengths, the plotted trial density and reset. The plot uses leading short-time forms and the reference panel uses a midpoint estimate for the shape cost. The two-number strategy is an example in the critical regime. The density is a separate trial for the large-reference regime.

Only the shape certificate is an exact arithmetic test of a global interval. Other numerical replays check examples at finite precision and cannot certify the general theorems. The examples use no human or experimental data.
