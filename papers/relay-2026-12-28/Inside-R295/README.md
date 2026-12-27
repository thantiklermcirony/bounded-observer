# R295 · Four times, one detector

Daniel John Murray · Bounded Observer · 27 December 2026 UTC · Local research edition

[Explore the four systems](index.html) · [Read the test plan](Trial.md) · [Reproduce](Checks.md) · [Selected Lean proofs](Record.lean)

Prepare the same system afresh. Wait one, one and a half, two or three ticks. Ask one question each time. **Did it return to the starting subspace?**

R294 needed uniform sampling of a clock's hidden states. For this question one fixed preparation suffices. It can be pure or mixed. We need neither a known number of levels nor a spatial geometry. We assume one finite, closed quantum system, a common static generator and a reliable initial subspace and detector.

## Three sharp answers

1. [The unavoidable return](Return.md). If the occupied energy range times the tick duration is at most 2πℏ, at least one of the four return probabilities reaches **0.19013%**. If the three integer returns really vanish, the intervening one reaches **1.07233%**. Five energies attain each limit.
2. [The least range for four zeros](Threshold.md). The threshold rises to **2.13861765πℏ** in the same units. The equality case fixes five occupied energies and their weights. A preparation of rank r needs at least 5r dimensions there.
3. [The least weight outside a full turn](Mass.md). If all four return probabilities vanish, at least **5.498318119%** of the prepared weight lies outside every energy interval of width 2πℏ divided by the tick duration. Seven energies attain this different minimum.

## What would count in practice?

In the [specified ideal schedule](Trial.md), at most two returns in 5,000 independent trials reject the narrower model at the 1% level. A separate timing and readout allowance gives a stricter cutoff. Zero observed counts do not establish exact zeros.

These are predictions within finite quantum mechanics. They would constrain a dynamical model and its calibration. Discernible departures from standard quantum physics, a universal law selecting the generator, and physical confirmation of the whole programme remain open. [The evidence map](Checks.md) separates 13 Lean statements from the analytical proofs, algebraic certificates and numerical checks.
