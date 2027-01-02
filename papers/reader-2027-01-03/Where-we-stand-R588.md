# A comparison can reveal what every separate reading misses

**Bounded Observer · R588 · 2 January 2027 · Local research edition**  
[Try the experiments](R588-comparisons.html) · [Research index](Draft-R588/README.md) · [Replay](R588-replay.txt) · [Previous edition](Where-we-stand-R587.md)

Imagine two hidden clocks, each with a light that comes on and goes off as it turns. From either light alone, clockwise and anticlockwise can look identical. Suppose you record both lights, as often as you like, and compare your notes afterwards. Could the question of relative direction still be undecidable?

In the [two-spin model](Draft-R588/Experiment.md), yes. Even if you choose the next reading based on everything you have seen, the two possibilities give identical probabilities. Now change just one operation. Halfway through, ask the machine **“Do the bits match?”** Leave it undisclosed which of the two matching or differing possibilities occurred.

Start both bits at zero and use the calibrated wait on either side. The predictions separate completely.

| Middle reading | Same motion | Opposite motions |
|---|---:|---:|
| Read both bits separately, then compare | 50% chance parity changes | 50% |
| Directly read only whether they agree | **100%** | **0%** |

Parity changes when the answer switches between equal and different at the last read. If the starting bits differ the two predictions reverse. The product of all three parity signs removes that dependence. What matters physically is what the apparatus resolves. A detector can destroy the distinction even if no human ever sees its output.

The [Lean calculation](Draft-R588/Perfect.lean) checks every starting string, answer and final string of the ideal two-spin design. [Local Aer](Draft-R588/wheel.txt) checked 120 circuits including timing, readout and phase controls. A single unknown phase error can reverse the verdict. This is a testable model prediction awaiting physical calibration.

## The larger result

For a finite closed quantum system with one distinguishable state per complete record, the [main proof](Draft-R588/Law.md) answers a more general question. Which yes-or-no readers are enough to recover the entire fixed law of motion?

Take any two possible complete records. Ask how many of those two would answer yes to each question, giving a list of zeros, ones and twos. **If that list identifies every unordered pair uniquely, the reader family suffices.** If two pairs share their list, some generators escape identification. This is the exact criterion for a guarantee over all generators, including systems with disconnected parts.

The proof works even when several bits change together, some transitions are missing and different frequencies coincide. It leaves a choice of phase convention, an energy zero and a reflected description on each disconnected component. [The preparation test](Draft-R588/State.md) shows when an independently known energy ordering can choose between the descriptions. It also gives a case where even two physically distinct passive states, one thermal and one nonthermal, agree on every permitted record.

Four bits need at least nine parity instruments for the universal test. [The catalogue](Draft-R588/Readers.md) gives an example. A small set of instruments can still require very many different timed experiments. The numerical inverse recovered 185 test systems from **ideal response coefficients**. We have no general noise guarantee for reconstructing all their coefficients from a small data set.

## What follows for a world inside the model?

| Branch | What changed | Where the argument stops |
|---|---|---|
| [Geometry](Draft-R588/Maps.md) | Count the elementary changes required to alter one bit while restoring all others. That measured cost bounds how far a chosen interaction map can depart from another compatible description. | No scale-independent agreement for unrestricted systems. The map need not be physical space. |
| [Matter](Draft-R588/Exchange.md) | Two particles on a four-site junction can end in the specified pair of sites with certainty under one rule and never under another. Every one-particle experiment agrees. | A conditional interaction can imitate the exchange sign. This does not identify the elementary particles of nature. |
| [A shared speed](Draft-R588/Metric.md) | In one lattice model, a specified high-temperature optimization favours cancellation around squares. With a shared budget and a scaling limit, different masses acquire a common limiting cone. | The grid, free-fermion model, energy budget and optimization are inputs. At finite spacing speeds can differ. |
| [Necessary memory](Draft-R588/Memory.md) | A calculation from nine interventions per cue finds the best performance still possible after erasing a local record. Two machines with identical intact and replacement scores can fall on opposite sides of an 80% requirement. | The machine, test of continuation and allowed interventions must be specified. This cannot establish subjective experience or the inevitability of life. |

## Where two branches meet

[The record and the cone](Draft-R588/Horizon.md) puts a memory into a physical transport problem. A machine has to carry an earlier cue far enough to answer a test before its next operation is enabled. It gets one excitation and must answer even when nothing arrives.

The best possible success equals **one half plus half the product of the surviving cue distinction and the greatest arrival probability**. Both quantities are measurable in the stated model. This gives the minimum memory that must survive, and the greatest distance over which even perfect memory could help.

On the same 176-site chain, at the same time and separation, two different mass parameters give maximum success of **89.84% and 51.28%**. A 75% requirement is attainable in the first and impossible in the second. A proposed calibration uses at most 364 trials, can withhold judgment, and has a calculated false-certificate probability below 0.5% under its preparation and channel assumptions. [Exact calculation](Draft-R588/arrival.txt)

In the scaling limit of the specified wave model, the same cone that limits propagation also limits the speed at which the machine can retain any fixed, nontrivial performance advantage. That link is the main reason to study these branches together.

## Where the theory stands

The programme started from what an observer can do inside a system. We can now say considerably more about what comparisons can establish, which freedom survives every record, and when an observer must preserve a record to continue a task. The results explain how to recognize a law **given a class of possible worlds**. They leave open why the world would select this class and these particular dynamics.

A decisive next test is to replace ideal instantaneous comparison instruments by travelling, finite-energy readers evolving under the same law as the thing measured. Which comparisons remain possible before the required answer is due? The chain calculation shows why this matters. A powerful comparison network supplied for free can make separated spins look tightly related even when their free motion has no interaction at all.

All experiments in this edition are mathematical or simulated. The new work does not establish a complete theory of nature, a gravitational field equation from observer premises alone, or physical confirmation of the programme.
