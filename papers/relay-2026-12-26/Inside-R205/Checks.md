# Reproducing R205

[Guide](README.md) · [Verifier](verify.py) · [Manifest](SHA256SUMS.txt)

Use Python 3.12 with assertions enabled. The portable check needs only the standard library. The default adds all six calculations, using NumPy. A browser run also needs the Python Playwright package and a Chromium-family executable. From the extracted directory run

~~~console
python -B verify.py --portable
python -B verify.py
python -B verify.py --browser "/absolute/path/to/chromium"
~~~

For a fresh Lean check, use the [pinned formal environment](https://github.com/thantiklermcirony/bounded-observer/tree/98faa37e79fc2d4ddd2ff3c7ed511071f7431e7e/papers/one-law-2026-12-17/formal) with dependencies built. From that project run

~~~console
lake env python -B /absolute/path/to/Inside-R205/verify.py --lean
~~~

The environment uses Lean 4.37.0-rc2 and Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e. Browser and Lean flags can be combined. The verifier checks all listed bytes, internal Markdown link targets and saved dependency reports. Lean mode recompiles in a temporary directory with warnings treated as errors. Numerical reports compare at the printed precision. Last-digit differences across numerical libraries should be inspected.



## What is formalized

| Lean file | Declarations | Scope |
|---|---:|---|
| [Rank](Rank.lean) · [log](Rank-log.txt) | 9 | Error propagation, preconditioning, diagonal dominance, independence and dimension. Exact independence if and only if some preconditioning passes with zero error |
| [Readings](Readings.lean) · [log](Readings-log.txt) | 4 | Operator error on matrix entries, transfer to finite dimension and the two-table determinant identity for mass recovery |
| [Copies](Copies.lean) · [log](Copies-log.txt) | 5 | From the composition and adjoint laws for normalized packets to transfer between their ranges, equal dimension and an observational lower bound on the reference dimension |
| [Average](Average.lean) · [log](Average-log.txt) | 6 | Normalization and telescoping the product of four noncommuting contractions with the indicated error |
| [Phase](Phase.lean) · [log](Phase-log.txt) | 6 | One-sided collision criterion from endpoint errors, amplitude error, both phase formulas and probability error |

The strongest combined statement here is Copies.observations. In the isolated band use the operators $Q_{ij}$ of [Modes](Modes.md) with fixed spin, matching intermediate packet and component, and a weight acting as a projection on this representation. Let each index specify one normalized packet and component. The identities used by Copies.Packet hold even for distinct, nonorthogonal packets since the repeated intermediate index supplies the same unit vector on both sides. The theorem uses Readings.certify and RankTest.count. It needs the operator approximation bound as an input. General smooth mass weights are covered by the factorization route in Readings.certify when the target dimension is finite.

The 30 printed dependency reports use at most the standard Lean axioms propext, Classical.choice and Quot.sound. They do not formalize the whole construction. The group decomposition and Haar integrals, the external rotation spectral gap, packet and field constructions, statistical model, analytic convergence arguments and physical accessibility are outside these Lean statements. No complete law of nature is proved.

## Numerical and user-interface checks

| Calculation | Evidence |
|---|---|
| [frames.py](frames.py) · [results](frames.txt) | Exact tangent determinant for the four compact subgroups and integer walk lengths for the discrete term of the error bound |
| [spin.py](spin.py) · [results](spin.txt) | Rotation quadrature and two sources with identical readings on a nine-rotation list |
| [rotations.py](rotations.py) · [results](rotations.txt) | Exact signed polynomial coefficients through length 50, finite tensor products and estimates. The numerical examples do not prove the all-spin spectral gap |
| [modes.py](modes.py) · [results](modes.txt) | Exact scalar bounds for the box probe, finite Wigner rotation and orbital checks, spurious raw rank, exact and perturbed two-table problems |
| [scatter.py](scatter.py) · [results](scatter.txt) | Packet contrast in the factorizing model, decay exponents and rational checks of trial bounds |
| [phase.py](phase.py) · [results](phase.txt) | Interference phases, errors and synthetic asymptotic probabilities for the smooth example |

The [display](index.html) takes two orthogonal input vectors of norm one half. The first matches the selected packet. In the one-field control the second is orthogonal to that packet. In a two-field example the second has overlap $b$ with that packet in an independent field. The resulting compressed weights are $1/4$ and $b^2/4$. The second table multiplies these by the indicated masses. An entrywise allowance $e$ bounds both matrix norm errors by $2e$, leading to the radius in [Resolution §4](Resolution.md). The collision display uses a single relative rapidity as a narrow-packet limit. The numerical replay separately integrates a finite packet.

The browser test exercises all 4,150 distinct combinations of model, mass difference, overlap and error, plus 41 relative rapidities at four widths. It compares displayed thresholds with rational arithmetic and reconstructs the complex collision phase from the four rendered bar heights.

All examples are mathematical or synthetic. No new instrument, measured particle spectrum or experimental discovery is reported. A concrete implementation of the complete spacetime quadrature for the free probe has not been produced. The finite settings result is an existence proof with error terms and exact generators.
