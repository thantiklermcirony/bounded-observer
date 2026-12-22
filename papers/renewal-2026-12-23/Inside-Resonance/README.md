# When good clocks mislead together

**Daniel John Murray · Bounded Observer · 23 December 2026 · R32 · Working paper**

[Eight-page paper](Inside-resonance.pdf) · [Try it](index.html) · [Formal proofs and replay](Checks.md) · [Exact calculations](compare.txt) · [Published starting point](https://github.com/thantiklermcirony/bounded-observer/tree/f37e6b11d740dbf4be793412d338a82ace1d63e8/papers/memory-2026-12-23/Inside-Absorption)

## What the external review got right

A separate AI reading of R22 suggested that its sampling bound returns to the original hyperbolic composition formula. It does. If two filters multiply positive weights on the same hidden labels, the sharp envelopes combine by at most (u + v)/(1 + uv). They reach that value with shared extrema. The actual change also depends on the starting mixture. Two aligned 80% filters can give a 97.56 percentage point difference from a starting probability of 1/82. From 1/10 they give 89.86 points.

This is an application of the established relationship between Hilbert projective distance and total variation. [Cohen and Fausti](https://arxiv.org/abs/2309.02413) give the sharp probability bound. There is no spatial geometry in this argument.

## What happens when the clocks share a quantum state?

Three separately unbiased two-position clocks have rates 1, 1 and 2. Two excitation patterns, 110 and 001, have equal energy. Prepare their sum or difference and let a separate isolated bit record which. Measure once per copy. All eight patterns of hand readings occur equally often.

| Hands observed | Fraction with bit 1 |
|---|---:|
| All plus | 100% |
| All minus | 0% |
| Any fixed readings of only two hands | 50% |
| Any pattern after removing the coherence between 110 and 001 | 50% |

The effect is stationary. The two joint readings cannot be separated by one common time translation. The bit never moved. The comparison mixed different clock settings. The paper states an exact test in terms of the two endpoints projected to each energy. The zero-bias sign case is related to [strong cospectrality](https://arxiv.org/abs/1709.07975).

## What a laboratory could count

Use every trial. Count a match if the bit is 1 with an even number of minus signs or 0 with an odd number. At perfect visibility, 20 matches in 20 independent trials have probability 1 in 1,048,576 under the specified dephased control. With the ideal coherent preparation all 20 are guaranteed. At a known 80% visibility the optimal equal-prior decision threshold changes to 15 of 20. [The calculation](decision.txt) includes the false alarm and detection probabilities. Page 8 proves that a collective quantum measurement cannot beat the simple readout for these two specified hypotheses.

## What the review could not see

The preceding study asks how well a second observer can inherit an undisturbed clock state. Here the same integer relation that prevents maximum accuracy for binary clocks enables a perfect false change in a specified set of comparison tests. Counting the affected pairs recovers the entire loss of guessing probability and information. Two independent counts agreed on 340 rate lists.

The rates 7, 6, 4 reach the preserving ceiling for eight ticks. A broader test using 7 + 7 = 6 + 4 + 4 can still produce a false change. The exact criterion depends on which hands and preparations are available.

These are conditional results in finite quantum mechanics. They do not settle gravity, the origin of the clocks or the physical selection of one universal dynamics. No apparatus was run. Read pages 3–6 for the mathematical claims and [the proof guide](Checks.md) for the boundary of the Lean verification.
