# R85 · The time hidden by an exchange measurement

Daniel John Murray · Bounded Observer programme · 24 December 2026 · Working research

[Interactive comparison](Demo/index.html) · [Finite spin and time test](Flight/README.md) · [Logarithmic cost proof](Delay/README.md) · [Verification](Checks.md) · [R84](../R84/README.md)

In [R82](../R82/README.md) a spin record could fix a particular exchange law if a rapidity coordinate and other physical assumptions were supplied. [R83](../R83/README.md) and [R84](../R84/README.md) gave ways to make the record. R84's simplest pair interaction then failed when we tried to move from ordinary momentum to relativistic rapidity. After matching at one momentum it predicted **6.64%** where the fitted rapidity curve predicted **10%**.

We tried to repair the failure by letting the interaction contain hidden states. This led to a more general question. If two models agree on everything a spin detector reports, what still distinguishes them?

## Main result

**The cost of imitating the spin curve can be hidden from the spin detector itself.** One can approximate the specified rapidity exchange curve arbitrarily well with two passive contacts. On a fixed interval, driving the error toward zero forces the individual phase slopes of both outgoing waves to grow. The fewest coupled internal levels and the least achievable phase slopes both grow in proportion to the logarithm of inverse error, up to constants. Each additional decimal place costs the same order of resources in the asymptotic bounds. The result even holds for root mean square error in **probability** without identifying the phase.

The [cost study](Delay/README.md) proves both directions and proposes a two-trial statistic for measuring squared error. Its lower-bound constants are too conservative to give a practical timing threshold at ordinary precision. The [finite test](Flight/README.md) asks a different, more specific question by fixing the full reference amplitude.

## The test to try first

Send in two opposite spins. Measure one transverse component of each outgoing spin and multiply the signs. On other runs time the entire outgoing packet against an independently calibrated reference. Combine half the absolute average spin product with the measured time shift, scaled as in [Flight](Flight/README.md).

| Prediction for the same dimensionless score $Z$ | Range |
|---|---:|
| Two nonnegative point contacts at the calibrated origin | $Z\le0$ |
| The specified bare SU(2) matrix on the selected incoming band | $Z>0.39$ |
| One illustrative packet in the second model, calculated numerically | $Z\approx0.47235$ |

The competing models are both within quantum mechanics. The second is an [existing relativistic scattering example](https://arxiv.org/pdf/math-ph/0105040#page=2). Neither branch is an observation of nature. A reference shift, an extra common scattering phase, a different interaction region or loss of delayed events can change the conclusion. The spin curve by itself cannot select an absolute time standard.

## Reading order and failure tests

| Step | What changed | What survives |
|---|---|---|
| 1 · [Contact](Contact/README.md) | Give the R84 singlet contact arbitrary finite hidden levels, leaving the other reflection fixed | Every interior probability match has the wrong local slope. A finite-range barrier can defeat the local test. |
| 2 · [Interpolation](Interpolation/README.md) | Ask only for perfect readings on a finite grid | Five resonances and a boundary mass can match twelve probabilities. The positive signed coefficients take eleven resonances. |
| 3 · [Rate](Rate/README.md) | Require both R84 rates and decreasing local responses | At least one logarithmic slope reaches 1.21295 while the two target values are 0.86562 and 0.63648. The bound is sharp. |
| 4 · [Rival](Rival/README.md) | Let both channels respond and replace the fixed inverse-square triplet | One internal mode matches both readings and stays within 0.105 percentage points throughout the fitted interval. More modes allow arbitrary accuracy. |
| 5 · [Delay](Delay/README.md) | Fit a continuous band and count the physical resources | Upper and lower logarithmic bounds agree in order. Finite grid fits alone evade the conclusion. |
| 6 · [Flight](Flight/README.md) | Supply an absolute reference and a complete relativistic amplitude | A spin correlation and a packet timing measurement have disjoint predicted score ranges. |

**Two scales are used deliberately.** The first illustration chooses $g=2\log(4)/3$ so both candidate rates start at $4/13$. The full relativistic comparison takes $g=\pi$ from the [R82 crossing convention](../R82/Cross/README.md). The cost theorem permits any fixed positive $g$. The illustrations are different experiments.

## What has to be supplied next?

The strongest remaining objection is that the time reference is external. Moving the phase of both waves changes the score while preserving the exchange probabilities. A next model must generate the reference path, time the outgoing packet and keep the record without assuming the very phase it is trying to identify. It must account for long tails in the readout. It must also explain why a [shared separation](../R84/Cluster/README.md) is available wherever a recorder needs it while separated apparatuses remain independent. The two-channel substitute gives up the interaction used by the R84 recorder. No common relativistic apparatus has been derived.

The present work constrains candidate dynamics given quantum spins, specified kinetic laws, passivity relative to threshold and calibrated readouts. It does not derive these inputs from boundedness, establish a unique theory of nature or report physical experiments.

---

[All R78–R101 studies](../README.md) · [Run the original checks](../CHECKS.md) · [Full research archive](../../Bounded-Observer-R101.zip)

This is a reading copy. The replay archive keeps the original directory structure and checksums.
