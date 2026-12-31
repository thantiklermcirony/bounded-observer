# What can shared records actually establish?

**Daniel John Murray · Bounded Observer R551 · 1 January 2027 · Local research in progress**

The same old record can feed two perfectly agreeing readers. We ask how much of their success would survive changing the setting while leaving the rest of the apparatus in place. The result is an exact interval and a way to tell when pairwise agreement misses a failure of the full account.

## Reading order

| Question | Argument | Checks |
|---|---|---|
| What must the comparisons satisfy? | [Two real tables, the link to R547 and the smallest bad list](Lists.md) | [Exact arithmetic](lists.py) · [Output](reassign.txt) |
| How much survives a fresh setting? | [Sharp bounds, an old notebook and a proposed test](Reassign.md) | [Lean](Archive.lean) · [Statements](Questions.in) · [Axioms](Archive-log.txt) · [Numerical checks](reassign.py) |
| Can the entire report be real? | [Joint criterion and a three-colour obstruction](Compare.md) | [Calculation](joint.py) · [Output](joint.txt) |
| Could a record fool the earlier two-station experiment? | [Side information and two controls](Channels.md) | [Calculation](channels.py) · [Output](channels.txt) |
| Can one test the apparatus after the route is chosen? | [Isolated echo and an 80-launch proposal](Check.md) | [Calculation](check.py) · [Output](check.txt) |
| Can the observers, controller and record all be inside? | [A finite, reversible laboratory](Closed.md) | [Calculation](closed.py) · [Output](closed.txt) |

Read the first two papers together. The others develop distinct applications. The late echo uses different effects and a different score from the uniform-port test. The reversible laboratory implements the earlier R550 sign protocol and illustrates retention of a single answer. It supplies neither a trusted late random choice nor repeated independent trials. Symbols are defined locally in each paper.

## Scope and verification

The formal source defines a family of unit vectors with a translation-invariant Gram matrix and a fixed projection. The key results are **reassign**, **lower_attained** and **upper_attained**. All 39 Lean statements, including supporting lemmas, have axiom reports. The written work deriving the vector representation from list scores and connecting it to a physical experiment requires independent review. The scripts test constructed examples and prospective statistical calculations. No laboratory data were collected.

Use Python 3.11 with assertions enabled and NumPy 2.3.3 in a trusted extracted copy. Keep lists.py beside reassign.py. To rebuild the Lean result, use Lean 4.37.0-rc2 and the Mathlib revision pinned in the [founding Lake project](https://github.com/thantiklermcirony/bounded-observer/tree/dca103c2fa0fd52710921d661db2b9037bbdf6fd/papers/one-law-2026-12-17/formal). The proof imports Mathlib alone. The comparison additionally needs leanexport, con-leche and con-ron on that toolchain.

~~~text
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_BUILT_FORMAL_PROJECT --compare
~~~

[Verifier](verify.py) · [Comparison code](compare.py) · [Target list](comparator.json) · [File hashes](SHA256SUMS.txt)

The comparison targets were extracted from this solution. Temporary placeholders occur only in the separate question export. The negative control changes the conjunction of the two bounds in reassign to a disjunction. Both comparison tools must accept the intended statements and flag that change. This checks the exported statements and proofs. It cannot verify that nature supplies the proposed instruments or score rules.
