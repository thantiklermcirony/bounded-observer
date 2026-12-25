# Reproducing R176

[Guide](README.md) · [Verifier](verify.py) · [Inventory](SHA256SUMS.txt)

Run from this directory with Python 3.12 and assertions enabled.

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --browser "/absolute/path/to/a/Chromium/browser"
```

Portable mode checks file hashes, local Markdown links, math delimiters and saved theorem dependencies. Default mode also runs the five standard-library scripts and compares their transcripts. The browser option requires Playwright and a local Chromium-family executable. It checks 441 combinations of inputs at each of four widths, positions on the plot, controls and keyboard interaction. The sliders use a legible illustrative range. The separate annulus calculation tests existence at smaller contrasts.

| Replay | What it checks | Transcript |
|---|---|---|
| [Control](control.py) | Skew closure ranks, determinant and cofactor identities, two clock rates on one model | [Output](control.txt) |
| [Surface](surface.py) | Curvature algebra, branch ranks, circulation and a degenerate boundary | [Output](surface.txt) |
| [Expansion](expansion.py) | Profile and mixed coefficient ranks, shear examples and slopes on three branches | [Output](expansion.txt) |
| [Track](track.py) | 108 volume intervals, 99 scalar responses, 770 comparisons to a closed form and an exact ambiguity at five volumes | [Output](track.txt) |
| [Matched](matched.py) | Rational annular interpolation, bounds for the full interval, polynomial constraints, third mark and mismatched clock | [Output](matched.txt) |

## Formal scope

[ClockSlice.lean](ClockSlice.lean) has 23 declarations and [23 dependency reports](ClockSlice-log.txt). The main theorem is **ClockSlice.comparison**. It derives the finite identity from continuity of the response, local constancy wherever nonzero and the indicated derivative data along a real parametrization. The argument establishing those hypotheses in the canonical model is on paper.

* **chart, rate** check the tangent cancellation and derivative, even at zero expansion.
* **conserved, chord, finiteSign, unchanged, calibrated** check the scalar normal form, sign, exceptional constant rates and unit conversion.
* **continuation, comparison, thirds** check continuation through a possible zero, the finite law and the third-mark identity.
* **mark, annulus** check the core interpolation and radial momentum cancellation.
* **energy, clocks, equalSource** check local elimination of the clock response, invariance under clock scaling and the equal-source criterion.
* **track, pairResponse, anySpeed, characteristic, sourceMomentum, clockScale** check the derivative cancellation, response family, characteristic arithmetic, one momentum inference and a constant change of units. Smooth reconstruction, the equations for scalar signals and uniqueness on a domain are written arguments.
* **tensor, matchWave** check elimination and the equality of the two coefficients given the principal equations.

The compiler uses warnings as errors. The verifier rejects placeholders and checks dependencies against propext, Classical.choice and Quot.sound. Use the [pinned Lean project](https://github.com/thantiklermcirony/bounded-observer/tree/af74785e4d65fb474db332822057bc246c7a7e2e/papers/one-law-2026-12-17/formal) after building dependencies. Supply absolute library paths or run from the Lean environment with the absolute script path.

```text
lake env python -B "/absolute/path/to/Inside-R176/verify.py" --lean
```

Reference environment is Python 3.12.14, Playwright 1.66.1 with Edge, Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. The archive digest is separate from the internal manifest.

The replay does not machine-check the differential geometry, existence of the data, tensor linearization, smooth classification or analytic induction. Background arguments include [R57 on gravitational brackets](https://github.com/thantiklermcirony/bounded-observer/blob/af74785e4d65fb474db332822057bc246c7a7e2e/papers/measure-2026-12-24/R57/Gravity.md) and [R175 on smooth initial data](https://github.com/thantiklermcirony/bounded-observer/blob/af74785e4d65fb474db332822057bc246c7a7e2e/papers/relay-2026-12-25/Inside-R175/Data.md). All examples are mathematical test cases.
