# R90 · Can an observer tell that a record has been lost?

Daniel John Murray · Bounded Observer programme · 24 December 2026 · Working research

**[Try the ninth reading](Demo/index.html)** · [Research paper](Recovery/README.md) · [Limits of precision](Blind/README.md) · [Physical apparatus](Inside/README.md) · [Reproduce](Checks.md) · [R89](../R89/README.md)

Two clocks pass every check you have made. One can still be decoded perfectly. In the other, two opposite phase states have become identical. Is there one more reading that can settle which clock you have?

For the 17-level clock studied here, **nine exact probabilities can certify complete quantum recovery**. With only eight including launch, a hidden copy of a record can destroy a phase distinction completely while every tested reading remains exact. The same calculation identifies a severe limitation. Even a complete scan of the dial can miss that loss if its absolute probability resolution is one part per billion.

## The short path through the result

1. The [R89 speed theorem](../R89/Clock/README.md) gives one way to obtain the clock. With a fixed finite Hamiltonian and no shorter transition through the layers, perfect arrival at the least energy range times duration forces binomial energy weights.
2. The [recovery theorem](Recovery/README.md) asks what is recoverable after an unknown physical operation. Assume a known family of preparations, perfectly distinguishable output energy labels and a fixed binary detector. Check the probability of returning to the launch state at launch and eight chosen phases. Exact agreement forces the quantum error correction condition on the whole 17-dimensional space. The theorem applies before the final measurement. Nine individual trials cannot establish exact probabilities.
3. The [counterexample](Blind/README.md) puts a number on what those weights hide. One can lose the sign between the lowest and highest energies while altering the return probability by at most $4^{-15}$. Among channels losing that sign with perfect launch, this is the smallest possible worst error on the full circle. The [approximate theorem](Robust/README.md) derives recovery bounds and examples establishing the sharp error powers.
4. Put the [time reference inside the device](Orbit/README.md). A reference prepared independently with finite energy support cannot pass the exact recovery requirement. At fixed joint energy a complementary 17-level reference can pass. Neither local state then carries the time setting. The pair carries it in the relative phases. We show how a [finite model](Inside/README.md) can prepare such states and retain two copies of a classical answer.

The link is physical. A clock optimized to finish perfectly has very little weight at its energy extremes. That makes a particular memory failure hard to detect by watching the clock. If the observer can prepare other states or retain another record, a different measurement may expose it.

## Which problem is being solved?

All the numerical results below use the 16-stage, 17-level clock. They charge different resources and answer different questions.

| Task | Main conclusion | Conditions |
|---|---|---|
| [Recognize return at every phase](Precision/README.md) | Exactly 6,069 independent unit-gap two-level factors suffice and are necessary within that preparation class. A 240-step coherent ladder also suffices. | Independent reference, perfect launch reading, absolute error at most 0.001. The exact minimum unrestricted span is open. |
| [Recover the entire state on success](Orbit/README.md) | Best independent reference with $L$ energies succeeds with probability $\max(0,1-16/L)$. A joint preparation can achieve certainty. | Uniform guarantee for arbitrary input states including external entanglement. |
| [Reproduce two selected histograms](Reference/README.md) | Three independent reference energies at 0, 3 and 6 beat the ideal count-only benchmark. No two independent energies do. | Relative phase probes 0 and $2\arctan(1/8)$, gain four, conditional total variation 0.001. |
| [Hold both local states fixed](Shared/README.md) | A two-energy reference at gap five can improve from 15.60% to 30.92% guaranteed acceptance when the joint preparation changes. | Same two-setting task. The clock and reference correlations change. |
| [Separate two settings using a single event](Contrast/README.md) | The optimal contrast has a sharp finite-reference cost proportional to $1/L^2$. | A binary event alone requires less than matching conditional histograms. The calibration arm matters. |
| [Fit every outward histogram after counting](Interval/README.md) | The optimal rule keeps a count or raises it by one on accepted runs. Relative to exact reporting, tolerance 0.001 raises worst-case acceptance by about 7.52%. | Computer-assisted optimization over all randomized one-count channels. |
| [Fit the same histograms before counting](Coherent/README.md) | An explicit filter increases guaranteed reporting by over **952 times** relative to the count-only optimum. A second works both ways at over 3.72 times. | The first uses the outward promise. Its worst rate is still only one success per 4,194,304 trials in expectation. Both are lower bounds for coherent access. |

The last two rows revisit the [rare-event issue](../R89/Lens/Robust.md). At zero error and fixed endpoints the two classes have the same achievable reporting rates. A small allowance in the total histogram can radically change the comparison because rare events matter. The outward device fails badly when simply reused on a returning clock. [The fixed-energy encoding](Orbit/README.md) permits either device in the same joint space.

## What remains unproved

We assumed finite quantum mechanics, stable energy labels in the recovery theorem, specific relative preparations and control of allowed measurements. The joint encoding does not manufacture time from an unchanged energy eigenstate. The apparatus uses a specified interaction and a launch condition. The speed theorem leaves the actual work dynamics arbitrary. These results are conditional mathematical statements and test designs. No new measurements of nature, human experience or universal selection of a Hamiltonian follow from them.

The next direct challenge is to certify useful recovery with realistic label errors and finite samples while charging for the physical preparation of the test states. The worst hidden failure here sits exactly where the chosen clock puts the least weight. A second probe family could make that failure visible. A complete account should derive the cost of this extra access within the same apparatus. The universal dynamics, selection of matter, gravity and an account of life and subjective experience remain open.

[Proof coverage, checks and limitations](Checks.md) · [Pinned predecessor](../R89/README.md) · [Earlier philosophical scope](../R87/What-remains.md)

---

[All R78–R101 studies](../README.md) · [Run the original checks](../CHECKS.md) · [Full research archive](../../Bounded-Observer-R101.zip)

This is a reading copy. The replay archive keeps the original directory structure and checksums.
