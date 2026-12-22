[All studies](../../ORDER.md) · [Original source](../../collection/Forest/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What can one observer know?

**Bounded Observer · Chapter 37 · 22 December 2026 · Ongoing research**

[Explore the results](../../collection/Forest/index.html) · [The main proof](Domain.md) · [Wider bands](Bands.md) · [DESI comparison](Survey.md) · [Reproduce](Checks.md) · [Previous chapter](../Flow/README.md)

Two global patterns can disagree by almost half on a particular spatial mode and still give exactly the same odds for every record that can reach one observer. This chapter constructs such a pair in the project's round-space model.

Imagine trying to learn the longest patterns of an ocean from a patch of water. You can compare the motion at pairs of places inside the patch. You cannot measure the correlation of two places farther apart than the patch allows. The important step here is showing that one can change those distant correlations by enough to matter, keep all the nearby ones exactly fixed, satisfy the same linear initial constraints and still have positive power at every allowed frequency.

### Three results to keep separate

| Question | Finding | Status |
|---|---|---|
| Can the entire accessible record uniquely identify the global input? | [Two different positive spectra give the same local Gaussian law.](Domain.md) | Conditional mathematical counterexample |
| Could that affect our proposed three readings? | [One constructed input reproduces nine numerical summaries of the alternative, including wider bands.](Bands.md) | Numerical match inside an exact family of indistinguishable inputs |
| Do the original histories look the same to a real survey? | [The principal DESI comparison favors Early. Distance cuts and the flux model weaken or reverse the ranking.](Survey.md) | Exploratory comparison with observations |

**The new input is a third construction.** It keeps the early dynamics and changes the global initial statistics. Its local law agrees with Early. Its selected global summaries mimic Cos4. That does not make Early and Cos4 equivalent.

## What changed since chapter 36?

Chapter 36 found a statistic that cancels a common power normalization and a constant slope. If someone could supply all three matter powers with bounded total error, that discrimination proof still works. The unproved step was whether those exact global powers can be read out from inside the system.

For the [specified expansion](../Departure/Evolution.md), the greatest angular separation of initial points that can feed one observer's lifetime of records is at most 0.091 radians, even with unlimited future time under this expansion. The covariance change constructed here starts no closer than 0.628 radians. Centered Gaussian inputs convert this open interval of equality into equality of restricted laws. Common causal evolution preserves it. The result would fail in this exact form with a strict finite spectral cutoff. It also needs a supply of intricately correlated initial modes. We have not derived a process that produces them.

In the middle band, the constructed power relative to Early has an ordinary average of 0.99997 and a geometric average of 0.51127. The [resolution paper](Resolution.md) explains the effect, tests positive oscillating inputs in the microwave and absorption calculations, and derives an independent smoothness condition that can exclude it for ideal arithmetic readings.

## What is the next physical question?

[Testing independent local preparation](Preparation.md) gives a sharp obstruction. Extrapolating the same expansion backwards, the required radius for independent local sources is over 25,000 times the maximum available. That recipe fails even for Early. This is a conditional horizon problem. It motivates deriving the input law or the earlier expansion.

**Can the machinery that prepares a record also limit how sharply its power can vary between neighboring modes?** Proving such a restriction from a causal preparation, finite gain and measured response could turn an ambiguous global statistic into a reliable inference. In parallel, an observable should be specified as an actual operation on the accessible region. A covariance at a separation inside that region is an example. Estimating it from one finite sample still costs precision.

A viable preparation must explain the long-distance correlation inside our observable region while limiting the assumptions about correlations outside it. Excluding a single example would not prove uniqueness.

## Evidence and limits

[46 Lean statements](Checks.md) cover implications for records, finite measurement maps, paired powers and optimal comparisons with nuisance terms. The harmonic construction, positivity estimates, smoothness argument and physical application have written proofs and numerical checks. They are not all formalized in Lean. The input geometry, expansion, Gaussian model and local evolution remain assumptions. Nothing here selects the complete physical dynamics, particle content or a mechanism for life and subjective experience. This edition is a research package for review, with no claim of experimental confirmation or priority.

The DESI comparison uses [DESI Collaboration, Data Release 1](https://arxiv.org/abs/2503.14745) and the [Year 1 Lyman-alpha analysis](https://arxiv.org/abs/2404.03001). [Official acknowledgement](../../collection/Forest/DESI-NOTICE.txt) · [Data and license](https://data.desi.lbl.gov/doc/acknowledgments/) · [Evidence map](Checks.md)
