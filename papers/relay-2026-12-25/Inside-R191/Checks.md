# Reproducing R191

[Guide](README.md) · [Verifier](verify.py) · [Inventory](SHA256SUMS.txt) · [Lean](LoadLaw.lean) · [Dependency reports](LoadLaw-log.txt)

Extract the archive and run in the resulting directory, with Python 3.12 and assertions enabled. The default verification uses only the standard library. Portable mode verifies hashes, document links and saved formal reports. The default also replays the five calculations. Floating-point output is printed at fixed precision and can differ in its last digits across systems.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

The flags for a fresh compiler run and a browser check can be combined. The browser check uses Playwright for Python and a local Chromium-family browser. It runs 624 settings at each of four viewport widths, comparing the displayed values with independently formed two-dimensional matrices. [The demonstration](index.html) itself is a single offline HTML file.

## Scope of the formal proof

Use the [original formal project](https://github.com/thantiklermcirony/bounded-observer/tree/cc70d9a08efc732c5c6808c79241de1ceafe6259/papers/one-law-2026-12-17/formal) and its pinned Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. The archive contains this installment. It depends on the earlier proof library. From that formal project run

~~~text
lake build InsideKernel.Law
lake env python -B /absolute/path/to/Inside-R191/verify.py --lean
~~~

Absolute dependency paths in LEAN_PATH work as well. The compiler runs with warnings as errors. The verifier checks the reports of all 19 named theorems and permits only propext, Classical.choice and Quot.sound.

| Statements | Verified content |
|---|---|
| scalarGram, measuredAdvance, noBias, gainOnly | The two zero-defect moment equations force scalar squared gain in a representation of the original law. Every subsequent test is then unchanged after normalization, so the new law holds. |
| originIdentity, rotated, centralOrigin | Two instances of the law imply commutation of the squared gain with every represented journey. |
| spectrum, removeLevels, separateLevels, integerOrigin | Spectral moments, finite polynomial isolation and the whole-number count at every level from the original law and the rebased law. No assumed accessible projectors. |
| subsetBound, nearInteger, spectralGap | The centered indicator bound and integer obstruction to a small positive defect. |
| originThreshold, noIntermediate | The combined theorem in terms of the original weights for every integer cut and a simple strict exclusion using $n^2D<4$. |
| signedSetting, complexSetting, orderedBound | Elementary identities for real and complex setting recovery and the range bound on the ordered probability. |

The paper proves the optimization over integer cut sizes, sharp examples, discrete powers test, continuous theorem, instrument model, randomized comparison, calibration and wave results separately. The Lean reports do not cover all these steps or their physical applicability.

## Numerical and exact checks

| Source and transcript | What is checked |
|---|---|
| [origins.py](origins.py) · [results](origins.txt) | 31,213 integer reallocations, sharp examples, a two-step obstruction, negative permutation counts, erased records, sampling aliases, curvature and finite-time integration. |
| [compare.py](compare.py) · [results](compare.txt) | 3,600 direct matrix comparisons and 320,160 scalar windows, including the tighter factor for windows of eight or more ticks. Exact zero-click probability formula evaluated numerically. |
| [calibration.py](calibration.py) · [results](calibration.txt) | Two alternatives matching all 150 synthetic readings, 585 anchor cases, gap test and counterexample. |
| [dial.py](dial.py) · [results](dial.txt) | 80 coordinate recoveries, independent two-port reconstructions, uncertainty intervals and failure tests. |
| [field.py](field.py) · [results](field.txt) | Exact bounds, propagation examples, 65 rational inverse checks and six signs for the extended source. |

No script needs a live service or collects measurements. These are checks of mathematical predictions and counterexamples. The synthetic successes do not constitute evidence that nature selects this model over other models with the same predictions.
