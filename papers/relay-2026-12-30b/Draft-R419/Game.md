# What does the device know about who is asking?

**Daniel John Murray · The Bounded Observer · R419 · 30 December 2026 · Proposed test and written proof**

[Guide](README.md) · [One classical bit](Bit.md) · [One qubit](Qubit.md) · [Checks](game.py) · [Results](game.txt) · [Lean](Game.lean)

Imagine three paths. A visitor chooses two and builds a switch that exchanges them. Send in one path and it moves. Send in an equal sum or difference and it comes back, up to a sign. **Any pair can pass this test perfectly. How well can one device pass for all three visitors?**

## Instructions for a trial

1. Draw an unordered pair $ij$ uniformly from $12,23,13$. Use three orthonormal states $e_i$.
2. Given that pair, prepare $e_i$ or $e_j$ with probability $1/6$ each, or $(e_i+e_j)/\sqrt2$ or $(e_i-e_j)/\sqrt2$ with probability $1/3$ each. Across the whole experiment the nine distinct states have equal probability.
3. Send the state to the device. The visitor may also send a designated record of the pair, made before choosing the state within the pair. No other information reaches the device. The record and input state are a product conditional on their labels.
4. Use the projector onto the original state to check return. A single path wins on **no return**. A sum or difference wins on **return**. Count every trial. Extra output dimensions are orthogonal to the specified paths.

These are trusted preparations and tests. The device can implement any quantum channel, including noisy evolution with an environment. It has no advance correlations with the random choices or entanglement with the sender. Classical shared randomness independent of those choices leaves the optima unchanged by averaging. The time, if used, is fixed. There is no input-dependent field as in [the inverse problem](Main.md).

| Record about the pair | Highest mean win rate |
|---|---:|
| None | $2/3$ |
| [One classical bit](Bit.md) | $(13+2\sqrt2)/18\approx0.879357$ |
| [One qubit processed jointly with the input](Qubit.md) | $(4+\sqrt3)/6\approx0.955342$ |
| One of three perfectly distinguishable messages | $1$ |

The table concerns a single use. A perfect device must send path $i$ to the other endpoint. Indeed, certain return on both signs keeps each output in its ray. Linearity of a dilation confines either single-path output to their span. Certain nonreturn forces the swap. Two different pairs share one endpoint. Feed in that endpoint and the output identifies which of the two records was supplied with certainty. Their supports must be orthogonal. Three pairwise orthogonal record supports require dimension at least three. Three classical labels and three swaps suffice.

## A sharp bound without a record

Write a channel as an isometry into output plus environment, with environmental vector $v_{ji}$ multiplying output path $j$ on input $i$. This is equivalently the vector of corresponding [Kraus entries](https://arxiv.org/pdf/1407.0761#page=14). Define $a_i=v_{ii}$, $`A_i=\|a_i\|^2`$, and write $B_{ij}^\pm$ for the two sign returns. Let $\ell$ be the sum over the three basis inputs of the probabilities of leaving the specified output space. Normalization gives

```math
 \sum_i A_i+\sum_{i\ne j}\|v_{ji}\|^2+\ell=3 .
```

For a pair put $c=v_{ij},d=v_{ji}$. Each sign return is the squared norm of $(a_i+a_j\pm(c+d))/2$. Adding cancels the cross term. Hence

```math
 B_{ij}^++B_{ij}^-=A_i+A_j+\|c\|^2+\|d\|^2
 -\tfrac12(\|a_i-a_j\|^2+\|c-d\|^2).
```

Each diagonal term occurs twice. With $`9s=3-\sum_i A_i+\sum_{i<j}(B_{ij}^++B_{ij}^-)`$ we get the exact deficit

```math
 6-9s=\ell+\tfrac12\sum_{i<j}
 \left(\|a_i-a_j\|^2+\|v_{ij}-v_{ji}\|^2\right)\ge0.
```

Identity attains $s=2/3$. Equality describes a whole family. There is no leakage, the three diagonal vectors agree, and the two transfer vectors on each pair agree. [Lean checks](Game-log.txt) cover the pair identities, deficit, normalized vector bound, attainment, a loss bound and one tail value. The channel realization and experimental interpretation are written steps.

**A discarded weighting.** An early calculation used weight 3 for each single and 2 for each sign, divided by 21. The proposed bound $4/7$ was an arithmetic error. The three Kraus matrices $(|i\rangle\langle j|+|j\rangle\langle i|)/\sqrt2$, one per unordered pair, satisfy completeness. They give zero returns on singles and one half on signs. Their weighted score is $5/7$, and their uniform score is $2/3$. The [checks](game.py) keep this case.

## Two prospective experiments

Precommit to one protocol, sample size, threshold and error allowance. The following are alternatives. Draw fresh settings each time. Under the null, even a device selected using past results has conditional win probability at most the relevant ceiling if the complete current input still meets the corresponding contract. This permits the binomial upper tail by coupling successes to fresh uniform random numbers. Undeclared side information and postselection invalidate the calculation.

* **Is any pair information reaching the device?** With no record, 12 wins in 12 trials have probability at most 0.007708. A more forgiving design uses at least 43 wins in 50 trials. Its null probability is below 0.00419 even allowing an independently certified additive increase of 0.02 in the conditional ceiling. Under independent 95% success it has power above 99.68%.
* **Is one classical bit enough?** With at most one classical bit about the pair, the chance of at least 278 wins in 300 trials is below 0.00520. The ideal joint qubit design reaches that threshold with probability above 99.10% under independent repetition. This second calculation includes no apparatus allowance. Recompute the tail using a justified enlarged ceiling before applying it in a laboratory.

A violation challenges the combined assumptions about preparations, permitted messages, shared dynamics and readout. Side channels, setting-dependent timing and imperfect calibration all matter. Test the identity, the labelled swaps and the noisy control first, separately from the counted trials. Swapping or hiding the message is a direct control. These numbers are predictions within quantum theory. No trials were performed. An excess score alone cannot identify a new law of nature.
