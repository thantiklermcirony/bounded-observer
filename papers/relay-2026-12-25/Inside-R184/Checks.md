# Reproducing R184

[Guide](README.md) · [File inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Offline experiment](index.html)

Use Python 3.12 with assertions enabled. The first two commands require only the standard library. Keep the extracted folder unchanged for the hash check.

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --browser "/absolute/path/to/chromium"
```

The portable mode compares checksums, local Markdown links and the saved Lean report. Default mode also reproduces all seven transcripts. Different platforms can round the last digit of numerical illustrations differently. The browser and compiler options may be combined.

## Formal scope

Use Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e in the [reference environment](https://github.com/thantiklermcirony/bounded-observer/tree/af74785e4d65fb474db332822057bc246c7a7e2e/papers/one-law-2026-12-17/formal) with absolute dependency directories in LEAN_PATH. The compiler option builds [InsideClock.lean](InsideClock.lean) with warnings treated as errors. It matches the [18 dependency reports](InsideClock-log.txt) and permits only propext, Classical.choice and Quot.sound in those reports.

| Lean statements | Scope |
|---|---|
| eigen, spectrum, endpoint, initial, arrival | Exact integer eigenvectors for seven positions, distinct labels, parity, decomposition of launch and reconstruction of the far end. |
| energyClasses, blind, fifth, tail, fifthReadout | Twice-energy residues, first four moments, first discrepancy, amplitude polynomial and linear readout. |
| priceCertificate, finiteSpread, doublePenalty, bandPenalty | Finite integration of a supplied pointwise inequality, finite weighted Cauchy–Schwarz and scalar implications used in the variance and bandwidth bounds. |
| challengeOverlap | The last scalar comparison in the transfer fidelity estimate. |
| dualCurve, tradeoffCost, ratioPenalty | Algebraic consequences of the limiting spectral inequality, its contact derivative and its equality condition. |

To compare the integer model with [Seven §2](Seven.md), multiply $X$ by four and conjugate by the diagonal matrix whose first entry is 1 and whose ratios of successive entries are $4a_k$. This gives the matrix M with superdiagonal $-1$ and subdiagonal $-16a_k^2$. The final diagonal scaling is 80640. The function weighted uses numerators with denominator 1024. The normalized difference in fifth moments is the integer fifth difference divided by $1024\cdot 2^5$. Integer equalities use Lean kernel evaluation.

The analytic arguments, phase and spectral interpretations, implicit-function constructions, weak limits, polynomial extremal arguments, minimality proof, gate and quantum channel assumptions, gravity and calibration claims remain written mathematics. The Lean file does not prove the whole paper or validate the model physically.

## Numerical replay

| Program | Transcript | Scope |
|---|---|---|
| [seven.py](seven.py) | [seven.txt](seven.txt) | Exact determinant and spectral identities for both path sizes. Independent floating-point evolution of the actual gate matrices on 816 snapshots. |
| [price.py](price.py) | [price.txt](price.txt) | Exact scalar counterexamples and rational interval proof using 183 subintervals for the pointwise lower bound. |
| [spread.py](spread.py) | [spread.txt](spread.txt) | Floating-point solutions of the rescaled two- and three-link cancellation equations, showing the approach to the asymptotic constants. |
| [band.py](band.py) | [band.txt](band.txt) | Exact rational checks of interpolation identities for selected degrees up to 32. |
| [rigidity.py](rigidity.py) | [rigidity.txt](rigidity.txt) | Exact checks on 60 degree and deformation choices in the limiting tradeoff. |
| [challenge.py](challenge.py) | [challenge.txt](challenge.txt) | Exact score thresholds and deterministic local bounds, plus numerical channel, countermodel and intervention comparisons. |
| [scale.py](scale.py) | [scale.txt](scale.txt) | Rational bounds for expansion pilots, moment and gravitational identities. |

Python Playwright with Chromium checks the offline model. At each of four widths it checks 402 combinations of sign and time, plus nine pairs of expansion predictions. The page itself has no external dependencies. The browser does not run a physical experiment.
