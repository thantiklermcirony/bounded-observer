# When the observer belongs to the experiment

**R334–R362 · 29 December 2026 · Research in progress**

[Programme overview](../programme-overview.md) · [All 29 studies](../../papers/relay-2026-12-29/README.md) · [Lean results by study](../../proofs/relay334.md#guides-and-checks) · [Latest review draft](Draft-R362/README.md)

Imagine being able to predict every answer a device could give to every question you can ask. Would you then know what is inside? The answer depends on what you can change. Here are three routes through the work.

## 1. How far can a finite notebook reach?

Start with [R334](../../papers/relay-2026-12-29/Inside-R334/README.md). One lab keeps a three-way outcome. Another keeps only whether the desired label appeared. These choices can change what the scientists can prove about the experiment later.

[R348](../../papers/relay-2026-12-29/Inside-R348/README.md) gives a positive result. Suppose the return law holds, the identity weight is a nonzero number $d$, the clock step is reversible and the available actions include doing nothing. With a fixed finite menu and exact complex return values, there is a test at a length of at most $d^2$ steps. Every rival obeying the law that passes the comparison at that length agrees on **every pair of equal-length histories**, however long. [Read the formal statement](../../papers/relay-2026-12-29/Inside-R348/Return.lean#L284).

The conclusion concerns all the comparisons on that menu. Other actions can still reveal hidden differences. In [R362](Draft-R362/Rank.md), two models give identical answers to one complete menu even though describing their interactions takes one product term in one model and 240 in the other. A single extra local preparation separates their predictions by more than 90 percentage points.

## 2. Which conclusions survive contact with a measurement?

| Start here | What the record can settle | What else is required |
|---|---|---|
| [R341 · Published measurements](../../papers/relay-2026-12-29/Inside-R341/Experiment.md) | Under a specified model for phase access, 122 published means require at least 60 calls. One qubit using the phase 60 times also fits the curve. | Establishing hardware size uses evidence beyond the curve. See the [data and tolerances](../../papers/relay-2026-12-29/Inside-R341/Sources.md). |
| [R354 · Geometry](../../papers/relay-2026-12-29/Inside-R354/README.md) | In a finite model, the passage of a signal alters a measurable turn. Two boundary rules give opposite changes in size. | The predicted cone fails at the pole in this family. The [energy test](../../papers/relay-2026-12-29/Inside-R354/Energy.md) also exposes a problem with using the number of neighbours as a source. |
| [R356 · One detector](../../papers/relay-2026-12-29/Inside-R356/README.md) | A return experiment can predict measurements elsewhere on the model network. | The observer needs repeated preparations, exact probabilities and the specified switches and clocks. |
| [R358 · Shared directions](../../papers/relay-2026-12-29/Inside-R358/README.md) | Three pairs of observers can agree while a fourth comparison rules out a common two-state explanation. | The conclusion depends on which preparations and measurements the pairs must share. |

## 3. Can the question itself change the answer?

[R359](../../papers/relay-2026-12-29/Inside-R359/README.md) changes the supply given to the instruments. [R360](../../papers/relay-2026-12-29/Inside-R360/README.md) changes when the questions arrive. Both ask what resources can be hidden behind the same answer sheets.

The next two studies are **review drafts**. Read [R361 on auditing a question generator](Draft-R361/Path.md) with the [R362 clarifications](Draft-R362/README.md#clarifications-to-the-preceding-draft). The [clock construction](Draft-R362/Clock.md) shows how all allowed records can evolve as if two labs were separate once a handoff succeeds. Their interaction can still be present in the equations. The [access argument](Draft-R362/Access.md) spells out how much of this conclusion the observers can verify.

In [the four-setting experiment](Draft-R362/Four.md) each lab can secretly switch its question labels. The prepared quantum model predicts a win rate of 96.23% for zero or two switches and 69.04% for one. The contrast, computed before rounding, is **27.20 percentage points**. At the same audit error, ordinary shared plans under the specified controls allow at most **7.40 points**. The apparatus deliberately correlates the questions with the systems answering them. Fair-looking questions alone cannot certify independence.

These are prospective designs. No physical launches are reported. The [primary test](Draft-R362/Trial.md) and the [four-setting test](Draft-R362/Four.md) each require a separate set of 9,600 launches. Lean checks selected bounds for the primary design. The statistical argument for the four settings is [on paper with rational arithmetic checks](../../papers/relay-2026-12-29/Draft-R362/contrast.txt).

## What would bring the programme closer to a theory of everything?

The tests assume that the observer can reliably distinguish the laboratories, set the controls and keep records. A theory encompassing the observer would have to explain why the same dynamics that generate the phenomena also supply those capabilities. The immediate question is which of these assumptions the observers can establish using operations available inside the model.

[Check the proof inventory](../../proofs/relay334.md) · [Original materials](../../papers/relay-2026-12-29/README.md) · [Rebuild these reading copies](build.py)

The two draft folders here are reading copies. The builder checks each source against its draft manifest, adapts equations for GitHub and redirects links. Run `python -B docs/relay334/build.py --check` from the repository root to compare all 21 pages with their sources.
