# What was checked

**R520 · [Guide](README.md) · [Manifest](SHA256SUMS.txt) · [Lean targets](comparator.json) · [Question text](Questions.in)**

The central formal statement is **Inside520.Differences.finiteObserver**. For every positive integer $n$ it supplies two normalized nonnegative weight lists on $0,\ldots,n$ with disjoint supports. Every real polynomial of degree below $n$ gives the same expectation, while the $`n`$th moment distinguishes them. The proof works for all such polynomials simultaneously.

| Lean file | Theorems | Scope |
|---|---:|---|
| [Differences](Differences.lean) | 11 | Binomial cancellation, first difference, normalization, disjointness and the joint moment theorem |
| [Counts](Counts.lean) | 7 | Parity sizes, equivalence of the numerical support constraints and assignment of boundary and interior factors |
| [Degree](Degree.lean) | 8 | Geometric sums on rotated grids, equality below the first frequency and separation at the threshold. Apply separately to positive and negative frequencies. |
| [Orientation](Orientation.lean) | 6 | Estimate from cyclic projections, including an error version, and exclusion of approximate reversal in an odd cycle |
| [Bounds](Bounds.lean) | 7 | Selected scalar implications of the singular-value, orientation, Choi and product-return estimates. Includes conservative bounds before the refinements in the text. |
| [Routes](Routes.lean) | 5 | Pointwise and uniform transport errors, an exclusion test and the sharper estimate on a retained input |

The bridge from channels to polynomial transcripts, the rank polynomials and their statistical interpretation, the full tensor contractions, synthesis of unitary gates, the sharp diamond estimate, all calibration inputs, and the numerical integration error analysis have written proofs. The 44 theorems do not constitute an end-to-end formal proof of those claims. The polynomial question is weaker than the whole channel theorem.

## Reproduce

Extract the package. In this directory use Python 3.11 with assertions enabled and NumPy. The local replay used NumPy 2.3.3.

~~~text
python -B verify.py
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_FORMAL --compare
~~~

The last command requires a prepared Lake project using Lean 4.37.0-rc2 and built Mathlib revision 6ab08a033f29692d52a38863426c26b85ddbd89e. The toolchain must provide leanexport, con-leche and con-ron. Dependencies are external. [verify.py](verify.py) checks file digests, links, axiom reports, executable outputs and optional compilation. [compare.py](compare.py) compares exported solutions with statement templates derived from the declaration types. The templates use placeholders solely to export the questions. As a negative control, the requirement that the two weights multiply to zero at each point is changed to a product of one. No template is imported in the solution.

| Calculation | Output |
|---|---|
| [Unequal caps and binomial witnesses](settings.py) | [Exact arithmetic](settings.txt) |
| [Phase grids and channel positivity](rank.py) | [Moment checks](rank.txt) |
| [Adaptive settings and erasure](blind.py) | [Simulation and exact examples](blind.txt) |
| [Optimal six-slot blocks](power.py) | [Likelihood table and certified intervals](power.txt) |
| [Four-level Pauli contractions](tensors.py) | [Integer check](tensors.txt) |
| [Single and paired returns](roundtrip.py) | [Finite-dimensional tests](roundtrip.txt) |
| [Bounds calculator](bounds.py) | [Example error windows](bounds.txt) |
| [Channel-specific estimate](kraus.py) | [Equality examples and noisy tests](kraus.txt) |

Code checks use deterministic seeds where applicable. Floating-point exercises support the derivations and do not replace them. The power calculation uses integer and rational bounds with the analytic remainder estimates in [Power](Power.md). AI tools assisted with mathematical development, code, writing and internal checks. No priority or peer-review claim is made.
