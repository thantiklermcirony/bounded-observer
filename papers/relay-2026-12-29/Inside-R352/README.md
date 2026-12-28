# R352 · When do private records imply a shared system?

**Daniel John Murray · Bounded Observer · Research in progress · 29 December 2026**

[Whole programme](Overview.md) · [Eight-page paper](Share.pdf) · [Try it](index.html) · [Lean theorem](Join.lean) · [Reproduce](Checks.md)

Two observers have each verified how a signal moves among four independent directions. They have never sent a signal to each other. Can their private observations tell them what that first exchange will do?

**Yes, if the apparatus has room for fewer than two copies and passes the stated symmetry tests.** In the four-direction example, two plays of gate one must deliver the signal with certainty when the whole device holds four through seven dimensions. At eight, all the private observations can stay exactly the same while the transfer fails every time. The same theoretical distinction holds for arbitrarily long sequences.

Think of two identical floor plans. They could depict the same building or two copies. The new calculation shows exactly how much room a second working system requires, how to rule it out in a restricted setting, and how to make a prediction even when the total room is unknown.

## Three ways to ask the question

| Available evidence | What follows | Where to look |
|---|---|---|
| Private returns plus a limit on total capacity | A sharp threshold at twice the verified dimension. The response of a shared system follows from its local tests. | [General proof](Share.md) · [Four directions](Gate.md) · [Formal statement](Join.lean) |
| Private tests plus one common source | A sharp range of possible transfers. Covering 90% and 80% of the source gives 50% to 98% transmission for the chosen route. | [Source theorem](Source.md) · [Checks](source.txt) |
| Continuous waits, switching and one pooled arrival measurement | A test for the coupling structure and control action assumed in R351, even without an upper bound on the number of hidden states. | [Derivation](Pulse.md) · [Sixth-order test](switch.txt) · [Connection to R351](../Load-R351/Recognize.md) |

## Costs and ways to fail

* [Imperfect readings](Margin.md) give a bound from 110 private questions. High accuracy can take hundreds of millions of repeated launches. [Counterexamples and simulations](stress.txt) show how phase changes hide in private data.
* [A common motion](Rotation.md) can generate the finite tests under the connected incidence assumptions. It does not select the underlying graph. Even a twisted example gives full rotation control.
* [Finite waits](Intervals.md) bound short-time coefficients under a supplied bandwidth limit. [Control error](Drift.md) bounds later readings. [Approximate recognition](Near.md) bounds distance to a specified network if the needed invariants have been reliably estimated.
* [Time around a loop](Loop.md) shows how choosing the wait can change the number of launches by many orders of magnitude in a specified coherent model.

## What has been assumed?

These deductions concern finite quantum systems with repeatable preparations, consistent operations and a specified interface. The programme's original [one-law representation](https://github.com/thantiklermcirony/bounded-observer/blob/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/one-law-2026-12-17/THE_ONE_LAW.md) supplies the matrix description under its own hypotheses. Most of the experimental interface remains additional input. The [verification guide](Checks.md) separates formal proofs, written arguments and calculations.

There is no laboratory result here. The exchange prediction is also a prediction of standard finite quantum mechanics given these conditions. An explanation of why nature supplies the required controls, shared evidence and physical observers remains part of the theory of everything question.
