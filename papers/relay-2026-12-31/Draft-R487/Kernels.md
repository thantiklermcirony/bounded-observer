# Which parts have formal proofs?

**R487 · Verification ledger · 31 December 2026**

[Guide](README.md) · [Targets](Questions.in) · [Names](comparator.json) · [Comparison](compare.py) · [Ordinary replay](verify.py)

Seventeen named Lean statements use subsets of propext, Classical.choice and Quot.sound. Compilation treats warnings as errors.

| Module | Count | Scope of formal verification |
|---|---:|---|
| [Pairs](Pairs.lean) · [Log](Pairs-log.txt) | 3 | The probability cap and a supplied pointwise inequality force equality on the positive support of a finite weighted sum. A nonnegative array with row sums one, column sums at most one and specified support yields an injection into allowed neighbors by Hall's theorem. |
| [Forecast](Forecast.lean) · [Log](Forecast-log.txt) | 7 | Factorization, bounds and roots of the fourth-delay polynomial. The signed weighted forecast given its moment representation. The quotient, residual identity and determinant inequality for the forward-only estimate. |
| [Stable](Stable.lean) · [Log](Stable-log.txt) | 4 | The error budget given two scalar inner product bounds, the accounting for pruning, the combined square-root bound in scalar variables and the degree-two disagreement curve given endpoint conditions. |
| [Resource](Resource.lean) · [Log](Resource-log.txt) | 3 | Moving a common tick through commuting factors. Combining two commutator budgets. The fourth-power scalar inequality from a supplied bound on the flip probability and signal amplitude. |

The operator reductions, general Chebyshev product inequality, carrier trace, degree restriction, physical implementation, matrix norm estimates, spectral stability proof and ensemble interpretation remain written arguments. The scripts provide reproducible checks on examples.

Both con-leche and con-ron accepted the 17 target statements in verified comparison mode. A deliberately altered question asking for equality to two in place of one in Pairs487.moment was rejected by con-leche. The comparison generates temporary question stubs from the target file. These stubs supply no proofs to the study modules. The target types were extracted from the local statements. This checks agreement between exported questions and answers, leaving the scientific choice of questions and premises open to review.
