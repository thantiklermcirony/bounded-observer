# A record without an outside clock

**R22 · Daniel John Murray · Bounded Observer · 23 December 2026 · Working paper**

[Read the paper](Internal-record.pdf) · [Interactive source](index.html) · [Proofs and reproduction](Checks.md) · [Apparatus results](apparatus.txt) · [Memory results](price.txt)

## What makes a before-and-after reading trustworthy?

Consider a clock and a bit that never interact. Prepare the same joint state many times. Read both once per copy. **At the entrance the bit reads 1 in 10% of the copies. At the exit it reads 1 in 90%.** Nothing has flipped. The two clock positions selected different proportions of the original mixture. Even the frequency of each hand position is perfectly uniform.

The paper gives an exact test for this problem on a finite clock with a single path and positive links. If the sequence of link strengths and local terms reads the same in reverse, both ends sample every standing wave equally. If it fails, some stationary preparation exposes a difference. The size of the worst possible difference can be calculated. This holds for the specified charge-preserving comparisons. Other clock positions need their own checks.

## What a working memory costs

The [R20 population result](https://github.com/thantiklermcirony/bounded-observer/blob/d1085f4259ef2d17cc6dd618175c63698ad9e2bd/papers/memory-2026-12-23/Inside-Delay/Room.md) assumes random contacts with phase information removed. R21 showed how a coherent interaction can defeat that prediction. Here a fixed Hamiltonian inside a closed finite quantum system implements the contact, random pair selection, loss of accessible interference and storage of an answer. The model includes a hand and an explicit sequence of operations. It needs no Euclidean spatial metric.

* **Storage.** The 61-site example with 249 contacts uses about 2,955 bits of register capacity. The group and clock are additional.
* **Preparation.** The contact addresses, flags and sampling address can all be maximally mixed. Only the output bit must be blank for the exact ideal readout in this implementation. With a thermal group and hand before dressing, the minimum global relative entropy for an exactly blank entrance bit is log 2 nats. Other group preparations can add cost. An arbitrary desired entrance quality has its own optimum on page 10.
* **Limits.** Fresh cells are still supplied. Reusing a cell can destroy the prediction. The relative entropy compares two states of a specified apparatus and does not give a universal cost in joules. A rare exact outcome can force a very large pure environment even when the mean alone is easy to copy.

## Read the argument in order

| Pages | Question | What is established |
|---|---|---|
| 1–3 | When does an internal clock compare like with like? | A condition on return moments, a polynomial test and the reflection criterion. |
| 4–6 | What does the bit predict after a finite wait? | A two-sided error bound including phase leakage and conserved variation across groups. |
| 7–10 | How much memory has to be clean? | Separate capacity and preparation bounds, a mixed counterexample and a noise curve. |
| 11–12 | How would we catch a misleading clock? | An explicit comparison rule, its ideal error rates, an independent moving-hand calculation and related work. |

## What remains open

The construction assumes quantum mechanics, the gate sequence, the available pairs, the thermal reference and initially independent cells after undoing the circuit. It does not explain how those resources form, why nature chooses this dynamics or how subjective experience arises. The next physical question is whether a smaller reusable environment can sustain the same prediction when a record is read between contacts. A match of one final count cannot decide this.

The calculations use no hardware data. The proofs and the written physical arguments are distinguished in the [checking guide](Checks.md). Independent review is open.
