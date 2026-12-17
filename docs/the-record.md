# The record

> This stood on the [front page](../README.md#the-record) until December 2026. It is kept word for word, and only its links were adapted. What it says of the One Law release was added on 17 December 2026. The convergence claim that it mentions is told in [what this programme claims](what-you-are.md), and what it says is listed above is in [the three doors](three-doors.md). The [claims ledger](claims.md) is the record that is kept up to date.

39 works are registered in [`registry/atlas.csv`](../registry/atlas.csv). Every entry has a defined next test. Eight have a recorded result. The remaining 31 are listed as untested, because they are.

The record is kept in four rooms. Nothing moves between them except by a test.

## 1. Mathematics — `[P]`, `[D]`

The axioms, the UHL composition theorems, the SIH regularity results, the Riccati transfer-matrix identities, and the two Lean libraries in [`formal/`](../formal/): 320 theorems, rebuilt and audited on every change. The [claims ledger](claims.md) says, claim by claim, which are machine-checked in full, which in part, and which are proved on paper only. These are proofs under stated premises. A measurement cannot refute a proof; what a measurement tests is whether a particular system meets its premises. Keeping that distinction is why this room exists separately, and why a result in it is never counted as evidence about the world.

The [One Law release](../papers/one-law-2026-12-17/README.md) of 17 December 2026 brings a Lean library of its own, [`InsideKernel`](../papers/one-law-2026-12-17/formal/README.md): 810 named theorems on the same three standard axioms, rebuilt and audited by [its own workflow](../.github/workflows/one-law.yml). A [second release of that day](../papers/from-inside-2026-12-17/README.md) adds [682 more](../papers/from-inside-2026-12-17/formal/README.md), with [a workflow of its own](../.github/workflows/from-inside.yml). Nobody outside has reviewed either yet.

## 2. Predictions tested — held, mixed

| Prediction | Result |
| :--- | :--- |
| Effect scales (Bounded Composition v2.1) | **Held** — one replication |
| Response size scales in each cell line's own units (sealed half, Dec 2026) | **Held.** This and the failed "one unscaled operator" below are one finding seen from two sides: the same knockdown is recognisable in both lines, and its size is set by each line's own units |
| Rescue-window relation on published yeast-collapse data | **Mixed** — the shape held, the timing did not. The record of this look-back is not yet in this repository |
| Seven predictions for other runs of other quantum processors, written down before the files were on the computer (One Law release, Dec 2026) | **Mixed.** Two held, three failed, two could not be tested. [Record](../papers/one-law-2026-12-17/patterns/PREDICTIONS.md) |

## 3. Falsified extensions — `[F]`

Candidate rules proposed by this programme and ruled out against public data. They stay here under their own names.

| Extension | Where it failed |
| :--- | :--- |
| H1, the alpha form, on the DECREASE data | **Failed**; independently reproduced as negative |
| Two perturbations add in the log-odds chart — four public cell screens, Dec 2026 | **Failed.** Pairs deliver 0.62 to 0.92 of the summed single effects, across all four screens and all three charts tried |
| One unscaled operator carries a knockdown's effect between two cell lines — sealed half, Dec 2026 | **Failed.** Effects scale in each line's own units instead |
| A cell line's resting fluctuation predicts its response to a knockdown — sealed half, Dec 2026 | **Failed.** Not a predictor in either line |
| A fibre check used as an answer veto on a small model — Wake, 300 questions, Dec 2026 | **Failed as a veto.** It lost correct answers; asking the model directly did as well, and a larger model beat any check tried on a smaller one |
| Yeast at the edge of collapse: only the number of cells passes from one day to the next (eight predictions, locked before the files were opened, Dec 2026) | **Failed.** Four failed, two passed, two could not be tested. A cell from a crowded day is worth less the next morning. [Record](../papers/one-law-2026-12-17/patterns/YEAST.md) |
| Cyanobacteria in pumped water: the light that comes through is the crowd, and nothing else (six predictions, locked before the data were opened, Dec 2026) | **Failed.** None of the six passed. Something quicker than the crowd moves as well. [Record](../papers/one-law-2026-12-17/patterns/CYANO.md) |

The protocols, code, result tables and figures of the December cell-screen tests are in [`experiments/2026-12-cell-screens/`](../experiments/2026-12-cell-screens/), with a plain statement of how far their timing can be trusted.

Three readings of these failures are logged as new bets, never as excuses:

- **[H, untested]** A destructive snapshot captures one side of a two-sided process, which would make a symmetric log-odds chart the wrong coordinate for that read-out. Settled by the same comparison in living cells followed over time.
- **[H, untested]** The fibre check failed as a veto because it acted on output rather than on a represented state. Settled by a state-level version scored against the same 300 questions.
- **[H, untested]** Where a pair behaved like the larger single effect alone, the read-out was following a maximum-like rule. That kind of rule is proved to have no ruler at all ([`max_no_ruler`](../formal/BoundedObserver/Extensions/SoftMax.lean)), so no choice of chart could have made those effects add. Settled by fitting the sharpness of the rule once and predicting a second, held-out set of pairs.

A failed test stays failed whatever its reading. The reading is a new bet with its own way to lose, and until it is run it buys nothing.

The One Law release keeps a list of its own. It took 83 short leaps into other fields, and 17 of them failed. Each is told with its numbers in [LEAPS.md](../papers/one-law-2026-12-17/LEAPS.md).

Earlier failures are kept too: H1, Recovery Lab, the two earlier Virtual Cell flights, the rejected VCC candidate, the T15/T15b failures and the separate cosmological test outcomes. See the [evidence atlas](https://thantiklermcirony.github.io/bounded-observer/evidence.html) and [laboratories](https://thantiklermcirony.github.io/bounded-observer/labs.html).

## 4. Open bets — `[H]`

The three doors, the convergence claim at the top of this page, and the remaining untested entries in the registry. The [One Law paper](../papers/one-law-2026-12-17/THE_ONE_LAW.md) adds fifteen bets in its section 16, each with its way to lose. Seven of them bear on the law and on gravity. The other eight are about living things, machines and minds, and do not decide about the law.
