# Can the observer build a reference from existing moves?

**Daniel John Murray · Bounded Observer R550 · 1 January 2027 · Local research edition**

[Start with the comparison theorem](Inside.md) · [Use only the order of calls](Order.md) · [Proposed 240-trial test](Lab.md)

A consistent extension of a mathematical description may give an observer an operation they cannot perform. Here we restrict the observer to named controls and separate a reference that can be built, one that can be approached and one that remains out of reach. R549 explained why a perfect shared relative quarter-turn forces one fixed account under the R548 joint score assumptions. R550 asks what it actually takes to obtain the turn.

## Read according to what the observer has

| Resources | What can be checked | Evidence |
|---|---|---|
| Real comparisons and a finite number of classes at each resolution | [Odd powers detect every obstruction to approaching −1](Inside.md) | [Lean](Archive.lean) · [Targets](Questions.in) · [Axioms](Archive-log.txt) |
| Unknown unitary gates, repeated calls and trusted real routing | [Matched orders cancel individual phases](Order.md) | [Calculation](balanced.py) · [Output](balanced.txt) |
| Phase-preserving unitary words and their inverses | [Best attainable error and finite word extraction](Range.md) | [Exact reconstruction](orbit.py) · [Output](orbit.txt) |
| Commuting phase-preserving controls | [Joint phases and word costs](Clock.md) | [Calculation](clock.py) · [Output](clock.txt) |
| Real coherent combinations with a specified controller | [Algebraic obstruction and construction](Span.md) | [Calculation](span.py) · [Output](span.txt) |
| Two stations, a shared travelling control, private target choices | [Trial plan and confounds](Lab.md) | [Calculation](lab.py) · [Output](lab.txt) |

The control assumptions differ across these results. The formal theorem applies to the abstract comparison problem. The matrix arguments, cost bounds, routing construction, moment calculations and experimental interpretation are written mathematics for independent review. The scripts check examples and arithmetic. All readings are synthetic. No physical data have been taken.

## Reproduce

Use Python 3.11 with assertions enabled in a trusted extracted copy. The five calculations use only the standard library. Keep orbit.py beside balanced.py. To rebuild the Lean result, use Lean 4.37.0-rc2 and the Mathlib revision pinned in the [founding Lake project](https://github.com/thantiklermcirony/bounded-observer/tree/dca103c2fa0fd52710921d661db2b9037bbdf6fd/papers/one-law-2026-12-17/formal). The proof imports Mathlib alone. The comparison additionally needs leanexport, con-leche and con-ron on that toolchain.

~~~text
python -B verify.py --numeric
python -B verify.py --numeric --lean PATH_TO_BUILT_FORMAL_PROJECT --compare
~~~

[Verifier](verify.py) · [Comparison code](compare.py) · [Target list](comparator.json) · [File hashes](SHA256SUMS.txt)

The 14 named results include counting lemmas, the comparison criterion, the message version and a counterexample. The targets were extracted from the solution. Temporary placeholders are confined to the isolated question export. The negative control negates the right-hand side of message_criterion. Passing a comparison checks agreement between theorems and target statements. Independent scientific validation concerns the premises and their interpretation as well.
