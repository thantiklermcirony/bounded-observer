# When the switch is inside the world

**Daniel John Murray · The Bounded Observer · R323 · 28 December 2026 · Working study for review**

[Two-tick proof](Two.md) · [Third-tick challenge](Future.md) · [Exact memory](Meter.md) · [All checks](Checks.md)

An observer has two accounts of the same experiment. Both predict every observation the observer has made. Does this mean the choice between them can never matter?

In R322, even complete experiments at whole clock ticks could miss an energy change. In R323 the physical mechanism for choosing the experiment moves while the clock runs. The two models now give different predictions **for the switch itself**.

## Three different questions

| Question | Result in this model | What it costs |
| --- | --- | --- |
| Which of two candidates is present? | [One switch bit](Simple.md) gives at least 98.68% success with equal priors across the R322 family. | An added zero-deformation reference, coherent motion and a specified read time. |
| Can the particle and switch return while a memory keeps the answer? | [Three memory levels](Meter.md) suffice for perfect discrimination at one tick and are necessary in this architecture. | A calibrated interaction, coherent preparation and access to relative phases. Copying the answer requires additional physics. |
| Can we infer the laws without being handed either candidate? | [Two observation times](Two.md) suffice for almost every tick length when the only matrices commuting with both blocks are scalars. | Known form of the transfer, repeated preparations, access to both output arms and a switch coherence measurement. |

These are different apparatus designs. Their advantages cannot be added together without a further construction.

## Why test a third tick?

A person who fits a unique answer may have overlooked a memory. In the [withheld-time test](Future.md) the rival agrees with **every visible experiment** through the first two ticks and then fails a numerical prediction by a factor of more than 37 relative to the chosen tolerance. A hidden three-state counter suffices.

There is an exact converse. With an independently justified bound of D hidden dimensions, a fixed joint unitary and a common hidden launch, matching the complete visible unitary channels at all of the first D ticks forces agreement forever. The two-time energy test provides less information. It cannot establish that bound.

## Research path

1. [The moving switch](Simple.md) explains why a forbidden observation becomes possible. The [three-level meter](Meter.md) uses just the original two orientations and keeps the result while returning the rest of its active system.
2. [One known reference](First.md) recovers the unknown energy operator by conservation. In the smallest R322 example it recovers +2/7 and −1/7 relative to the same baseline. [Neither arm known](Two.md) identifies both, up to energy origin and units, under a measured rank condition.
3. [The control criterion](Orbit.md) describes what a calibrated family of forces can identify at a fixed clock interval when entire channels are accessible.
4. [The hidden memory test](Future.md) asks what a successful reconstruction can guarantee about the future. [The cost of keeping an answer](Record.md) gives a separate engineered network with 99 readable whole ticks and a return to blank at tick 100. Its 200 active states are minimal under the stated stronger record constraints.

## What this establishes

The device that makes an observation can carry evidence unavailable from the isolated system. Energy conservation can help infer an unknown law even when the reference device also needs calibration. The mathematical cost of an unnoticed memory can be counted. An exact fit and a dependable forecast are distinct achievements.

These are finite quantum models. The clock interval, state preparation, switch interactions and measurement access are supplied. A complete physical observer would have to build those capabilities, pay for them, and preserve or erase its answers under one dynamics. No result here determines the gravity of our universe. The main arguments are on paper. [Switch.lean](Switch.lean) and [Record.lean](Record.lean) verify 26 supporting statements. The seven calculations are simulations and algebraic checks, with failures retained. No new laboratory measurements are reported.
