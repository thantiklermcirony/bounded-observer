# What can an observer recover before a deadline?

**Daniel John Murray · The Bounded Observer · R262 · 27 December 2026 UTC · Local research edition**

[Try the interactive comparison](index.html) · [Test the four arrivals](Ratio.md) · [Reproduce the work](Checks.md)

Two devices agree on every isolated step. One changes the sign of a wave on the second tick. Senders can discover the difference from four arrival bins, without knowing the wave speed or the absolute detector gain.

That is the practical result. The broader one concerns how much observation can tell us about the rule governing a world. In this example, the same reversible local rules admit a range of speeds. Asking for the best possible transfer of an unknown message selects a unique limiting speed **once the receiver and deadline are fixed** for the lifetime problem. Changing the deadline gives a different answer.

## One experiment, three questions

1. **Is the same rule really operating throughout?** The [odds ratio](Ratio.md) of two measured overlaps must be $25/9$ under the model. Reversing one phase changes it to 9 while all one-step routing probabilities stay fixed. The ratio test needs calibrated relative preparations and many clicks. A [smaller 24-tick protocol](Shots.md) instead distinguishes three specified settings with stronger absolute calibration assumptions.
2. **What if a signal can arrive but the receiver is moving?** The [exact spectrum](Spectrum.md) has a transition at the receiver speed. Below it the available probability falls exponentially with distance. At equal speeds the strongest and weakest inputs fall as inverse powers three and five. Above it a positive fraction survives at long distance until a singular endpoint with a completely hidden input.
3. **Which rule performs best?** With a complete archive and large starting distance, the [optimum](Optimum.md) guarantees about 1.87308% transfer at speed 0.93889534. Reading only the first two possible arrivals favours a speed approaching one with distance. Exactly one would lose a whole input direction.

## Two further deductions

* [How long the observer needs](Crossover.md). At matched speeds the first arrival is possible at twice the distance in ticks. Collecting half the worst-case lifetime guarantee takes about 2.049 times the cube of the distance. A function of the Airy type gives the complete leading time curve and its change as the speeds separate.
* [What the sender can hide](Source.md). The weakest probability from two coherent launch sites falls as the inverse ninth power. For a fixed number $m$ of these sites, the hardest input has inverse power $4m+1$. The paper gives a specific normalized launch and a proof for the complete hierarchy.

## What this tells us about the programme

The calculation derives a test without fitting the remaining walk parameter. It also shows why an instruction such as “maximize reliable observation” needs a physical account of the available preparation, time budget and receiver. The program has yet to derive that account from its starting law. This model assumes a discrete homogeneous line, nearest-neighbour unitary propagation with two internal modes, a single excitation and a specified receding absorber. There are no measurements of nature in this packet. It gives no physical speed constant, horizon law or empirical confirmation of a universal dynamics.

[Selected Lean proofs](Record.lean) · [Evidence and replay requirements](Checks.md) · [Inventory](SHA256SUMS.txt)
