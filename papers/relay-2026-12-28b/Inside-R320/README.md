# Same clocks, different answer

**Daniel John Murray · The Bounded Observer · R320 · 28 December 2026 · Research for review**

[Try the experiment](index.html) · [Theorem](Pattern.md) · [Finite readout](Timed.md) · [Lean proof](Slice.lean) · [Reproduce](Checks.md)

An observer in a model world measures a field with a detector that can see only one combination of its four channels. Sixteen layers carry clocks of rate 2 and sixteen carry clocks of rate $2/3$. The observer tries two arrangements of the same layers. Everything else about the instrument stays fixed.

| Order of the layers | Static shortfall | Reading by time 36 |
| --- | ---: | ---: |
| Alternate fast and slow | 0 exactly | 0.0000000045 |
| Use the paired pattern | 0.0452522283 | 0.0452609401 |

The two numbers in each row are estimates of the same quantity. Apply a unit force separately in two field orientations and add the shortfalls in the measured responses relative to direct sampling. Each reference reading is one. The static comparison uses [exact fractions](exact.txt). The timed comparison uses the [six field equations](timed.py), starting with zero field. Time is in lattice units per trial. Preparation, communication and reset are separate tasks.

## What the choice of experiment buys us

A known way of constructing complementary sign sequences lets us arrange the layers so that nearby shifts are distinguishable. In this model their reciprocal rates can then separate every sample that contributed to a local reading. We can prove that the arranged test reveals a discrepancy in **every detector direction**, including mixtures chosen after the arrangement is known.

For positive matrix sampling with common first moments on the two offset grids, the summed static shortfall on this pattern is at least $b^2/(\pi R)^2$, where $b$ is the contrast in reciprocal rates and $R$ the sampling radius. With $b=1/2$ and $R=2$, the lower bound is about 0.006333, independent of how many channels there are. A ramp and a timed average give a deterministic error of at most 0.000733. The comparison assumes that the same detector can be used for both field types. The alternating pattern's zero is specific to the example.

[The spatial proof](Pattern.md) gives the construction, a bound for mismatched first moments, and a trade-off with [the earlier vacuum calculation](Vacuum319.md). The [readout proof](Timed.md) includes the energy, time and precision assumptions. Its alternating transverse drive probes the lattice scale.

## Three ways to try to defeat the conclusion

* [Keep the profile smooth](Contrast.md). At finite clock contrast a carefully chosen detector really can remain accurate through many powers of wave number. The reciprocal rate profile determines whether some direction is exactly blind. A result for one smooth profile does not establish a common law.
* [Listen only briefly](Signal.md). A second, shorter pulse test can detect that evolution on the visible coordinates alone is incomplete. A rival with random displacement imitates the mean extremely well. The calculation identifies an additional variance test under calibrated conditions.
* [Make the hidden fields expensive to excite](Gap.md). A particular transverse mass term restores a second-order propagation error and changes the vacuum response. In this example the logarithmic term counts just the remaining light field. No general mechanism of mass generation is claimed.

## What this contributes to the larger question

R319 showed how well a selected observation could conceal a disagreement. Here the same field dynamics admit a finite-strength procedure for exposing one. The result rules out universal agreement with the direct reference for a specified class of positive samplers. The choice of experiment is part of what can be learned from the system.

The [20 Lean statements](Slice-log.txt) prove the qualitative algebraic separation for arbitrary disjoint real labels, subject to the response and calibration hypotheses. They include the reduction from independent rate columns to the one-layer theorem. The quantitative constants, choice of spatial pattern, wave arguments, vacuum and gap calculations remain paper proofs. The examples are simulations. This work supplies a cubic array, free fields, clocks, a source and readout. It leaves their physical origin and implementation open. No actual measurement of nature is reported.
