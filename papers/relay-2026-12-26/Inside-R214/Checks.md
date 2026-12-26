# Verification and reading limits

[Guide](README.md) · [Manifest](SHA256SUMS.txt) · [Offline verifier](verify.py)

From the extracted Inside-R214 directory use Python 3.12 with assertions enabled. The first command uses only the standard library. The others run the calculations. Browser mode additionally requires Python Playwright and a Chromium-family executable.

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

Numerical replay here used NumPy 2.3.5, SciPy 1.17.0 and mpmath 1.3.0. The output comparison is at printed precision. Inspect any platform differences, including final digits. The portable check matches the manifest, local Markdown targets and saved dependency logs. Only the following mode recompiles Lean. Use the [pinned formal environment](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From its project directory run

~~~console
lake env python -B /absolute/path/to/Inside-R214/verify.py --lean
~~~

Lean 4.37.0-rc2 with Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e was used for the replay. The browser and Lean flags can be combined. Compilation uses temporary outputs, with warnings as errors. Each theorem has a dependency report. The verifier admits only the standard dependencies propext, Classical.choice and Quot.sound.

## What the 68 Lean statements prove

| Source | Reports | What is covered |
|---|---:|---|
| [Eliminate](Eliminate.lean) | [16](Eliminate-log.txt) | Product rules in derivative arrays, elimination at nodes, reconstruction on a positive branch |
| [Recover](Recover.lean) | [12](Recover-log.txt) | Uniqueness of both operators and coupling from visible records under the two rank hypotheses |
| [Gauge](Gauge.lean) | [16](Gauge-log.txt) | Reciprocity after an affine hidden change, rigidity and commuting exceptions, quartic example |
| [Power](Power.lean) | [15](Power-log.txt) | Product roots and sums with multiplicity, equality and quantitative coefficient estimates |
| [Sampling](Sampling.lean) | [9](Sampling-log.txt) | Pole and residue signs, positive support bounds, extrapolation and its error |

The main 19-site result is Recover214.nineteen_sites. Its inputs include two zero-kernel conditions for the visible rows and realizability by coupled derivative arrays. Symmetry and the time normalization are explicit. It does not require a specific hidden field to be entered in the observed records. To construct a smooth solution from its initial data one still needs the Cauchy argument on paper.

The general interaction classification, counting of generic sites, chain elimination, spectral reconstruction, integration estimates, weak inversion and physical interpretation have analytical arguments. Those arguments require independent scrutiny. They are outside the formal theorem count. Counts include intermediate lemmas.

## Replaying the examples

| File | Log | Check |
|---|---|---|
| [jets.py](jets.py) | [Output](jets.txt) | Two independent forward recursions for equal and unequal principal forms, integer ranks, recovery with 604 and 19 sites |
| [mimic.py](mimic.py) | [Output](mimic.txt) | Exact rational interpolation with a different geometry, unseen-site failure and refit |
| [weak.py](weak.py) | [Output](weak.txt) | Finite noisy samples, explicit tolerance bounds, matched and changed couplings |
| [chain.py](chain.py) | [Output](chain.txt) | Positive moments and independent recurrence, response inversion and extrapolation, loss of accuracy with noise |
| [alias.py](alias.py) | [Output](alias.txt) | Two grids with collisions, distinct frequency pairs, recovery from integrated records |

All examples are deterministic and synthetic. Displayed numerical tolerances have no formal floating-point audit. The exact determinant tests and rational interpolation address the special instances in their scripts. There are no measurements of nature in these files.

[The interactive page](index.html) computes the three-field spectra by diagonalizing the tridiagonal spatial and mass part with common drift. The graph is the real solution for the cosine launch. The page uses the forward law for speed and illustrates the inferred score. The separate time-series inversion is in chain.py. Browser verification checks 33 spatial coefficients, six labels and three scales, hence 594 settings per viewport. Each signed spectrum, four times on each graph and the residual are compared with independent Python calculations. Both phase projections and six frequency pairings are checked. The four widths are 320, 390, 800 and 1280 pixels.
