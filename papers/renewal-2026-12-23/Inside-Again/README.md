# Can an observer leave the clock intact?

**Daniel John Murray · Bounded Observer · 23 December 2026 · R31 · Working paper**

[Paper](Inside-again.pdf) · [Try the comparison](index.html) · [Proofs and replay](Checks.md) · [Detector results](parity.txt) · [Public R22 starting point](https://thantiklermcirony.github.io/bounded-observer/records.html)

## The winner depends on the second observer

Two clocks show eight distinct ticks. Their common time is unknown. One is ahead by a uniformly chosen number of ticks. Ask for that whole number. Now impose a second requirement. When the first reader's answer is ignored, the state for each offset must be unchanged. A different clock wins.

| Clock | Best single use | Best preserving use | Information preserved |
|---|---:|---:|---:|
| Equal gaps | 43/64 | 15/64 | 3/8 bit |
| Rates 7, 6, 4 | 28/64 | **20/64** | **7/8 bit** |

The two clocks can agree on the integer tick readings of the preceding study. They move differently between ticks. The new winner has the smallest squared speed among maximizers for this eight-tick problem. Its speed cost is 101 against 21 in the chosen units. The optimal preserving score for a minimal n-tick source is the sum of gcd(n,t) over t from zero through n−1, divided by n². The prime factors enter because time labels here form a finite cycle.

## What the second observer gets

An unchanged averaged state can still be correlated with the answer. Require a genuinely independent return for each offset and both exact scores drop to **1/8**, the blind guess. [The tradeoff](renew.txt) describes how much information can be recovered as residual correlation is allowed. This calculation allows an unrestricted meter. Pages 11–12 separately constrain the initial order in the meter.

## Try to tell them apart

Ask the easier question of odd or even. A common one-bit detector at peak coupling gets 75% right on either clock. In a separate calibrated check on a known odd input, the first clock leaves its original support with probability 89/420, the second with probability zero. Each model requires its own support test. Reading the first bit alone misses this difference.

These are finite quantum predictions under a specified choice of resource and task. The [checking guide](Checks.md) separates the 61 Lean statements from the written proofs and computations. No physical data were used. The theory still needs an account of which task, preparation and available resources the underlying dynamics would select.
