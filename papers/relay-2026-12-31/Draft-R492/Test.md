# A finite test for a four-site clock

[Guide](README.md) · [Derivation](Sharp.md) · [Explore the ceiling](Return.html) · [Calculator](tailtest.py) · [Output](tailtest.txt)

With at most two occupied energies in an independent pure reference and a mean return-test failure probability at most one in ten thousand, the chance of choosing the right end is **below 57.655 percent**. Assume the exact four-site signal, equal prior probabilities, additive conservation, stationary initialization of the other systems and an invariant readout as in [the model](Robust.md). The ceiling holds for unequal reference weights too.

The entries are strict upper limits on **contrast**, the absolute difference of two conditional yes probabilities. Convert a contrast limit $c$ to an accuracy limit by $(1+c)/2$. A dash means this calculation gives no improvement on one.

| Maximum mean loss | Two energies | Three | Four | Six |
|---:|---:|---:|---:|---:|
| 0.01 | 0.8149 | — | — | — |
| 0.0001 | 0.1531 | 0.2777 | 0.4045 | 0.7090 |
| 0.000001 | 0.0322 | 0.0685 | 0.1044 | 0.1853 |
| 0.00000001 | 0.0070 | 0.0178 | 0.0287 | 0.0523 |

## Reproducible arithmetic

Let $e$ bound the mean loss. Either band loss is at most $d=2e$. To exclude a proposed contrast $c>e$ set $\beta=((c-e)/2)^2$ and iterate
$$
 H_0=0,\qquad H_{j+1}=2H_j+\frac{d(1+H_j)+2\sqrt{dH_j}}{\beta}.
$$
If either successful residual had squared mass at least $\beta$ on one side of its original coordinate, the tail bound in [section 3](Sharp.md) would force $H_m\ge1$ for a reference occupying at most $m$ energies. The recurrence increases with the previous upper estimate and the loss, and decreases with the proposed mass. Once a bound reaches one it cannot decrease. So $H_m<1$ forces both masses below $\beta$ and $D<2\sqrt\beta+e=c$.

The calculator uses floating arithmetic to suggest candidates. It checks each nontrivial table entry again with rational arithmetic, rounding every root upward on a grid with step $10^{-30}$ and each updated bound upward with step $10^{-24}$. A candidate passes only if the final upper bound is strictly below one. The interactive page uses floating arithmetic and does not issue certificates.

## A protocol that could refute the joint model

1. Randomize the two labels independently with equal probability. Freeze the device and decoding rule before verification. Prepare the same independent pure reference on each trial. Record all outcomes, including failed returns.
2. Audit the occupied spectrum, all ancillary states and any outside phase source. Check the initial reference projection in a separately calibrated measurement on the returned system. Its own reference must be unavailable to the reader before the answer has been recorded.
3. Bound the mean failure probability from above and the accuracy from below. With independent identical trials, $n$ observations of each rate and overall error budget $\alpha$, a conservative simultaneous choice is to add and subtract respectively $\sqrt{\log(2/\alpha)/(2n)}$ by the one-sided Hoeffding inequality and a union bound. The two bits within a trial need not be independent. For rare failures, exact binomial limits can use the data more efficiently. Include calibration uncertainty separately.
4. A lower accuracy limit exceeding the ceiling at the upper failure limit challenges the joint assumptions. It cannot by itself distinguish unaccounted coherence, imperfect preparation, a misidentified spectrum, nonconservation and measurement error.

This is a proposed comparison with no hardware data. Exact additive relations for irrational energies need not persist under experimental detuning. The finite table makes no allowance for that change. With a bounded energy span and a justified bound on conservation error, use the [general estimate](Robust.md), which can be inconclusive.

## Place in the literature

[Marvian and Spekkens](https://arxiv.org/abs/1812.08766) study asymmetry broadcasting and a tradeoff for a pure reference. [Lai and Zhang](https://arxiv.org/pdf/2612.29838#page=19) give uniform suppression of certain output coherences for a fixed finite catalyst dimension as the returned marginal approaches the initial one. Their error is trace distance and their result allows mixed catalysts. Counting occupied energies of a pure reference and testing its return projection are different restrictions. This study concerns complete measurement tables for finite ensembles and the sharp powers for this particular clock. It makes no priority claim.
