# Reproducing R183

[Guide](README.md) · [File inventory](SHA256SUMS.txt) · [Verifier](verify.py) · [Offline experiment](index.html)

Use Python 3.12 with assertions enabled. The first two commands require only the standard library. Keep the extracted folder unchanged for the hash check.

```text
python -B verify.py --portable
python -B verify.py
python -B verify.py --lean
python -B verify.py --browser "/absolute/path/to/chromium"
```

The portable mode compares checksums, local Markdown links and the saved Lean report. Default mode also reproduces all three transcripts. Different platforms can round the last digit of numerical illustrations differently. The browser and compiler options may be combined.

## Formal scope

Use Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e in the [reference environment](https://github.com/thantiklermcirony/bounded-observer/tree/af74785e4d65fb474db332822057bc246c7a7e2e/papers/one-law-2026-12-17/formal) with absolute dependency directories in LEAN_PATH. The compiler option builds [RelativeTick.lean](RelativeTick.lean) with warnings treated as errors. It matches the [13 dependency reports](RelativeTick-log.txt) and permits only propext, Classical.choice and Quot.sound in those reports.

| Lean statements | Scope |
|---|---|
| gridZero, gridWeights | Finite inversion over a field and uniqueness of weights given the moments of a uniform grid. The elementary elimination argument is adapted from R180. |
| shiftFactor, splitSum | Factoring a common delay and expanding the plus comparison used in the overlap bound. |
| constantSupport, energyPrice, deltaPairs | Scalar equality steps for the first moments, total price and complementary energy labels. Apply the first to real and imaginary parts separately. |
| halfPhase, mixture | Conjugating one complex factor preserves squared modulus. Finite weighted squares dominate the square of their mean. |
| bandTest, noiseTest | Real projected window inequality and propagation of three probability tolerances. |
| pooledLoss, trialFloor | The rational loss bound from the three square roots and the allowance for systematic bias. |

The Hilbert-space arguments, spectral projections, interpolation, complex analysis, entropy estimates, binomial model and device assumptions are outside this Lean file. This release has a partial formalization. No experiment has been run.

## Numerical replay

| Program | Transcript | Scope |
|---|---|---|
| [relative.py](relative.py) | [relative.txt](relative.txt) | Floating-point order probabilities, reduced states and orthogonality for 165 stages with $2\le d\le16$. Checks a dephased control and samples 600 product preparations. Exact rational binomial cutoffs. |
| [product.py](product.py) | [product.txt](product.txt) | Counts the product ladders and evaluates finite success probabilities. |
| [coherence.py](coherence.py) | [coherence.txt](coherence.txt) | Checks equal-residue constructions, reflection conditions and bounds on the entropy of the initial state. |

Python Playwright with Chromium checks the offline lab. At each of four widths it verifies 30 settings, all 81 cells in each grid and six trial designs. Opening the lab itself requires only a browser. The tests compare deterministic results and provide no experimental data.
