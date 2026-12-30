# The three doors

> This stood on the [front page](../README.md#the-three-doors) until December 2026. It is kept word for word, and only its links were adapted. The `[F]` room that it mentions is in [the record](the-record.md#3-falsified-extensions--f).

> **Status update · 29 December 2026.** The journal accepted [the rescue-window hypothesis article](finite-rescue-windows.md) for publication. The review status in the archived text below is historical. The biological prediction remains open.

![Cancer, IDA, TAO](../.github/banner/doors.png)

A framework lives or dies where it touches the ground. Each door is one live bet, written so its state can be audited without reading anything else. Mathematics and evidence are scored in separate columns on purpose: a machine-checked proof and an untested prediction are different objects, and collapsing them is the mistake that makes a framework unfalsifiable.

| Door | Mathematics | Evidence | Waiting on |
| :--- | :--- | :--- | :--- |
| **1. Cancer — the rescue window** | **[P]** machine-checked in Lean 4 | **[H]** untested in living cells | One laboratory able to follow recovery in living cells, or time-resolved recovery data near any collapse |
| **2. IDA — which measurement changes the action** | **[D]** | **[H]** added value not established | A calibrated signal, a rule fixed in advance, an independently scored outcome |
| **3. TAO — where to look next, and when to stop** | **[D]** | **[F]** as a surface veto; **[H]** at state level | Tasks whose hidden state is deep enough that the criterion has work to do |

## 1. Cancer: how much time is left `[H]`

**The bet.** A cell under oxidative stress has a point of no return. Before it, there is a finite window in which a rescue still restores durable growth. How slowly the cell returns from a small push — measured on the side where it can still return — fixes how much of that window remains, with nothing fitted. Three return rates are enough: at preparation, at the mirrored forcing depth, and after rescue.

```math
T_{\mathrm{pred}} \;=\; \frac{2}{\lambda_m}\left[\arctan\frac{\lambda_i}{\lambda_m} \;+\; \arctan\frac{\lambda_R}{\lambda_m}\right]
```

In NRF2-active tumours this would separate cells that have already crossed their recovery boundary from tissue that still holds reserve.

**What would show it wrong.** In living cells followed over time, return rates do not slow in the stated relation as the edge nears; or forecasts locked in beforehand miss when the cells actually commit.

**Where it stands.**

- Manuscript `ARRES-D-26-00128` is in its second round of review at *Advances in Redox Research*.
- The relations are machine-checked. [`formal/`](../formal/) states them as theorems in Lean 4 with Mathlib and proves them: 2,627 lines, 150 theorems, no `sorry`, every theorem depending only on Lean's three standard axioms (`propext`, `Classical.choice`, `Quot.sound`), audited at the end of the file by `#print axioms` on each. Lean and Mathlib versions are pinned, the checking server's own configuration is preserved with SHA-256 checksums, and [a workflow](../.github/workflows/lean.yml) rebuilds the proofs from scratch on GitHub's servers on every change: it fails on any error, any warning from the file, any `sorry`, any change to the checked file, or any theorem resting on an axiom beyond the standard three, and then replays the compiled proofs through the Lean kernel a second time. The equation above is theorem `three_rate`. The version in which the four mobilities differ is `known_mobility`; the size of the error made by using the equal-mobility version when they do not is `mobility_bias` — the forecast's own failure mode is proved, not assumed away. A second library in the same folder, [`formal/BoundedObserver/`](../formal/BoundedObserver/README.md), joins this relation to the composition law: on the side that can still recover, the same normal form is uniform motion on the law's own ruler, at half the return rate (`flow_is_translation`, `one_clock`).
- A look-back on published yeast-collapse data was mixed: part held, part failed.
- No laboratory has run the prospective test in cancer cells.

**What it needs.** One redox or ferroptosis laboratory able to follow recovery in living cells. Or time-resolved recovery data from any system approaching a collapse, in any field.

**What is already known, and what is new.** That systems slow down near a tipping point is established science, and this page does not claim it. Nor is the rescue window itself new. That a system pushed past a tipping point can still come back if the push is short enough, and that depth trades against duration, was shown by [Ritchie, Karabacak and Sieber 2019](https://doi.org/10.1098/rspa.2018.0504), who gave an inverse-square rule for shallow pushes and treated the effect of noise. [Enache, Kozak, Wunderling and Vollmer 2025](https://doi.org/10.1063/5.0197940) gave the exact border for a square push in the same normal form; their border is the equation above with the state before the push and the rescue state equal. Both are analysis and simulation of models. What this paper adds is the form in three measured return rates with nothing else to supply, the case where the state before the push, the rescue state and the mobilities all differ, the machine check, and the claim that a living cell is in this regime. No laboratory test of the border, in any system, was found in the literature searched. The sources and how far each was read are in [docs/prior-arrivals.md](prior-arrivals.md).

**What does not bear on it.** The cell-screen results in the `[F]` room below used single destructive snapshots. They tested a different claim. They neither support nor weaken this door.

**Scope.** Every theorem in [`formal/`](../formal/) is conditional on the stated local normal form, and each theorem lists every hypothesis it uses. Nothing in it says that cells obey that model. Mathematics cannot establish that; only a laboratory can. That gap is why the two columns above are scored apart, and it is the whole of what this door is asking for.

## 2. IDA: which measurements change what should be done `[H]`

**The bet.** Continuous signals from a living system distinguish a state stuck in a narrow margin from one actively recovering, and acting on that distinction improves an outcome judged afterwards by someone independent.

**What would show it wrong.** Acting on the state measurements does no better than standard static baselines.

**Where it stands.** Two research prototypes exist, [IDA Live](../apps/ida-live/) and [StateAtlas](https://github.com/thantiklermcirony/ida-stateatlas). Added predictive value is not established. Physiological interpretation remains unvalidated.

**What it needs.** A calibrated continuous signal, a decision rule fixed before the data are seen, and an endpoint scored independently.

[The IDA branch](../branches/ida/README.md)

## 3. TAO: where to look next, and when to stop `[H]`

**The bet.** An observer with a finite budget can decide what to observe next, and when to stop, from a fibre criterion: probe where an observation would split the set of states still consistent with the record, and abstain where the answer is already fixed by it or cannot be reached from it.

**What would show it wrong.** The criterion does no better than a fixed order and a fixed stopping point.

**What is already known.** The criterion is not new as logic. Economists call it identification: an answer the record fixes is point-identified, and the set of states still consistent with the record is the identified set. What is bet here is that using it to choose the next observation helps a bounded observer in practice. The logic itself is machine-checked in [`formal/BoundedObserver/Fibre.lean`](../formal/BoundedObserver/Fibre.lean).

**Where it stands.** A separately scored experiment inside [Wake](https://github.com/thantiklermcirony/wake), with forecasts committed to the repository before each run. One test is complete, and it is in the `[F]` room: applied as a veto on a small model's answers, the criterion lost correct answers and did no better than asking the model directly.

**What it needs.** Tasks where the state that matters is represented rather than surfaced, and deep enough that a stopping rule has something to decide.

[The scientific AI branch](../branches/scientific-ai/README.md)
