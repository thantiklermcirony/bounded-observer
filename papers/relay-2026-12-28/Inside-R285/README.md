# R285 · How much must the observer remember?

**Local research edition · 27 December 2026 · Quantum records**

[Interactive comparison](index.html) · [Detection law](Reader.md) · [Reader design](Construction.md) · [Full measurement](Projector.md) · [Lean](Record.lean) · [Replay](Checks.md)

A finite source can hide its limitations in the relations between successive releases. R284 asked how long an unrestricted reader has to watch. Here the reader has to live by the same charge conservation rule. Its ability to keep different charge levels in superposition changes the answer.

## The result in one example

Give the source room for a charge difference of four pairs. Require at least 95% detection against every such source, including a source programmed to be hard to detect.

| Allowed false alarms on the ideal | What the reader keeps between turns | Releases | Status |
|---|---|---:|---|
| None | Classical counts only | No finite number | Impossible |
| None | Charge width 1, three quantum states | 608 | Constructive guarantee |
| None | Charge width 18, nineteen quantum states | 66 | Earliest possible deadline |
| None | Charge width 130, 131 quantum states | 66 | Reproduces the strongest measurement on every input |
| One in a million | Classical counts only | 221 | Exact minimum for width zero |
| 5% | Classical counts only | 63 | Exact minimum for width zero |

The third row answers the detection question at the first possible deadline. The fourth buys something extra. It reproduces every outcome probability of a specified measurement even on inputs outside the two hypotheses. The 608 figure is sufficient. The exact width-one minimum is open.

## What scales

With no false alarms, a reader with fixed positive charge width needs a number of releases growing cubically in source width. If reader width grows in proportion to source width, the cost falls to quadratic. With any fixed small positive false-alarm allowance, ordinary counting already has quadratic cost. The [main proof](Reader.md) gives the crossover when the allowed error shrinks, and an exact finite answer for a reader with zero charge range.

The [construction](Construction.md) compares two routes to one measurement record. It uses integer counts of possible continuations to set charge-conserving rotations. The [formal checks](Checks.md) include the integer certificate for the 608 example. Full mathematical arguments extend beyond what has been formalized.

## Scope and next test

The ideal has one common phase throughout the run. The rival has a fixed charge range, fresh definite input, permanent release and no feedback from the reader. The reader has unlimited classical control, exact operations and no fresh phase references. These are assumptions of a model. No experimental validation, derivation of spacetime or universal dynamics is claimed.

The next test is to put the clock, controller and preparation inside the same resource budget. A long calculation on an unpriced classical record can conceal a physical requirement. Determine whether the cubic guarantee survives with a fixed autonomous update and bounded control memory. Keep the result separate from the parallel falling-observer calculation until a common source and measurement are specified.
