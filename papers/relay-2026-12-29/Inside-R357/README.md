# Can a clock discover its own mistakes?

**Daniel John Murray · Bounded Observer · R357 · 29 December 2026 · Research in progress**

[Illustrated paper](Bell.pdf) · [Text and equations](Bell.md) · [Try the four questions and score a test](index.html) · [Whole programme](Overview.md) · [Reproduction](Checks.md)

Does the clock sometimes cover two steps of the world before an observer hears one bell? A signal sent from just one location can reveal how often this happens in a specific family of models. The same answers can also mislead an observer about what its clock is doing. The way out is to intervene.

**The sharpest result is a test with four settings and no upper bound on the size of the rival system.** Take one fixed reversible quantum step. Prepare a single pure state, test for a return to exactly that state and allow a switch that reverses its sign. Even infinitely many additional sites cannot account for the four target probabilities below. Let the detector accept two states instead, and an extra clock bit that merely alternates between two motions can copy every answer.

| Repeated experiment | Fluctuating clock | One regular three-level fit | One alternating fit |
|---|---:|---:|---:|
| Wait one bell | 23.50% | 23.50% | 23.50% |
| Wait two | 61.84% | 61.84% | 61.84% |
| Wait three | 46.06% | 46.06% | 46.06% |
| Wait, flip, wait | 66.25% | 10.01% | 66.25% |
| Wait, flip, wait twice | 41.39% | Already excluded | 73.26% |
| Wait, flip, wait, flip, wait | 41.39% | Already excluded | 9.51% |

The entries are calculated probabilities rounded for display. The two fitted competitors illustrate the proof. The fourth answer of 10.01% belongs to one particular fit. The bound excludes **every** fixed rank-one fit of all four, including choices that give other fourth answers. The last two questions together exclude predetermined two-state unitary schedules for this target. Arbitrary hidden memories and other causes of lost coherence remain open.

## The reasoning, in order

1. **The clock and the signal.** [Ticks](Ticks.md) recovers the mixing probability and phase from one nonconstant multiplier when the chance of taking two ticks lies in the closed interval from zero to one third. This threshold is sharp for universal recovery. Two observations at different magnitudes can do better. [Calibrate](Calibrate.lean) includes the finite exponential recovery and ambiguity proofs.
2. **The limits of repetition.** [Three](Three.md) and [the joined theorem](Three.lean) identify the clock and gap up to reflection from return probabilities for three waiting lengths under a two-phase promise. Two lengths can leave this ambiguous. Even perfect agreement on all three does not verify that promise.
3. **An intervention.** [Four](Four.md) gives the dimension-independent inequality, a sharp constant and a necessary and sufficient test of whether a coherent realization exists in any dimension. [Compare](Compare.lean) joins the necessary inequality to the contracted-mode prediction. The full converse and minimum dimension are written arguments.
4. **Where a record can hide.** [Bit](Bit.md) constructs a reversible four-dimensional imitation and gives two more questions. [Six](Six.lean) proves the final planar contradiction under the derived inner products. The distinction is between putting extra states outside the return site and allowing information to survive inside it.
5. **How much memory matters.** [Cost](Cost.md) establishes the exact price of independent calls from a pure launch when the user can intervene freely. A device with only 420 hidden states can copy all sign histories for a particular 20-step experiment while complete independent access would require 1,048,576 hidden states.
6. **Build a finite device.** [Finite](Finite.md) gives a three-site, seven-question experiment run by a single reversible update, with a 24-state internal clock and ten flags for the timing history of each trial. It assumes controlled pauses and fresh registers. It does not renew its own memory indefinitely.

## Prospective tests

| Decision | Trials | Calculated guarantee under its assumptions |
|---|---:|---|
| [Fixed step, rank-one return](Test.md) | 8,000 | False rejection at most 0.8711%, power at least 99.0227% at the target |
| [Same question with conditional probability deviations up to 0.005](Test.md) | 24,000 | False rejection at most 0.0802%, power at least 99.1250% |
| [Time-dependent, predetermined two-state schedule](Bit.md) | 120,000 | Both errors below 2.4% for the specified alternatives |
| [Rank at most six across a separate handoff](Finite.md) | 7,056 | Both errors below 2% for the specified alternatives |

Each is a separate protocol. Select the design before collecting data. The scores do not include unknown drift, uncontrolled memory leaks or arbitrary postselection. No laboratory data are reported.

[Previous study](../Inside-R356/README.md) · [Formal and numerical checks](Checks.md) · [Manifest](SHA256SUMS.txt)
