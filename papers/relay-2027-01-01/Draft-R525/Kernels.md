# R525 proof and reproduction guide

[Start here](README.md) · [Integrity list](SHA256SUMS.txt) · [Runner](verify.py) · [Comparison](compare.py)

## What Lean checks

There are **47 new statements** in nine modules and four replayed R524 statements in their original module. The 51 statements are logical steps of different sizes. They should not be counted as independent physical discoveries.

| File | Statements | Formal scope |
|---|---:|---|
| [Returns](Returns.lean) | 4 reused | Original R524 passage from the One Law and two calibrations to all lengths. |
| [Balance](Balance.lean) | 5 | Nonnegative squared norm, zero criterion and matrix repeat versus reversal identity. |
| [Echo](Echo.lean) | 5 | Echo bound and saturation, total discrepancy identity for the incoming sum and normalization on both sides. |
| [Mark](Mark.lean) | 3 | The original law, short test and right-invertible controls give the earlier capacity bound. |
| [Chance](Chance.lean) | 8 | Complementary lists, low and high addition, scalar iteration, accumulation and the conditional echo comparison. |
| [Mix](Mix.lean) | 2 | A finite unitary group with only scalar commuting matrices has a scalar conjugation average with the trace coefficient. |
| [Average](Average.lean) | 5 | A six-list comparison, perturbation through padded trees, finite approximation and conditional ratio error. |
| [Bell](Bell.lean) | 11 | The 16 integer projection coefficients, the local deterministic ceiling, two error conventions and the sharp necessary tolerance inequality. |
| [Lab](Lab.lean) | 3 | A direct theorem taking observed list constraints to a score strictly above 3/4. |
| [Live](Live.lean) | 5 | From the substitute probabilities and weight sum to the square-root feedback limit, its comparison, the binary envelope and the two-bit score conversion. |

**The most useful declarations to inspect** are [Mark.bound](Mark.lean), [Average.born](Average.lean), [Bell.allWeights](Bell.lean), [Bell.operational](Bell.lean), [Lab.experiment](Lab.lean) and [Live.adaptive](Live.lean). The name Average.born refers to a scalar error bound with the tree and digit recurrences as inputs. Lab.experiment takes the actual comparisons as hypotheses. It does not infer them merely from matrices. Bell.finiteBell uses an alternative convention for approximate sums of nominal weights. The operational bound used in the paper is the later one with constant 191.

### What remains on paper

The translation from physical actions to marks, preparation choices, available filters, completeness of the menu construction, determinant estimate, stability and rounding arguments, the archive optimization and its equality conditions, the quantum substitute experiment, the feedback asymptotics and the physical interpretation of the probabilities include written mathematics. In particular, the code checking Bell numerators does not derive the two-party observables from the founding law. The local strategy at the tolerance boundary is checked by exact arithmetic in Python. None of this is a laboratory result.

## Reproduce

Extract into a short clean path. From this directory run Python 3.11 with assertions enabled. The numerical run used NumPy 2.3.3. Numerical comparisons use tolerances in the scripts and exact matching of printed reports. A change in libraries or numerical platform may affect rounding.

~~~sh
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL --compare
~~~

The last command needs an existing trusted Lean project at PATH_TO_FORMAL with leanprover/lean4:v4.37.0-rc2, Mathlib commit 6ab08a033f29692d52a38863426c26b85ddbd89e and compiled dependencies. Use [the R500 formal project](https://github.com/thantiklermcirony/bounded-observer/tree/main/papers/one-law-2026-12-17/formal) at commit 35ccf440c48e98fc4a19998fc8589fbe3e7cdedc, with InsideKernel.Law built using Lake. The runner checks the exact bytes of the [17 source dependencies](Law-sources.txt). Preserve original line endings. It rebuilds all modules, checks their axiom reports and looks for leanexport, con-leche and con-ron beside lean. The [comparator](compare.py) builds a separate challenge from the [statement template](Questions.in). The answer files never import that challenge. Both comparison tools must accept all 51 answers. As a negative control con-leche must reject a changed conclusion in Bell.threshold that tightens the factor 191 to 190. The questions were extracted from the same research project. This checks proof replay and statement identity, independent of an outside scientific assessment.


## Computational checks

| Run | Coverage |
|---|---|
| [menus.py](menus.py) · [results](menus.txt) | Rational row certificates, controls with a biased start, averaged matrix trees and two failures. |
| [game.py](game.py) · [results](game.txt) | All four setting pairs, 16 answer weights, a local explanation exactly on the boundary, 240 short weight decompositions. |
| [stable.py](stable.py) · [results](stable.txt) | Instrument error, sector estimates, saturation examples and hidden resets. |
| [reader.py](reader.py) · [results](reader.txt) | Source return, weighted questions, incompatible measurements, finite reversible copies and a biased source. |
| [feedback.py](feedback.py) · [results](feedback.txt) | Adaptive readers, entangled initial conditions, fixed and alternating gates, dependence and decay rates. |

Only synthetic records and exact algebraic examples are used. The comparator template contains the definitions and statement headers. Empty proof positions are filled only for a separate challenge build. The solution sources have independent proof bodies.
