# R170 verification map

[Overview](README.md) · [Verifier](verify.py) · [Checksums](SHA256SUMS.txt) · [Interactive experiments](index.html)

## Formal scope

Five Lean modules contain 30 named results including supporting lemmas. Each file prints the axiom dependencies of its named theorems. The verifier rejects unchecked placeholders and any listed dependency outside propext, Classical.choice and Quot.sound.

| Source | Count | Scope | Saved output |
| --- | ---: | --- | --- |
| [Orbit](Orbit.lean) | 7 | Derivative of flux, transport in load space and tangent equation | [Report](Orbit-log.txt) |
| [Edge](Edge.lean) | 8 | Strict price margin, signs of two ranges, square equal to identity | [Report](Edge-log.txt) |
| [Work](Work.lean) | 4 | Second variation from a small compensated split, construction of the law, wave identity | [Report](Work-log.txt) |
| [Ray](Ray.lean) | 5 | Scaling, exact linear response, energy and combined theorem | [Report](Ray-log.txt) |
| [RestTest](RestTest.lean) | 6 | Constrained maximum argument and exact and approximate rest comparison for identical flux magnitudes | [Report](RestTest-log.txt) |

Read Work.Trial for the hypotheses of Ray.closure. The formal law includes a continuous derivative, symmetry, the calibrated involution and flux, and the price comparison with a fourth-order allowance. It only needs the price to be less than one. The physical argument uses a nonnegative price. RestTest.Setup is independent of that comparison. It takes compactness, nonnegative reference energy on the sublevel, differentiability there and equality of a degree-two functional of both derivatives. RestTest.recover uses an additional orientation premise off the zero set. Its error bound concerns the rest energy readings with exact flux.

The physical map to canonical fields, positive definiteness, the shorter classification, spatial compatibility, removal of the orientation premise in the exact field case, finite reach, approximate flux, apparatus, clock, spectral and soft-probe arguments are written proofs. The verifier does not turn those derivations or the earlier gravity calculation into formal results. No physical measurements were made for this study.

## Calculations

The eight programs use Python's standard library. Run them with assertions enabled. None downloads data. Each output link is the transcript used for replay.

| Study | Program | Saved result |
| --- | --- | --- |
| Rest comparison and error controls | [rest.py](rest.py) | [Transcript](rest.txt) |
| Exact four-cell bounds | [exchange.py](exchange.py) | [Transcript](exchange.txt) |
| Endpoint intervals and failure cases | [reach.py](reach.py) | [Transcript](reach.txt) |
| Mixed coupling and four-form | [mixed.py](mixed.py) | [Transcript](mixed.txt) |
| Exact periodic Fourier products | [compatible.py](compatible.py) | [Transcript](compatible.txt) |
| Two-clock test on finite rings | [tilted.py](tilted.py) | [Transcript](tilted.txt) |
| Positive spectral measures and chords | [acceleration.py](acceleration.py) | [Transcript](acceleration.txt) |
| Soft-source and finite apparatus tests | [recoil.py](recoil.py) | [Transcript](recoil.txt) |

## Reproduction

Run from the extracted directory. The portable mode checks digests, local Markdown targets, source declarations and saved Lean dependency reports. The second command adds the calculations. The third adds Playwright and a local Chromium-family executable.

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/browser"
```

The browser harness tests 5,000 reach and price pairs and all 51 split sizes at each of four widths. It checks the interval, pass or fail decision, energy and momentum values, presets, keyboard, links, errors and layout overflow. The figure can also be opened directly.

Use the [pinned formal project](https://github.com/thantiklermcirony/bounded-observer/tree/d6339a17acb6340407608318b5cdc2bb75fcf060/papers/one-law-2026-12-17/formal) for Lean. Build its dependencies and run from the formal directory with that environment.

```text
lake env python -B "/absolute/path/to/Inside-R170/verify.py" --lean
```

Resolve relative library paths against the formal project before running if necessary. The verifier needs the pinned toolchain on PATH and the compiled dependencies on LEAN_PATH. It compiles the five modules in order in a temporary directory with warnings fatal and compares every report. Lean and browser flags can be combined. Reference environment used Python 3.12.14, Playwright 1.66.1 with Edge, Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. Rounding in the spectral example can depend on the platform.
