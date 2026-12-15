# The Bounded Observer: machine-checked spine

The mathematics of the programme, stated as theorems in Lean 4 with Mathlib and checked by the
Lean kernel. 170 theorems, no `sorry`, every one resting only on Lean's three standard axioms.

This is where a claim of the programme is reduced to pass or fail, and where a proposed extension
is judged. It is a separate library from [`../RescueWindow.lean`](../README.md), the supplementary
file of the rescue-window manuscript, which it imports in one module and never changes.

## The main result

`Conditions.lawful`, in [`Existence/Chart.lean`](Existence/Chart.lean):

> If changes combine continuously, associatively and strictly monotonically, with a neutral state
> inside the interval of states, then there is an increasing coordinate that turns combining into
> adding, covers the whole real line, and is zero at the neutral state.

This is the existence half of Theorem 1 of the frozen composition capstone
([`papers/capstone/`](../../papers/capstone/)), which the capstone cites from Aczél. Here it is
proved from the four conditions. Three things about the proof are worth knowing.

* Continuity is assumed in each argument separately. That is weaker than joint continuity.
* Commutativity is not assumed. It is proved (`Pt.add_comm'`, Hölder's argument).
* Nothing is assumed about the ends of the interval. That neither end is a state is proved
  (`Conditions.no_greatest`, `Conditions.no_least`).

The only outside result used is Mathlib's embedding of an Archimedean ordered group into the real
line (`Archimedean.exists_orderAddMonoidHom_real_injective`).

With `Chart.unique_up_to_scale` (the coordinate is unique up to the choice of unit) and
`Chart.foldr_mem_and_sum` (the present is the sum of the past), Theorem 1 is machine-checked in
full for the group case.

## The modules

| Module | Capstone | What it proves |
| :--- | :--- | :--- |
| `Law.lean` | Theorem 1, Theorem 12 | `Chart`: what a rapidity is. Given one: order and grouping cannot matter, a neutral state and opposites exist, neither end is occupied, and the same change is the same shift from every state. |
| `Verdict.lean` | | `Ruler`, `Lawful`, and the failure certificates. A change of coordinate does not change the verdict (`Chart.transport`). |
| `Units.lean` | Theorem 1, uniqueness | Any two additive coordinates for one lawful law differ by a positive factor. Ratios of rapidities are unit-free. |
| `History.lean` | Theorem 9, Proposition 6 | The rapidity of the state is the sum of the rapidities of its history, in any order. |
| `Existence/` | Theorem 1, existence | The four conditions force a chart (three files: the states as an ordered monoid; the Archimedean property, opposites, halving and commutativity; the chart). |
| `Einstein.lean` | Theorems 1 and 9 for one law | The two-horizon law on (-1, 1), by hand. |
| `Logit.lean` | Theorem 7 | The logit law is the two-horizon law in another coordinate. Odds multiply; certainty is not reached. |
| `Dial.lean` | Theorems 8 and 2 | The one-horizon dial: Bliss, Loewe and Einstein as three points of one family; its coordinate runs from zero to infinity. |
| `Trichotomy.lean` | Theorem 4 | The family with generator 1 - κu²: bounded, flat or periodic. |
| `Projective.lean` | Theorem 6 | A scale-blind observer sees a fractional-linear law. Cross-ratios are preserved. |
| `Ceiling.lean` | Theorem 17 | The ceiling of the two-horizon law from three readings, exactly. |
| `Flow.lean` | Section 3.3 | The tipping-point normal form is uniform motion in rapidity on its viable side; one clock on both sides of the edge. Joins this library to `RescueWindow.lean`. |
| `Fibre.lean` | Theorem 10; October capstone, Theorem 2 | What a record settles, and when a proposed present supports a law at all. |
| `Extensions/SoftMax.lean` | Proposition 1, second case | Verdicts for two proposed laws: the soft maximum and the maximum. |
| `Tactics.lean`, `Audit.lean` | | One algebra tactic; the generated axiom audit. |

Each file's header says which statement of the capstone it formalises and what it leaves out.
The [claims ledger](../../docs/claims.md) lists, claim by claim, what is machine-checked in full,
what in part, and what is proved on paper only.

## Judging a proposed extension

Someone proposes a rule for how two changes combine. The library gives it one of three verdicts,
and each verdict is a theorem that either checks or does not.

| Verdict | What has to be proved | Meaning |
| :--- | :--- | :--- |
| **Lawful** | `Chart I op ψ` for some `ψ`, or the four conditions (`Conditions I op e`), from which `Conditions.lawful` gives the chart | The rule is the regular bounded law in some coordinate. Everything in `Law`, `Units` and `History` holds for it. |
| **Ruler only** | `Ruler I op ψ`, and one of `not_lawful_of_no_neutral`, `not_lawful_of_greatest`, `not_lawful_of_least` | The rule is addition in some coordinate that does not cover the whole line. Order and grouping still cannot matter. |
| **No ruler** | one of `no_ruler_of_not_comm`, `no_ruler_of_not_assoc`, `no_ruler_of_not_cancel`, with a concrete witness | No coordinate of any kind turns the rule into addition. |

To add one:

1. Write `Extensions/YourRule.lean`. Define the rule and state its verdict as theorems.
   [`Extensions/SoftMax.lean`](Extensions/SoftMax.lean) is the model: the soft maximum is "ruler
   only", the maximum is "no ruler".
2. Add the file to [`../BoundedObserver.lean`](../BoundedObserver.lean) and regenerate the audit:
   `python3 .github/scripts/lean_audit.py gen formal`.
3. Add the claim to [`registry/claims.json`](../../registry/claims.json), naming the theorems.
4. Push. The workflow answers with a tick or a cross.

A rule with none of the three verdicts proved is recorded in the ledger as an open bet, never as
proved. A verdict says what kind of rule it is. It does not say that any cell, drug or person
follows the rule. That is a measurement, and it is scored in a different column.

## What the check enforces

[`.github/workflows/lean.yml`](../../.github/workflows/lean.yml) runs on GitHub's servers on every
change to this folder or to the ledger. Each run:

1. checks that `Audit.lean` lists every theorem declared in the library;
2. installs the pinned Lean and Mathlib and builds every proof from scratch;
3. audits the build log ([`lean_audit.py`](../../.github/scripts/lean_audit.py)): no error; no
   warning from any proof; no `sorry`, `admit`, `native_decide` or declared axiom in any source
   file; a report for every theorem; and no theorem resting on an axiom other than `propext`,
   `Classical.choice` and `Quot.sound`;
4. checks that every Lean theorem cited by the claims ledger is among those that passed;
5. replays both compiled libraries through the Lean kernel a second time with `leanchecker`.

Lean `leanprover/lean4:v4.37.0-rc2`, Mathlib commit `6ab08a033f29692d52a38863426c26b85ddbd89e`,
the same versions as the rescue-window supplement.

| Date | Run | Result |
| :--- | :--- | :--- |
| 15 December 2026 | [49472864800](https://github.com/thantiklermcirony/bounded-observer/actions/runs/49472864800) | Passed. 170 theorems here and 150 in `RescueWindow.lean`: 320 of 320 reports, all on the three standard axioms, 0 errors, 0 warnings from the proofs; ledger check passed; kernel replay passed. |

## What it does not establish

* Every theorem is conditional on its stated hypotheses. Nothing here says that a physical,
  biological or artificial system meets the four conditions. Where the programme tested that on
  cell-screen data, the answer was mostly no, and those results are kept in
  [`experiments/2026-12-cell-screens/`](../../experiments/2026-12-cell-screens/).
* Not covered: the existence of the coordinate when the neutral state sits at an end of the
  interval (the monoid case, checked for the dial family only); the classification statements
  (that a projective law with two horizons must be the logit law, that the dial family is
  exhaustive, that there are exactly three classes); everything in two or more dimensions; the
  entropy, noise and interaction sections of the capstone; and the October library's record
  model. The ledger marks each of these "paper".
* A proof checker confirms that a formal statement follows from its hypotheses. Whether a formal
  statement says what the corresponding sentence of a paper says is for a human reader to judge.
  The statements are short for that reason.

## How the proofs were written

The formal statements and proofs were written with AI assistance (Anthropic Claude) under the
author's direction, between 14 and 15 December 2026. The Lean kernel checks every step, and its
verdict does not depend on how a proof was written. No Lean was run on the author's machine: the
workflow above is the checker, and its logs are public.
