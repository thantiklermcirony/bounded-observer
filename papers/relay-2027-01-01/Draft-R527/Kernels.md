# R527 proof inventory and replay

[Overview](README.md) · [Verification script](verify.py) · [Manifest](SHA256SUMS.txt)

**What Lean checks.** Six new modules have 40 formal statements. Two unchanged R526 modules contribute eight further statements. The proof logs record the axioms for each declaration. These are components of the mathematical arguments.

| Module | Count | Formal coverage |
|---|---:|---|
| [Both](Both.lean) | 7 | Side-length bound from a squared-length premise, weighted sum, exact polynomial factorization and its maximization, pointwise deficit, aggregation of the conditional errors and the equality implication. |
| [Need](Need.lean) | 7 | Curvature bounds after differentiation, the square-root estimate, variance expansion, gain given Jensen, and the joint deficit bound. |
| [Exchange](Exchange.lean) | 4 | Scalar log bound, weighted log-sum step, binary information inequality for arbitrary finite tables with common response and interior means, randomized statistic. |
| [Two](Two.lean) | 9 | Squared parametrization, ellipse quartic, interval, strict ordering, identification and algebra for the inverse. |
| [Slide](Slide.lean) | 6 | Decomposition of a rotated contribution, derivative identity, tilting sign, finite covariance identity and the ratio derivative sign under stated inputs. |
| [Record](Record.lean) | 7 | Slope algebra and ordering, comparison of sums in two directions, convex mixing, error and guessing implications. |
| [Finite](Finite.lean) | 5 | R526 conservation identities, the diagonal and derivative magnitude squared. |
| [Plane](Plane.lean) | 3 | R526 weighted difference identity, linear dependence and interpolation. |

**What remains on paper.** The reduction of arbitrary measurements to the recorded decision problem, quantum estimates, geometric attainability, elementary calculus, the integral covariance application, optimal control, full entropy proof, auxiliary-system extension and statistical interpretation are not certified end to end by these modules. Kernel acceptance cannot establish a laboratory premise.

## Commands

From a trusted copy of this directory, run

~~~text
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL --compare
~~~

Recorded numerical environment used Python 3.11.9, NumPy 2.3.3 and SciPy 1.16.2. Results rounded near a numerical boundary may vary with platform. The full command uses the built [formal project](https://github.com/thantiklermcirony/bounded-observer/tree/main/formal) with Lean 4.37.0-rc2, Mathlib 6ab08a033f29692d52a38863426c26b85ddbd89e and both comparison executables. The source modules import Mathlib. They do not assume a founding physical law.

The checker verifies digests, rebuilds source files with warnings as errors, compares reports and checks solutions against [the exported questions](Questions.in) via con-leche and con-ron. Only the separate question export fills empty proof positions. The negative control strengthens Record.error by replacing the factor 2 by 1. The comparator must reject the mismatched statement.

## Calculations

| Code | Transcript | Coverage |
|---|---|---|
| [both](both.py) | [results](both.txt) | 401 priors, constructive strategies, 60,000 random triples, one-reader test |
| [necessity](necessity.py) | [results](necessity.txt) | Joint-record bounds, randomized laws and information-budget test |
| [shuffle](shuffle.py) | [results](shuffle.txt) | Matched and independent labels, tail probabilities and tight finite examples |
| [inverse](inverse.py) | [results](inverse.txt) | Ordered ratios, withheld length, independent integral checks and triangle polynomial |
| [flags](flags.py) | [results](flags.txt) | Exact minimum entropy for shared records and randomized mixtures |
| [billiard](billiard.py) | [results](billiard.txt) | Independent elliptic checks by quadrature |
| [evidence](evidence.py) | [results](evidence.txt) | Published aggregate counts, predictive comparisons and alternative state completions |
| [extra](extra.py) | [results](extra.txt) | Auxiliary systems and the path inequalities |
| [finite](finite.py) | [results](finite.txt) | Unchanged R526 integral solver and numerical checks |
| [free](free.py) | [results](free.txt) | Unchanged R526 three-dimensional searches |
