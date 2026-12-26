# Verification and reading limits

[Guide](README.md) · [Manifest](SHA256SUMS.txt) · [Offline verifier](verify.py)

From the extracted Inside-R215 directory use Python 3.12 with assertions enabled. The first command uses only the standard library. The others run the calculations. Browser mode additionally requires Python Playwright and a Chromium-family executable.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Numerical replay here used NumPy 2.3.5. The output comparison is at printed precision. Inspect any platform differences, including final digits. The portable check matches the manifest, local Markdown targets and saved dependency logs. Only the following mode recompiles Lean. Use the [pinned formal environment](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From its project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R215/verify.py --lean
~~~

Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e was used for the replay. The browser and Lean flags can be combined. Compilation uses temporary outputs, with warnings as errors. Each theorem has a dependency report. The verifier admits only the standard dependencies propext, Classical.choice and Quot.sound.

## What the 37 formal statements cover

| Source | Statements | Scope | Saved dependencies |
|---|---:|---|---|
| [Current](Current.lean) | 11 | Balance identities, completion of squares, positivity and localized product rule after contraction | [Log](Current-log.txt) |
| [Escape](Escape.lean) | 6 | Integrated bounds to average decay and exclusion of a sustained floor | [Log](Escape-log.txt) |
| [Bind](Bind.lean) | 15 | Potential bounds, combining regions, sign margins, noisy decisions | [Log](Bind-log.txt) |
| [Forecast](Forecast.lean) | 5 | Calibration bracket and error budgets to the two sign decisions, importing Bind | [Log](Forecast-log.txt) |

The inputs to these theorems matter. In particular, the existence and regularity of solutions, localization estimates, Hardy inequality, the massive case, conservation in the continuum, radial tails, variational compactness, orbital stability, monotonicity of the calibration response and polynomial error analysis are mathematical arguments in the papers. The code does not derive the field theory from observer axioms.

## Computational checks

- [bound.py](bound.py) · [output](bound.txt) integrates the polynomial trial profile with rational arithmetic and verifies the integer radii by exact comparisons. It also checks 288 complex field inversions numerically.
- [predict.py](predict.py) · [output](predict.txt) uses rational polynomial residuals at three parameter values and checks the bracket and worst-case budgets.
- [run.py](run.py) · [output](run.txt) evolves the radial variables on two grids at spacings 0.5 and 0.25. The outer wall is at 1,000, beyond the continuum domain reached by the initial support by time 400. The guard measures numerical tails near that wall. The free control has an independent sine-series comparison. In the fine shared run the maximum fractional energy drift was below $8\times 10^{-9}$ and the maximum total charge drift was below $5\times10^{-15}Q_0$. These are internal diagnostics. Grid agreement gives no certified continuum error or all-time bound.
- [index.html](index.html) reads embedded copies of the finer-grid samples. Browser mode compares them against the recorded output. It exercises all three preparations, 11 sample times per preparation and 13 calibration readings at widths 320, 390, 800 and 1,280 pixels.

All numerical results use model units. A charge here means an oriented rotation in a two-component field. Electrical charge, cognition and a functioning detector have not been identified with these variables.
