# Reproducing R186

[Guide](README.md) · [File inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Offline experiment](index.html)

Use Python 3.12 with assertions enabled. The first two commands require only the standard library. Keep the extracted folder unchanged for the hash check.

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --browser "/absolute/path/to/chromium"
```

The portable mode compares checksums, local Markdown links and the saved Lean report. Default mode also reproduces all six transcripts. Different platforms can round the last digit of numerical illustrations differently. The browser and compiler options may be combined.

## Formal scope

Use Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e in the [reference environment](https://github.com/thantiklermcirony/bounded-observer/tree/af74785e4d65fb474db332822057bc246c7a7e2e/papers/one-law-2026-12-17/formal) with absolute dependency directories in LEAN_PATH. The compiler option builds [DensityClock.lean](DensityClock.lean) with warnings treated as errors. It matches the [15 dependency reports](DensityClock-log.txt) and permits only propext, Classical.choice and Quot.sound in those reports.

| Lean statements | What is checked |
|---|---|
| negative, positiveRates, noMatch23 | Kernel evaluation of a degree-eleven witness at strength four and impossibility of matching moments 0–23 by an arbitrary finite mixture of nonnegative rates |
| noMeasureMatch23 | The same obstruction on an arbitrary measure space with nonnegative rate and integrable powers through 23 |
| scoreSign, scorePower, tilt | Scalar sign and retention inequalities used in the two score constructions |
| shear, pulseBudget, testBudget | Quadratic shear identities, exact normalization of the middle windows and false rejection arithmetic |
| doubleCounting, concentration, energyGrouping, squareRootSlope, fixedSample | Algebraic implications in the local clock, partition, calibration and sampling arguments |

The first four statements concern the recurrence at exactly four. Lean uses a separate integer polynomial, obtained by rounding ten times the monic polynomial at that point. The kernel checks its sign directly. The rational program checks an unrounded witness throughout the interval and verifies positivity through degree ten. The matching quadrature construction, dynamical limit, probability bounds and scaling theorem are analytical arguments. There is no claim that the full physics or every line in the papers is formalized.

## Programs and transcripts

| Source | Method | Results |
|---|---|---|
| [finite.py](finite.py) | Rational profile bounds, integer cosine enclosures, control and curvature margins, binomial tails | [Finite](finite.txt) |
| [counts.py](counts.py) | Floating-point occupation-basis simulation of all five windows, including the timing failure | [Counts](counts.txt) |
| [sample.py](sample.py) | Rational hypergeometric half sample, shifted matrices and uniform polynomial sign. Imports finite.py | [Sampling](sample.txt) |
| [cells.py](cells.py) | Interval arithmetic for the active cell with additional matter | [Cells](cells.txt) |
| [paths.py](paths.py) | Sharp split bounds and finite grid feasibility tests | [Paths](paths.txt) |
| [echo.py](echo.py) | Phase, error and decision bounds for two different dual-rail controls | [Echo](echo.txt) |

The browser check uses Python Playwright and a Chromium-family executable. It exercises the controls and checks every plotted count, aggregate probability and mean score at 33 retention settings in both models, at widths 320, 390, 768 and 1200. For the limit it sums the squeezed distribution before thinning, independently of the generating-function recurrence in the display. For the finite model it recomputes the physical occupation distribution and the sample probabilities. The two model sizes give different predictions. Displayed probabilities are rounded.

The replay is offline. It checks local Markdown destinations and files, without checking external sites or re-proving the source literature.
