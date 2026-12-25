# Reproducing R181

[Guide](README.md) · [File inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Offline experiment](index.html)

Use Python 3.12 with assertions enabled. The first two commands require only the standard library. Keep the extracted folder unchanged for the hash check.

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --browser "/absolute/path/to/chromium"
```

The portable mode compares checksums, local Markdown links and the saved Lean report. Default mode also reproduces all five transcripts. Different platforms can round the last digit of numerical illustrations differently. The browser and compiler options may be combined.

## Formal scope

Use Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e in the [reference environment](https://github.com/thantiklermcirony/bounded-observer/tree/af74785e4d65fb474db332822057bc246c7a7e2e/papers/one-law-2026-12-17/formal) with absolute dependency directories in LEAN_PATH. The compiler option builds [ClockWeb.lean](ClockWeb.lean) with warnings treated as errors. It matches the [15 dependency reports](ClockWeb-log.txt) and permits only propext, Classical.choice and Quot.sound in those reports.

| Lean statements | What is checked |
|---|---|
| occurs, nextSpan, plateau, predicts | For arbitrary linear operations over a field, stabilization of the history span implies all words remain there. A linear map matching words through the next length then matches every word. |
| halfSites, orientation, loopDiff, localPair, splitPlane | The half-size inference given the rank bounds, triangle sign invariance, determinant difference arithmetic, pair ordering and an orthogonal block identity. |
| springThreshold, singleNeighbour | Spring separation under the strict squared ratio and uniqueness of a positive neighbor when the nonnegative sum squared equals the sum of squares. |
| kineticError, squeeze, echoMargin, earlyLate | Scalar pulse optimization inequality, Gaussian width arithmetic, error margin and scalar phase-flip arithmetic. |

The span proof starts with linear maps and equality of two subspaces. The extraction of these from measured overlaps is given in [Records](Records.md). The infinite-dimensional reconstruction, analytic continuation, Gaussian reduction, projection rank lemmas, graph recovery, operator estimates and statistical model are written arguments. Their validity does not follow from the Lean log alone.

## Numerical checks

The five scripts use only the Python standard library. All are synthetic mathematical tests.

| Replay | Output | What is compared |
|---|---|---|
| [records.py](records.py) | [records.txt](records.txt) | Rational recovery in a nonorthogonal history basis and the first distinguishable tick |
| [signs.py](signs.py) | [signs.txt](signs.txt) | Exact signs, small contact sets, determinant gaps and partial access |
| [network.py](network.py) | [network.txt](network.txt) | Finite resolvent reconstruction, aliases and threshold examples |
| [paths.py](paths.py) | [paths.txt](paths.txt) | High-precision decimal checks of continuous string formulas and hidden cycles |
| [echo.py](echo.py) | [echo.txt](echo.txt) | Rational bounds for the pulse, packets and two decision errors |

Browser replay uses Python Playwright and a Chromium executable. It tests all 16 combinations of axis reversals and contact selection, 24 dimensions and 342 error comparisons at each of four viewport widths. It also checks local links and horizontal overflow. Opening the experiment offline does not require Playwright.
