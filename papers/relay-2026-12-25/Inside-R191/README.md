# R191 · When can an observer restart a clock?

**Daniel John Murray · The Bounded Observer · Main physics · 26 December 2026 · Ongoing research**

[Try the comparison](index.html) · [The finite theorem](Main.md) · [From counts to motion](Clock.md) · [Lean source](LoadLaw.lean) · [Reproduce](Checks.md)

Imagine starting a clock again a moment later. Could that small wait quietly make some parts of the record count for more than others?

The original law says how a finite observer counts returns. It gives **whole numbers** of independent records. Now suppose an ordinary wait can itself be a fresh starting point under that law, once we remove a common gain. A change in relative importance would have to move at least one whole count. A clock that runs continuously can take steps too small to do that.

**For a single coherent, repeatable advance, that argument forces unitary evolution after the common gain is removed.** The crucial premise is that the new starting point is admissible for the very same tests. It can fail. An observer who misses which of two alternatives occurred can lose phase information while all the averaged starting counts stay the same.

## How far does it reach?

| Step | What follows | What we still supply |
|---|---|---|
| [Count returns](Main.md) | A sharp forbidden interval for changes in relative weights. In three dimensions a nonzero defect costs at least 1/2. | The original complex exchange law and its validity at a proposed new origin. |
| [Run the clock](Clock.md) | A Hermitian generator after common gain removal. An alternative diagnostic uses the curvature of the total return strength. | One coherent stationary advance, an additive elapsed label, continuity and admissible restarts arbitrarily close to zero. |
| [Build the spectral reading](Clock.md) | A damped sum of timed returns gives the finite resolvent used in R190. Its overlap matrix has bounded rank. | Coherent preparations, a reference phase and a particular readout procedure. |
| [Calibrate a dial](Dial.md) | Two uncalibrated switches can reveal their relative strength from six exchange probabilities. | Independent evidence that the switches add and access to pure return states. |
| [Check the two controls together](Calibration.md) | A counterexample to dropping either the common input geometry or the spectral bound in R190. | Independent load anchors or a certified spectral interval, depending on the ambiguity. |
| [Compare two ways to implement one change](Compare.md) | A single randomized comparison bounds every tick in an entire window. | Fixed unitary steps with a common record, a coherent comparison and uniform sampling. |
| [Test a wave equation](Field.md) | With local bounds, the middle of three readings identifies the sign of a kinetic coefficient even on an unknown monotone display. | A specified second-order homogeneous wave model and a repeatable local perturbation. |

## Why the comparison matters

The same 150 simulated readings can predict opposite outcomes when two controls are used together. Another model matches them all while putting both results within 0.001 of a coin toss. This is a precise limit on what separate observations can establish.

[Turn one clock's axes](index.html) while keeping every separate frequency unchanged. At 45 degrees in the eight-tick example, the two clocks disagree often enough to produce a dark click on **25%** of comparisons, averaged over uniformly chosen ticks. Correctly aligned ideal clocks give zero. The [calculation](Compare.md) also bounds what we could infer from a quiet detector. These are theoretical predictions and simulated results. No experiment is reported here.

## Where the physical question now sits

The [Lean proof](LoadLaw.lean) connects the finite restart threshold directly to the [original law](https://github.com/thantiklermcirony/bounded-observer/blob/cc70d9a08efc732c5c6808c79241de1ceafe6259/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean). The continuous argument, instrument construction and further experiments have separate proofs on paper. The [audit](Checks.md) lists the boundary of the formal verification.

**Every finite Hermitian generator still passes the restart test.** The argument constrains the form of evolution but leaves specific interactions, constants and the gravitational law open. A local source in a wave equation can even have infinite exact response rank on one port. A finite observer does not automatically make the entire source a finite clock.

The next physical question is whether a locally applied change and an independent clock reference can be made to agree under the same stress, energy and composition rules. The answer needs a joint prediction that remains different after allowed changes of apparatus. A successful test shared with ordinary quantum mechanics would establish compatibility within its scope.
