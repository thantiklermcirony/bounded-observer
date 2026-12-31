# Verification scope

**R496 · [Guide](README.md) · [Names](comparator.json) · [Questions](Questions.in) · [Comparison](compare.py) · [Verifier](verify.py)**

Ten components compiled in Lean with warnings treated as errors. The axiom reports use only propext, Classical.choice and Quot.sound. Both con-leche and con-ron accepted all ten exported answers against the separate question types. The con-leche comparison rejected a control that incorrectly reduced the allowed target degree from twice the determinant size to the determinant size.

| Module | Count | What the declarations prove |
|---|---:|---|
| [Degree](Degree.lean) · [Reports](Degree-log.txt) | 5 | Sum of squared multiplicities, coordinate count, weight of one reduction, cancellation over an arbitrary finite permutation and extraction of two degree bounds. |
| [Rate](Rate.lean) · [Reports](Rate-log.txt) | 5 | Two-level cap, stationary value identity, constant coefficient estimate, comparison of powers given the Fourier coefficient bound, and final integer-power inequality. |

These results take their displayed hypotheses as premises. The cited exact-return theorem, quantum compression, polynomial model, minimization, construction of the determinant, norm estimates, limiting argument, phase averaging and perturbation result remain written mathematics. No full Lean proof of the rate is claimed.

The checks include 96 synthetic channel and sign combinations, an exact nine-dimensional toy determinant with 212 nonzero terms, 328 exact Laurent coefficient tests, 320 deliberate aliasing failures, four size estimates and 1,224 density matrix comparisons. The determinant check uses a one-variable model and does not compute the enormous determinant of a quantum system. The browser check covered 288 combinations and 12 preset selections at four viewport widths. No experimental or outside human validation is reported.
