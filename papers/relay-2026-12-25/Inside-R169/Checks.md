# R169 verification map

[Overview](README.md) · [Replay script](verify.py) · [Internal digests](SHA256SUMS.txt)

The package contains five Lean sources with 22 named theorems including supporting lemmas, nine executable studies, the papers and a self-contained figure. The physical numbers in [Evidence](Evidence.md) are taken from cited publications. The other numerical experiments are constructed. No raw-event or raw-spectrometer reanalysis is claimed.

## What Lean covers

| Source | Count | Result | Saved output |
| --- | ---: | --- | --- |
| [Scatter](Scatter.lean) | 6 | Odd response, separation, exact two-total test, invariant inner product and error bound | [Report](Scatter-log.txt) |
| [Shell](Shell.lean) | 4 | Polarization, extension to all settings and shifted square relation for the given bilinear product | [Report](Shell-log.txt) |
| [Tangent](Tangent.lean) | 5 | Positive scalar floor, zero derivative, mixed coefficients, pooled equality and mixed tolerance | [Report](Tangent-log.txt) |
| [Joint](Joint.lean) | 3 | Quadratic contact, Gram expansion and the joint theorem from the spectral and field conditions | [Report](Joint-log.txt) |
| [Hand](Hand.lean) | 4 | Finite error, signed edge test, separation of the coefficients and multi-affine sampling | [Report](Hand-log.txt) |

All 22 names must occur in the compiled reports. The verifier checks for admissions and accepts reported dependencies only within propext, Classical.choice and Quot.sound. The main theorem is Joint.common. Its input includes the signal totals, the representation of a centered square, rest orthogonality, static inequalities, the pooled equality and the transverse support comparisons. It does not assert that nature satisfies these hypotheses.

The operator, experimental and field interpretations, the proofs in Clocks, Hybrid and Envelope, and the local variation and action classification in Hand are written mathematics. The code tests examples. It does not formalize these steps.

## What the calculations cover

| Script | Checks | Transcript |
| --- | --- | --- |
| [clocks](clocks.py) | Exact compositions, amplified launch gaps, mixed races and finite records | [Output](clocks.txt) |
| [hybrid](hybrid.py) | Spin spectra, time reversal, three-dimensional conversion, interference and aperture | [Output](hybrid.txt) |
| [envelope](envelope.py) | Sign weights, randomized returns, positive anchors and missed directions | [Output](envelope.txt) |
| [spread](spread.py) | Operator averages at different durations, masses, oblique settings, hidden terms and sharpness | [Output](spread.txt) |
| [cost](cost.py) | Static reconstruction, mixed terms, omitted direction, shear and volume | [Output](cost.txt) |
| [joint](joint.py) | Exact velocity comparisons, oblique prediction and an independent realization | [Output](joint.txt) |
| [hand](hand.py) | Exact rank sampling, a phase threshold and an incomplete velocity family | [Output](hand.txt) |
| [glass](glass.py) | Published shift ratios and sensitivity to the chosen intervals | [Output](glass.txt) |
| [sky](sky.py) | Published event timing, dependence on launch time and direction conditioning | [Output](sky.txt) |

Use a clean extracted copy. The first command uses the Python standard library to check hashes, local Markdown links and saved reports. The second also runs all calculations with NumPy. The third adds headless Playwright with a local Chromium-family browser. The figure can be opened directly without Playwright.

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/browser"
```

At widths 320, 390, 768 and 1200, the browser replay compares every one of the 81 momentum settings with the full quadratic forms and all 101 wave settings with the two signed cost laws. It also tests the chart pointer, presets, keyboard, links, overflow and script errors.

For Lean, use the Mathlib environment from the [pinned One Law project](https://github.com/thantiklermcirony/bounded-observer/tree/d6339a17acb6340407608318b5cdc2bb75fcf060/papers/one-law-2026-12-17/formal). Build dependencies and run from that formal directory.

```text
lake env python -B "/absolute/path/to/Inside-R169/verify.py" --lean
```

PATH and LEAN_PATH must point to the pinned toolchain and compiled dependencies. Resolve relative library paths against the formal directory before running the verifier. The sources import Mathlib and each other, with no previous research modules required. The verifier compiles into a temporary directory, makes warnings fatal and checks output. Browser and Lean flags can be combined.

The reference environment uses Python 3.12.14, NumPy 2.3.5, Playwright 1.66.1 with Edge, Lean 4.37.0-rc2 and Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. Floating point transcripts can depend on platform and rounding. Check the individual comparisons before interpreting a difference.
