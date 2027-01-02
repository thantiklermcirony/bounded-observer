# R554 · Two observers, one interference test

[Main note](Markers.md) · [Lean](Markers.lean) · [Axiom report](Markers-log.txt) · [Alternative derivation](Audit.md) · [General solver](Algorithm.md)

**Ask whether the paired observations obey the same law as each alone.** In this example a model that fits every separate calibration need not have a fixed quadratic response when both records are read together. The paired prediction has a sharp floor of 1/8. An explicit lossless rule preserves the two separate quadratic response laws but reaches 3/32. These are synthetic tests of assumptions.

**Minimal extra check.** Count how often the two observers disagree on rejected trials. That single extra count per setting, together with the ordinary marginals and total, recovers the whole two-by-two rejection table. It lets the observers check the missing assumption directly.

## Scope

The sixteen declarations check the finite contrast inequality with errors, the exact identity, the strengthened bound, the attaining scores, the counterexample and the exact condition on a single extra linear statistic. The marginal model is bounded at every nonnegative input in the stated coefficient range. Its concrete strict violation uses coefficient 10. Neither physical feasibility nor the general Blackwell theorem is formalized here. The broader calculation uses cited literature. The comparison targets were extracted from the declarations after development. They check type agreement and proofs. They are not an independent choice of claims.

* [paired.py](paired.py) · [paired.txt](paired.txt) check 40,401 inputs for each of two tables with exact integer and rational arithmetic.
* [join.py](join.py) · [join.txt](join.txt) evaluate the upper hull and compare it against joint tables for 2,274 small cases. The hull is exact. Decimal comparisons have a tolerance.
* [Questions.in](Questions.in) · [Control script](compare.py) · [Configuration](comparator.json). For the negative control the lower bound of 1/8 is replaced by 1/7 in one target. Only question files receive placeholders. The solution contains no unproved declarations.

## Replay

Use a trusted checkout with Python 3.11+, Lean 4.37.0-rc2 and Mathlib [6ab08a0](https://github.com/leanprover-community/mathlib4/tree/6ab08a033f29692d52a38863426c26b85ddbd89e) built in a Lake project. The numerical checks use only the Python standard library. The optional comparison uses leanexport, con-leche and con-ron from the Lean installation.

~~~sh
python -B verify.py --numeric
python -B verify.py --lean PATH_TO_MATHLIB_PROJECT --compare
~~~

[Verification script](verify.py) · [Checksums](SHA256SUMS.txt) · [Published R553 context](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2027-01-01b/Draft-R553/Flags.md)

Daniel John Murray · Prepared with OpenAI Codex assistance · Local research draft, 1 January 2027. No physical experiment or external scientific review.
