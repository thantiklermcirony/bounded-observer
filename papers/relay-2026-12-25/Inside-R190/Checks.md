# Reproducing R190

[Guide](README.md) · [Inventory](SHA256SUMS.txt) · [Replayer](verify.py) · [Interactive calculation](index.html)

Run from the extracted directory using Python 3.12 with assertions enabled. The default replay requires only the standard library and no network.

~~~text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --browser "/absolute/path/to/chromium"
python -B verify.py --fetch
~~~

The portable mode checks the inventory, local Markdown links and saved Lean reports. The default additionally repeats seven calculations. Some final digits of floating-point examples may vary by platform. The browser check needs Playwright for Python and a Chromium executable. The compiler, browser and fetch options can be combined. Only the optional fetch downloads the pinned scikit-rf Touchstone data. It checks the digest and recomputes the published summaries in memory. The original file is not included here.

| Calculation | Evidence and limits |
|---|---|
| [four.py](four.py) · [output](four.txt) | Exact four-return witness and chord margins, 2,112 changes of detector, 1,680 three-level gap examples and 24 one-level cases. |
| [recover.py](recover.py) · [output](recover.txt) | Rational crossing and interval calculations with outward square-root bounds. Fits two independent sets of fixed readings for two through eight levels. [Shared interpolation](pencil.py). |
| [geometry.py](geometry.py) · [output](geometry.txt) | Exact rational recovery of nonorthogonal input geometry and generators, with complex rational transitions. Compares two unseen orderings in each of two synthetic designs against direct evolution. |
| [data.py](data.py) · [offline](data.txt) · [full](data-full.txt) | Replays 17 derived summaries. The optional full check includes 816 broader quartets. The underlying measurement is a frequency sweep. It does not implement the common load scan. |
| [work.py](work.py) · [output](work.txt) | Energy-transfer and memory bounds, 306 finite contact cases. The exact work store assumes an ideal energy filter. |
| [density.py](density.py) · [output](density.txt) | Rational envelope, shift, spectral window and flux estimates for positive half-line alternatives. Continuum convergence is proved in prose. |
| [source.py](source.py) · [output](source.txt) | Phase, stress, stability and quadrature margins for the five-source inverse problem. The model assumes a homogeneous first-order constraint. |
| [Browser calculation](index.html) | Uses a different family of synthetic fixtures from Python. Solves for the rational response, energy polynomial, Gram entries and two control forms on every change. At each of four display widths, 81 angles and five detector settings are checked against independent two-component evolution. |

## Formal scope

The compiler option needs the [original formal project](https://github.com/thantiklermcirony/bounded-observer/tree/cc70d9a08efc732c5c6808c79241de1ceafe6259/papers/one-law-2026-12-17/formal), including a built InsideKernel.Law. The reference uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. From the original formal project, build the law and run this verifier with its absolute file path under the Lake environment. Absolute dependency paths in LEAN_PATH also work.

~~~text
lake build InsideKernel.Law
lake env python -B /absolute/path/to/Inside-R190/verify.py --lean
~~~

[TwoViews.lean](TwoViews.lean) imports the original proof. We build with warnings as errors and compare [25 dependency reports](TwoViews-log.txt). The allowed reported dependencies are propext, Classical.choice and Quot.sound.

| Lean statements | Formalized step |
|---|---|
| rationalSample, lawAndReadings | Derives the integer size of the original trace representation from the programme's law and proves the rational uniqueness bound for responses of the specified degree. |
| intersect, polynomialIntersection, equalLevel, smallPencil, onePort, twoObservers | Polynomials agreeing at complete crossing lists, common compression direction for one port, and uniqueness of the whole monic polynomial from two ports. PortFit encodes the crossing equations after removing the common leading monomial. |
| twoRoots, pairedRoots, translatedPair, twoModeClock | Two-level inverse identities and numerical spectrum. |
| oppositeOrder, pairFactor, pairSign, linearFractional, robustFour | Weighted anticorrelation, the gap sign, the detector difference identity and the four-disk numerical rejection. |
| measuredMetric0, measuredMetric1, orderedContrast | Seven calibrated mean equations per control force the recovered two-dimensional Hermitian forms for the high-contrast case. Final rational rotation and transition arithmetic. |
| releaseGap, releaseMass, charge, releaseHigh, chargeHigh | Memory and battery implications assuming the operator bounds. |

The file does not formalize the entire paper. The self-adjoint models, cofactor reduction, continuous estimates, general metric reconstruction and empirical interpretation require separate review. Nothing in this verifier asserts that nature uses the proposed equations.
