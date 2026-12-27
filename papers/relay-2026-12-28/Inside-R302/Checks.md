# Reproduce R302

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Experiment](index.html)

Extract the ZIP to a fresh directory and work inside Inside-R302. Use Python with assertions enabled and UTF-8. Inventory mode uses only the standard library. Full calculation replay used Python 3.12.14 with NumPy 2.3.5, SciPy 1.17.0, SymPy 1.14.0 and mpmath 1.3.0. The optional browser tests require Python Playwright and a Chromium-family executable. All paths supplied to command-line options should be absolute.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/one-law-2026-12-17/formal) with dependencies present for the Lean replay. Record.lean imports only Mathlib. The reference environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From that project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R302/verify.py --lean
~~~

Combine --lean and --browser for a complete replay. Inventory mode checks the file hashes, local links, Markdown structure and saved Lean dependency reports. The default calculation pass also runs five calculation scripts and compares printed outputs. The optional passes compile Lean with warnings treated as errors and check the page at four widths. Printed numerical checks are rounded. A changed numerical library may change the last digits. Check any difference before trusting the calculations. The compiler and calculation logs are supplied alongside their sources.

## Evidence map

The [30 Lean statements](Record.lean) and their [dependency reports](Record-log.txt) cover spectral slot arithmetic, a finite ordering inequality, one squared projection bound, cost identities, dimension estimates for the weighted sum of projections, a bound for the clock test, products of two reflections, the compressed recurrence, its scaled scalar version, three kernel computations on large integers at step 230 and sufficient probability inequalities. The last lemma checks a scalar radius estimate. It does not formalize the 140-equation contraction certificate.

The physical reduction to these hypotheses, variation of weighted projections, the spectral interpretation, proof of the 141 matches, distribution bounds, orbital layer identification and history arguments are mathematical drafts. The scripts supply additional evidence at the following levels.

| Check | Source | Saved output |
|---|---|---|
| Exact tradeoff coefficients at 1,771 points, three numerical isometries and bounds for the auxiliary clock | [echo.py](echo.py) | [Echo](echo.txt) |
| Integer correction certificate near a specified rational center, direct matrix cross-check, first-flash bounds | [forward.py](forward.py) | [Forward](forward.txt) |
| Integer reflection probabilities, binary decision errors, rotated-plane checks and constant-silence columns | [turn.py](turn.py) | [Reversal](turn.txt) |
| Complex and real preparation examples generated numerically with integer tests after rounding | [orbit.py](orbit.py) | [Orbit](orbit.txt) |
| Extremal history examples and finite relay dimensions | [history.py](history.py) | [History](history.txt) |

The two searches in orbit.py can generate different rounded candidates across platforms. The acceptance tests are integer inequalities. The floating solver in forward.py only proposes a rational right inverse. The numerical projection examples in echo.py are approximate, separate from the variational existence proof. The three numerical isometries are checked after orthonormalization. The continuum center correction in Forward is defined by a contraction, so the listed nearby phases themselves need not pass exactly.

The [data generator](chart.py) evaluates a scaled integer recurrence for the plotted probabilities and gives the two analytical discrepancy endpoints at 142. The browser replay compares every stored point, each of the 142 time and 501 reversal settings, the weight and repetition sliders, and the presets at four viewport widths. The archive can be read without a network connection. The pinned Lean dependencies and numerical environment must be available for a full replay.
