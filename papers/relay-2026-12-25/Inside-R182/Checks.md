# Reproducing R182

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

Use Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e in the [reference environment](https://github.com/thantiklermcirony/bounded-observer/tree/af74785e4d65fb474db332822057bc246c7a7e2e/papers/one-law-2026-12-17/formal) with absolute dependency directories in LEAN_PATH. The compiler option builds [InnerTick.lean](InnerTick.lean) with warnings treated as errors. It matches the [10 dependency reports](InnerTick-log.txt) and permits only propext, Classical.choice and Quot.sound in those reports.

| Lean statements | What is checked |
|---|---|
| diagonalRank, lateRank | A translation-invariant normalized Gram factorization with a last row and column orthogonal to all earlier vectors needs at least $d+1$ features. The argument works over any field. |
| opposite | A scalar equal to a second one and its negative is zero in characteristic zero. |
| conditionalVariance, positiveGap, oneShift | The weighted finite variance identity, nonnegativity and equality condition for the three-wait comparison. |
| reflect, lowerEdge | Reflection of the trigonometric polynomials and the endpoint inversion for the stationary range. |
| width, timing | Combining spectral edges and bounding the pulse timing error in the scalar estimate. |

[Late](Late.md) derives the Gram hypotheses from the two-order experiment. Its finite-support spectral expansion is a factorization with a column for each phase. The proof in Lean uses the induced linear functionals on those columns. Hilbert space arguments, variational estimates, the sharp thresholds, interpolation and error propagation beyond the named statements are written mathematics. No physical apparatus has been tested.

## Numerical replay

| Program | Transcript | Method |
|---|---|---|
| [one.py](one.py) | [one.txt](one.txt) | Rational margins for the single-reader test |
| [gap.py](gap.py) | [gap.txt](gap.txt) | Rational pulse bounds, without a numerical spectrum cutoff |
| [late.py](late.py) | [late.txt](late.txt) | Both stationary endpoints, cycles and pairwise time tests |
| [sharp.py](sharp.py) | [sharp.txt](sharp.txt) | Exact finite-dimensional constructions and outward probability brackets |
| [energy.py](energy.py) | [energy.txt](energy.txt) | Exact grid moments plus floating-point interpolation illustrations |

The browser verifier uses Python Playwright with Chromium. It checks 165 clock stages and 189 stationary probability intervals at each of four widths. The offline experiment itself has no external dependencies.
