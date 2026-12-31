# Can a clock tell you the law without telling you the time?

**Daniel John Murray · The Bounded Observer · 30 December 2026 · R462 local research draft**

[Guide and proofs](Draft-R462/README.md) · [Earlier step](Where-we-stand-R461.md) · [Research overview](R452-R462.md)

Imagine a clock with no hands. It rings once, at a random time. You can perform one operation before the ring and one afterwards. Each repetition gives you a single sign.

**Those signs can test an entire proposed pattern of interactions.** The trick is knowing something about how the clock rings. Its randomness can carry information about the motion, even if nobody knows how long an individual experiment lasted.

![The waiting law and the sign of an interaction](Draft-R462/Bell.svg)

## What the mathematics forces

Ask the observer to score every proposed frequency with a simple squared error, using only average readings before and after one bell. Under the exact rules in [the clock theorem](Draft-R462/Rule.md), the clock has to behave in a specific way. Given that it has not rung, the chance of waiting another minute is the same as when it started. An immediate ring can be mixed in if allowed.

Starting with counts of ticks gives the corresponding stop-or-continue rule. When observers group ticks together the same rule survives. [The continuous result follows](Draft-R462/Ticks.md) if the same event can be compared at arbitrarily fine scales. With a fixed tick size it is possible to miss a whole oscillation. If we relax the squared-error requirement, different clocks can work.

## What an experiment could decide

With four modes and only one specified interaction, the sign of the interaction changes which control result is more common. A [256-trial design](Draft-R462/Trial.md) gives a calculated error bound below 1% across a fourfold range of rates, subject to its clock and calibration assumptions. This is a proposed experiment. It is designed to check what can be inferred from restricted observations within quantum mechanics.

For a much larger question, an observer can score [all possible pair strengths](Draft-R462/Bell.md) using a quadratic fit. A zero would establish that the proposed law accounts for the observed exchanges at all times in that model. Multiple graphs can still agree. Adding the same strength to every pair can make a sparse graph fully connected without changing what the observer sees. This is a precise limit on inferring physical neighbours from those observations.

## What the observer still owes

Repetition requires resources. A [counterexample](Draft-R462/Reuse.md) shows a stationary system can pass indefinitely with probability 99.75% even though the proposed motion fails at the example tolerance. Watching the same system can repeatedly select the same uninformative part of it.

The question left by this study is whether the observer can supply its own clock, preparations and controls using the very interactions being tested. The [formal boundary](Draft-R462/Formal.md) separates thirty Lean statements from the wider written proofs.
