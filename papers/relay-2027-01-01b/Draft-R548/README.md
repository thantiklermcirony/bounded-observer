# What agreement can hide

**Daniel John Murray · Bounded Observer R548 · 1 January 2027 · Local research draft**

[Start with the problem and decision test](Fixed.md) · [Lean proof](Archive.lean) · [Axiom report](Archive-log.txt) · [Formal targets](Questions.in)

An observer who trusts every reading taken one at a time can still miss a setting shared across a batch. Under explicit assumptions, the missing information has a finite description. It is possible to test for one stable account much more cheaply than to recover every weight in a mixture.

| Question | Written argument | Checks |
|---|---|---|
| Why should the readings form a mixture at all? | [General theorem, growth and counterexample](Mixture.md) | [Calculation](mixture.py) · [Output](mixture.txt) |
| Can we fit a finite table directly? | [Finite group proof](Occupations.md) | [Calculation](occupations.py) · [Output](occupations.txt) |
| How expensive is full recovery? | [Sharp size and count bounds](Modes.md) | [Interpolation examples](occupations.txt) |
| Is there just one description? | [One pivot and a fourth moment](Fixed.md) | [Calculation](pivot.py) · [Output](pivot.txt) |

The R547 theorem is in the preceding local edition. The more general proof here uses the [published founding representation theorem](https://github.com/thantiklermcirony/bounded-observer/blob/dca103c2fa0fd52710921d661db2b9037bbdf6fd/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257). The finite group argument gives a second route. These are written mathematical deductions. Independent human review remains open.

**Exact Lean scope.** Eight named results formalize the decision inside a finite mixture with positive weights. The test detects equality of the component products of imaginary parts, including the all-zero case. Neither the derivation of the mixture nor the experimental interpretation is formalized here. No physical data are reported.

## Reproduce

Use a trusted extracted directory with Python 3.11 and assertions enabled. The scripts need only the standard library. The formal calculation imports Mathlib. Use the [formal project at the pinned revision](https://github.com/thantiklermcirony/bounded-observer/tree/dca103c2fa0fd52710921d661db2b9037bbdf6fd/papers/one-law-2026-12-17/formal) as a built Lake environment for Lean 4.37.0-rc2 and its Mathlib revision. The comparison also uses leanexport, con-leche and con-ron.

~~~text
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_BUILT_FORMAL_PROJECT --compare
~~~

[Verifier](verify.py) · [Comparison code](compare.py) · [Target list](comparator.json) · [Digests](SHA256SUMS.txt)

Targets were extracted from the solution. Temporary proof placeholders occur in the isolated challenge export only. The control negates the conclusion of test_fixed. Kernel comparisons check the correspondence between statements and proofs. They cannot determine whether an instrument satisfies the starting assumptions.
