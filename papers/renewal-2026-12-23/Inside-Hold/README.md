# How long can one bit remember?

**Daniel John Murray · The Bounded Observer · 23 December 2026 · R28 · Working paper**

[Read the 15-page paper](Inside-hold.pdf) · [Try the receiver](index.html) · [Proof and replay guide](Checks.md) · [Core Lean statements](Hold.lean)

A memory bit can give a perfect answer at one instant and be guessing again soon afterwards. Can the same kind of physical interaction keep a readable answer available while an observer is busy doing something else?

## One small example

Start with seven pairs of charged spins and a neutral memory bit. Each pair contains one unit of charge. The two possible signs differ in how the two ways of sharing that unit combine. The signs have the same charge probabilities. Every individual spin starts completely random, including the independent memory bit.

Let the same exchange act on every pair and connect them by fixed two-spin interactions. There are no pulses during evolution. Model time uses a unit exchange frequency.

| Question | Result for the stated ideal source |
|---|---|
| How good is one reading anywhere between times 60 and 140? | At least **99.28972%** correct at every instant. The integer certificate covers the spaces between the grid points. |
| What if the same tag is read five times? | **97.4944%** chance of five correct answers together at times 60, 80, 100, 120 and 140, calculated with measurement disturbance. |
| What if the read is chosen uniformly over a very long run? | **91.4829%** for this matched chain. A finite system can recur. |
| What if only the memory frequency changes from 1 to 1.3? | Its long-run success falls to **52.6604%**. With this mismatch even arbitrarily many extra pairs cannot bring the mean up to 56.7%. |

[Integer certificate](exact.txt) · [Timing, repeated readings and detuning](clock.txt) · [Full physical spin checks](hold.txt)

## The price of a lasting record

The original two-site receiver in *Where does a blank record come from?* can transfer a sign with certainty at a particular time. This paper recovers its active block for one source pair. It proves a different limit for the same single pair when the wait is uniformly random over a long run. Even with arbitrary additional scrambled storage, the mean success is at most 75% under a common fixed Hamiltonian in the stated charge sector.

For N perfectly aligned pairs, the sharp long-wait error infimum in the chain family is 1 / [2(N+1)]. Under unrestricted fixed interactions within the sector, the infimum for N ≥ 3 is 1 / [2(2ᴺ − 1)]. Pages 11–12 treat the two smaller cases. [Check the comparison](price.txt)

The earlier negentropy function J(c) measures the order in one pair. The receiver at time t carries J(c f(t)) nats about a fair sign. The response f(t) is calculated on page 3. The extra pairs are redundant copies of the same sign. They are a supplied physical resource. No claim of storing N independent answers is made.

## How would the observer recognise readiness?

Page 10 gives a conditional solution. Run reference chains carrying known signs alongside the data chain, and use their tag readings to decide whether to trust the data. The calculation bounds the risk of accepting a wrong answer and separately counts how often the reference checks pass. A rare pass at an early time can still leave the data at chance. The common start, calibrated references and the physical comparison remain inputs.

## What remains open

If the source was prepared in equilibrium using the same unknown exchange sign it is meant to measure, the unknown sign cancels. If the supplied pair order is imperfect, the specified chain cannot amplify it beyond the single-pair bias. Both failures matter for claims about how observation could arise.

This is a designed quantum model. The path, interactions, preparation and readout are explicit assumptions. What selects them, how an observer physically triggers further action and how many independent records local dynamics can maintain remain open. No laboratory verification or theory of everything follows from this calculation.
