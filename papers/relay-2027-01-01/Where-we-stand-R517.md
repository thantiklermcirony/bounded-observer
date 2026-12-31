# When does agreement about the past predict the next reading?

**Daniel John Murray · Bounded Observer R517 · 31 December 2026 · Local research edition**

[Interactive clock](R517-clock.html) · [The theorem](Draft-R517/Three.md) · [Formal ledger](Draft-R517/Kernels.md) · [Proof replay](R517-replay.txt)

Imagine two laboratories agree on everything they have recorded. One claims the next operation will reset their little clock. The other claims it will stop. How could an observer decide which is right before taking that step?

This puts a useful outside reader's question to work. The reason to start with records is that one should be able to say exactly which further predictions their agreement licenses. A reader recognizing that aim is a good sign for the exposition. The mathematical test is to construct a competing device that agrees about the past, then find the smallest extra condition we can justify that rules it out.

## A prediction from a single number

Make three independent preparations from one source, applying the same operation zero, one and two times respectively. Compare the first two. Record a plus or minus sign and keep the surviving record. Compare that record with the third and keep the second sign too. Repeat this fixed sequence.

In the stated model a comparison with associative signed multiplication can give opposite signs at most **50%** of the time. The larger comparison model allows **56.25%**. At exactly that upper probability, the three preparations determine a disk of possible records. The same operation must then bring the third back to the first. No positions or speed enter this implication. The question concerns an exact probability, which a finite count cannot establish.

The numerical ceiling has [earlier quantum precedents](Draft-R517/Sources.md). The result worth examining here is the implication from operational assumptions to a future action on a whole generated set. [The direct Lean theorem](Draft-R517/Return.lean) is named Inside517.Return.cycle. The finite-dimensional proof does not assume that the device uses quantum matrices.

A rival exposes the cost of this result. A device with three classical labels gives exactly the same four sign probabilities and **stops** at the third label. Regroup the comparisons. Its product of signs now has mean zero where the first arrangement had mean minus one eighth. [The counterexample](Draft-R517/Three.md) gives a way to challenge one premise using further comparisons. A rival that uses hidden labels almost invisibly poses a separate problem for approximate tests.

## What the observer has to bring

| Question | Supplied in this argument | What follows |
|---|---|---|
| Where is the observer? | A device accepts records, returns one and supplies a sign. It can be used again. | A geometry of distinctions. Physical space remains to be derived. |
| Where does time enter? | An order of operations and one repeatable step. | An exact period of three on these records at the maximum. The duration of a step and the motion between readings remain free without [another test](Draft-R517/Between.md). |
| How do we know two records are the same? | The same record can be substituted in all allowed continuations. The step respects those distinctions. | A prediction for a future record. Equal predictions alone cannot establish a common historical origin. |
| How much quantum structure is built in? | Independent preparations, probabilistic mixing, finite dimensionality, minimality and four families of comparison laws. | A real disk in the equality case. A complex qubit or a universal quantum law requires more. |
| Why does nature supply these operations? | The model assumes their availability. | Still open. A derivation of their physical feasibility and limitations would change the status of the programme. |

The [public programme](https://github.com/thantiklermcirony/bounded-observer) and this edition share a long-term aim. A physical account must include the resources that make a record, a second copy, a fresh reference and a repeatable operation possible. The proof here covers a consequence of having them. The formation of observers, felt experience, a universal dynamics, matter content, gravity and cosmological history are unresolved by this work.

## The most useful difference between nearly and exactly

* [Finite precision in the comparator](Draft-R517/Errors.md) controls specified comparison histories under stated uniform errors. One can be fooled if the subsequent operation reads a label that those comparisons usually discard. The [hidden-label example](R517-return.md) lets comparison errors tend to zero while the missed change in the final sign mean stays at least three quarters.
* [Matrix proof](R517-return.md). In ordinary finite matrix theory the worst return error scales as the fourth root of the shortfall from the maximum for positive trace-preserving steps. Requiring consistency on one specified input shared with an untouched two-level reference improves the exponent to one half. Both exponents are sharp. This is a difference in guaranteed accuracy. A conventional quantum channel already passes that consistency test.
* [Restricted records](R517-rays.md). A second proof starts with the comparison device and ten extra checks on three records and a reference. They can be expressed in comparisons on at most four input records at once. A fourth-root bound follows even if the observer has access to only a narrow set of preparations. Error in the ten checks themselves still needs treatment. The mathematical constants give weak guarantees away from the exact limit.

## What a laboratory could challenge first

Choose a design in [Trials](Draft-R517/Trials.md) before collecting data. For the three equally spaced directions, at least 372 opposite signs in 699 trials would reject the specified conditional associative bound with a false rejection probability below 5%. It would leave the device assumptions and the return prediction to be tested separately. A direct return test needs a separately prepared record after three actual steps, with no shortcut that assumes the period.

[The circuit](Draft-R517/trine.qasm) was simulated. The published optical measurements [examined here](Draft-R517/Sources.md) concern a related statistic. There is no hardware result for our proposed protocol. An especially useful next test would insert the actual operation between records judged equivalent and fresh probes. A reproducible discrepancy there would locate a missing physical distinction.

## How much has been checked?

The main [proof replay](R517-replay.txt) includes 77 inherited and 33 new Lean declarations, both target comparison tools and a deliberately wrong target that was rejected. The [four separate geometric lemmas](Radius.lean) have their own [compiler report](Radius-log.txt). The full stability arguments remain written proofs. The [matrix checks](R517-return.txt) and [restricted examples](R517-rays.txt) are numerical checks on models. No outside scientific review is claimed.

For the main package follow the [replay instructions](Draft-R517/Kernels.md). Run the two supplemental Python files with assertions enabled and NumPy. Compile Radius.lean with the same prepared Mathlib environment and warnings treated as errors. The source contains the four dependency queries.
