# Recovering complex traces from real comparisons

**Daniel John Murray · Bounded Observer · R547 · Local research draft · 1 January 2027**

[Read the main argument](FromInside.md) · [Check the theorem](Archive.lean) · [See the targets](Questions.in) · [Read the axiom reports](Archive-log.txt)

A real number for each collection of loops is enough to reconstruct a finite complex trace model exactly when two rules hold. Compare equal-length lists and reverse one or two loops together against any background. A common reversal of all imaginary signs remains undetectable. This removes two inputs from the earlier formulation. Stable labels, composition, echo, arbitrary finite exchanges and exact score laws still enter.

## Three ways to challenge it

| Question | Argument | Reproduce |
|---|---|---|
| Can we predict a reserved score? | [Exact minimum and error bound](Forecast.md) | [Code](real.py) · [Log](real.txt) |
| Can an apparatus pass every singleton check yet fail at four loops? | [Hidden setting, sharp gap and test](Blind.md) | [Code](blind.py) · [Log](blind.txt) |
| How many travellers suffice at known integral total? | [Finite proof](Finite.md) · [Sharper bound](Sharper.md) | [Code](finite.py) · [Log](finite.txt) |

These three studies are written arguments with computational checks. The main representation and ambiguity theorems are in Lean. [Base](Base.lean) is the R546 source with [22 axiom reports](Base-log.txt). Archive adds 71 named results. These counts include intermediate lemmas. No laboratory records are claimed.

## Reproduce
In a trusted extracted copy, use Python 3.11, NumPy 2.3.3 and enabled assertions. Use the [founding formal project at this revision](https://github.com/thantiklermcirony/bounded-observer/tree/dca103c2fa0fd52710921d661db2b9037bbdf6fd/papers/one-law-2026-12-17/formal) with its pinned Lean 4.37.0-rc2 and Mathlib. Build InsideKernel.Law in that project first. The second command also requires leanexport, con-leche and con-ron on the pinned toolchain.

~~~text
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_BUILT_FORMAL_PROJECT --compare
~~~

[Verifier](verify.py) · [Source pins](InsideKernel.json) · [Comparison code](compare.py) · [File hashes](SHA256SUMS.txt)

The comparison questions are extracted from the solution. Temporary placeholders occur only in the isolated target export. The control replaces the conjunction of the two rules by a disjunction. Kernel comparison checks that the formal statements match, independently of whether those are the right scientific premises. Independent human review remains open.
