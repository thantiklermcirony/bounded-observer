# A turn reveals what a perfect echo hides

**Daniel John Murray · The Bounded Observer · R309 · 28 December 2026 · Research in progress**

[Try the experiment](index.html) · [Derivation](Corners.md) · [Error bound](Stability.md) · [Reproduction](Checks.md) · [Four supporting Lean results](Corner.lean)

Two possible worlds give a reader the same memory score. Both send a message back perfectly. One even returns an arbitrary quantum state exactly as the other does when the reader uses the same calibrated mirror. **A different journey tells them apart.**

Take three short steps. Record whether the carrier goes left or right along the first axis. Turn to a second axis for one step. Then try the first axis again. Keep all three records but compare just the first and last signs. The spin must survive the handover after each step.

| Ideal reading | Common law | Hidden rotation |
|---|---:|---:|
| Pass the calibrated mirror test | 100% | 100% |
| Same sign on two steps along one axis | 25% | 25% |
| Same sign before and after a turn | **12.50%** | **38.41%** |

These are calculated probabilities for a particular pair of four-state devices. The rotation is 60 degrees and the extra twist is either zero or 36 degrees. The [counting test](threshold.py) gives one concrete target. Make **57 independent journeys** with the same device. Predict a hidden rotation for 14 or more matches. Under each of the two specified laws the probability of a wrong decision is below 1%. A device outside both alternatives can still receive either label. No physical trial has been run.

## What makes this relevant to the whole programme?

The [starting law](https://github.com/thantiklermcirony/bounded-observer/blob/065563740ce7f47e6f6043f13812611d0a21fc14/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean) fixes a representation of an entire system of returns. We normally possess only a tiny selection of those returns. The important question is which additional journey can replace knowledge of a much larger table.

1. [Two-way exchange](Motion.md) gives explicit rival dynamics. The same late-choice score and perfect replies leave room for a split in propagation. Even a coherent echo can conceal it. The construction separates an independent final question from arbitrary access to the running clock.
2. [The turn theorem](Corners.md) gives an equality test using direction records. Under the stated controls, attaining the limiting correlations on every required turn fixes the allowable form of the local rotation. At a special angle two extra four-sign tests are essential for this protocol. Under a further smooth limit one recovers a common relativistic energy relation.
3. [Imperfect readings](Stability.md) bound how far the rotation can be from the required family. The estimate is conservative and becomes uninformative in some regimes. [Arithmetic and simulation](corners.txt) · [Perturbations](stability.txt) · [Threshold](threshold.txt) · [Lean dependencies](Corner-log.txt)

## Two related boundaries on what a reader can infer

* [Silence and storage](Blanks.md) separates immediate absorption from retaining a load. In a reversible example, a hundred million blank contacts can give a signal with probability below 0.000976563 on a uniform start even though every initial state eventually signals. A specially prepared state signals immediately.
* [Returning the same kind](Kinds.md) distinguishes total traffic from the return of a particular type of signal. Conversion can suppress a type. Forgetting the incoming type among loaded inputs alone is weaker than a test including the empty port. Reusing a closed system also differs from supplying a fresh port each time.

## The open question

The calculation identifies the readout rule, the transfers between steps and a measurable equality that would suffice. Why would the world supply those operations and saturate that equality? The exact proof assumes the three directions and the four-state device. It does not show that nature must build them or fix a mass, a dimension or a universal dynamics.

A useful next challenge is to replace the separately supplied spin-preserving transfers by a local reversible apparatus with its own clock, direction records and reset cost. Compare it with an apparatus that copies exactly the same sign frequencies but changes the surviving spin. Only a measurement that can distinguish those two instruments can support the physical interpretation above.
