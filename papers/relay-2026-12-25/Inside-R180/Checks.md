# Reproducing R180

[Guide](README.md) · [File inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Offline experiment](index.html)

Use Python 3.12 with assertions enabled. The first two commands require only the standard library. Keep the extracted folder unchanged for the hash check.

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --browser "/absolute/path/to/chromium"
```

The portable mode compares checksums, local Markdown links and the saved Lean report. Default mode also reproduces all nine transcripts. Different platforms can round the last digit of numerical illustrations differently. The browser and compiler options may be combined.

## Formal scope

Use Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e in the [reference environment](https://github.com/thantiklermcirony/bounded-observer/tree/af74785e4d65fb474db332822057bc246c7a7e2e/papers/one-law-2026-12-17/formal) with absolute dependency directories in LEAN_PATH. The compiler option builds [LayerLaw.lean](LayerLaw.lean) with warnings treated as errors. It matches the [23 dependency reports](LayerLaw-log.txt) and permits only propext, Classical.choice and Quot.sound in those reports.

| Lean statements | Content |
|---|---|
| invertSamples, positiveProducts, undoTriangle, recoverLine | From a triangular family of moments on an arbitrary finite positive support, recover the signed counts at a coincident spectral line. |
| parabola, reciprocalGap, velocityCost, centeredDifference | Pointwise inequalities and identities used in the clock estimates. |
| missedVariance | Finite weighted conditional variance decomposition. |
| springMinimum, springDifference, springExpansion | Square completion, exact difference and finite expansion of the spring term. |
| oneLayer, decodeJoint, signatureUnique | Inversion of the three interface coefficients. The field m in Joint denotes a **squared** restoring frequency. |
| seesJoint, peel, fullDepth | Under the stated coefficient recursion, the observations through order $3D+1$ determine the list of joints and terminal mass against competitors of arbitrary finite depth. |
| indexUnique, newDelay | Two arithmetic facts about the exponent and coefficient in length recovery. |
| shellSuccess, finiteLow, finiteHigh | Final arithmetic implications of the operational bounds. |

The hypothesis Response.next says that the first difference at deeper order $n$ is transmitted with a nonzero multiplier at $n+3$ in the outer expansion. [Layer §3](Layer.md) gives the analytic derivation. Lean checks the arbitrary-depth inference given this and the other Response fields. It does not prove the wave equation, the operator limits or the asymptotic estimates. None of the reports constitutes an empirical test.

## Numerical checks

All scripts use the Python standard library. The saved outputs distinguish exact comparisons and rounded illustrations.

| Replay | Recorded output | Purpose |
|---|---|---|
| [limit.py](limit.py) | [limit.txt](limit.txt) | Trial velocities, three-dimensional shell, drift and high-band estimates |
| [cost.py](cost.py) | [cost.txt](cost.txt) | Energy bounds and branch comparisons |
| [shells.py](shells.py) | [shells.txt](shells.txt) | Reassignment examples and cutoff scaling |
| [readout.py](readout.py) | [readout.txt](readout.txt) | Simultaneous spectral lines and repetitions with exact coefficients |
| [trial.py](trial.py) | [trial.txt](trial.txt) | Compression and finite register bounds |
| [local.py](local.py) | [local.txt](local.txt) | Local energy construction, response estimates and truncations |
| [contact.py](contact.py) | [contact.txt](contact.txt) | Single-contact inversion and finite-window separation |
| [series.py](series.py) | [series.txt](series.txt) | Symbolic recovery and one-order-short counterexamples |
| [length.py](length.py) | [length.txt](length.txt) | Interval enclosures for five circumference changes over five scales |

Browser replay requires the Python Playwright package and a Chromium executable. It checks the coefficient examples against independent expressions for five depths, compares 312 logarithmic length values at each of four viewport widths, exercises the controls and checks page width and local links. The experiment can be opened offline without Playwright.
