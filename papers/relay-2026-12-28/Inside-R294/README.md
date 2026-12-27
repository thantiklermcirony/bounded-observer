# R294 · Where is the clock halfway through a tick?

Daniel John Murray · Bounded Observer · 27 December 2026 UTC · Local research edition

[Interactive experiment](index.html) · [Test plan](Trial.md) · [Reproduce](Checks.md) · [Selected Lean statements](Record.lean)

A four-position clock advances by one position every tick. Look halfway through the tick on a separate run. How often must it appear **opposite its start**?

**At least 7.32233%** for perfect advancement at spectral width times tick duration below 7πℏ/2. The probability averages over all starting positions and uniformly mixed internal states. This requires one fixed, isolated finite quantum clock. All couplings are allowed. Only the observed order defines which position is opposite.

## What changed

R293 asked how much energy range an exact clock needs if the generator has no direct coupling between opposite positions. R294 allows that coupling and asks what an observer can infer from the positions alone, given a width bound.

1. [The exact threshold](Half.md) gives the least halfway probability for any specified four-position tick. At the threshold an eight-state clock reaches zero. Hidden levels pair within each lap phase. An odd one left over costs probability even at unlimited width.
2. [The whole curve](Bands.md) covers even clocks with four or more positions. Below a narrower width, one parameter controls the entire opposite-position probability curve. It also controls the strength of direct opposite coupling. A weak shortcut still incurs the energy threshold.
3. [Imperfect ticks](Error.md) derives conservative error bounds using only average advancement, the clock size and the width bound. They weaken near the threshold and can become vacuous.
4. [Two inspection times](Trial.md) turn the result into a proposed test. Under a width bound of 2π in tick units, randomize between full and half ticks. With the specified ideal preparation, one or fewer flags in 10,000 trials reject the combined assumptions at the 1% level. A separate rule allows limited timing and reporting errors.

The result concerns a finite dynamical model. Passing this test would establish neither its uniqueness nor a spacetime geometry. The strongest open dependency is how an observer can verify the sampling of hidden internal states and bound the energy range without presupposing the complete apparatus. No experiment or external review is claimed.
