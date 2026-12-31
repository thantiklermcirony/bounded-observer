# A detector whose forbidden outcome stays dark at every time

**Daniel John Murray · Bounded Observer · R460 · Finite construction for review**

[Theory](Main.md) · [Rank calculation](rank.py) · [Exact counts](rank.txt) · [Pointer calculation](clock.py) · [Checks](clock.txt)

The aim is to distinguish one pair of sources from [R459](../Draft-R459/Heat.md) without resolving a hidden energy or sweeping the temperature. The device requires multiple physical carriers and engineered interactions. All results are model predictions.

## 1. A question a single probe cannot answer

At the common first setting the two active spins of strengths 1 and 2 give the same four equal reading probabilities as the three spins of strengths 1, 1 and 1 with ferromagnetic pair energy $J=\log(3)/4$ in the chosen units. The static probe alone cannot distinguish them even after repeated interventions. As interchangeable carriers the sources have different spectra.

| Model | Nonzero launch eigenvalues |
|---|---|
| Two active spins, uniform | $1/4$ four times |
| Three active spins at the matching setting | $1/4$ twice and $1/12$ six times |

Test the wider null of **any** launch of rank at most four against the specified second source. Use $n$ independent, identically encoded copies. Count all modes travelling with a carrier. A mixed spectator can increase rank and a pure dormant spin can escape it. Rank diagnoses the source. A conclusion about active site count needs the separate model promise.

A known optimal one-sided test measures the permutation symmetry type of the copies and signals if its Young diagram has more than four rows. See [O'Donnell and Wright, §6, Proposition 6.1](https://arxiv.org/pdf/1501.05028#page=56). Requiring zero false signals for **all** rank-four-or-less launches means the positive detection effect must kill the span of all fourth-dimensional subspaces raised to the $`n`$th tensor power. These span exactly the sectors with at most four rows, by Schur–Weyl duality. The projector onto the complement thus maximizes detection even against the specified alternative.

The [exact calculation](rank.py) uses the Robinson–Schensted–Knuth correspondence. Simulate a word of independent spectral indices. Its longest strictly decreasing subsequence has the law of the row count. Keep the least possible final letter for each length after negating the indices. Update by binary search and discard a word as soon as length five is reached. For the alternative, the transition counts are integers with weights $(3,3,1,1,1,1,1,1)$ and total denominator $12^n$. Only 163 surviving lists are possible. The letters are calculation devices unavailable to the observer. An independent expansion by horizontal strips and hook lengths agrees through $n=15$.

| Copies | Probability of missing the alternative |
|---:|---:|
| 5 | 0.998891 |
| 18 | 0.448675 |
| 37 | 0.010652 |
| **38** | **0.008327** |
| 47 | 0.000791 |

The count 38 is minimal for miss probability at most 1% within the stated zero-false-signal comparison. With five copies the event is just the full alternating projection and has probability $23/20736$. Using independent groups of five and signalling on the first success needs 4,150 groups, or 20,750 copies, for the same target. This is a cost in copies. The collective detector needs more complicated access.

## 2. Turn the row count into a fixed generator

Label the copies $1,\ldots,38$. Write $S_{ij}$ for the swap of **whole** carriers and use the commuting Jucys–Murphy elements

```math
 J_j=\sum_{i<j}S_{ij}.
```

Their simultaneous eigenvalues on a standard tableau are the contents $c_j=\text{column}-\text{row}$ of the box added at step $j$. See [the Young basis action, §2.3.2](https://arxiv.org/pdf/math/0612090#page=5). The row count exceeds four exactly when at least one content is $-4$. The first box in row five has this value. Conversely a box of this content is at least that far down. If there are at most four rows, every $c_j$ belongs to $-3,\ldots,j-1$.

For each $j=5,\ldots,38$ supply a fresh pointer with levels $0,\ldots,L$ and $L=128$. Put $T_\ell=|\ell\rangle\langle\ell-1|+|\ell-1\rangle\langle\ell|$. With $v_\ell=38-\ell$ for $\ell=1,\ldots,41$, define

```math
 f_\ell(c)=\begin{cases}
 (c-v_\ell)/(-4-v_\ell)&1\le\ell\le41,\\
 1&42\le\ell\le128 .
 \end{cases}
```

Use one additional reference pointer of the same size with all factors one. Start every pointer at zero. In units $\hbar=1$, the fixed interaction is
$$
 H_{\rm int}=\gamma \sum_{\ell=1}^L
 \frac{\sqrt{\ell(L-\ell+1)}}{L}
 \left(T_\ell^{\rm ref}+\sum_{j=5}^{38} f_\ell(J_j)T_\ell^{(j)}\right),\qquad \gamma>0 .
$$
This uses a sum of individual swaps coupled to a pointer, with **no products of swaps** in the generator. Each swap can still be a demanding many-body operation on the constituents of a carrier. Neither a geometric neighbourhood nor a costless implementation is assumed.

For a forbidden content one edge vanishes exactly. The pointer starting at zero can never reach 41. This statement holds at **every time**. For $c=-4$ all factors are one, so the pointer follows the [R455 clock path](../Draft-R455/Clock.md). Its level is binomial with $L$ trials and
$$
 u=\sin^2(\gamma t/L).
$$
For example, restrict a sum of $L$ independent bit flips divided by $L$ to the permutation-symmetric subspace. Its matrix in the weight basis gives the displayed edge amplitudes, and expanding the product evolution gives the binomial probabilities. The reference follows the same law independently. Other contents below $-4$ require no calibration since that sector already contains a $-4$.

Different pointer terms commute across $j$ by commutation of the $J_j$. Conditioning on their simultaneous sectors is valid also for a coherent carrier input, since the interaction is block diagonal and the carriers are traced out. At $`t_*=\pi L/(2\gamma)`$ the pointer decision realizes the ideal row test.

## 3. What happens at an unknown inspection time?

Inspect **once**. If the reference is below 96 report inconclusive. Otherwise signal the larger rank if any other pointer has reached level 41 or above. If none has, retain the smaller model. The absolute frequency scale is unnecessary for interpreting these marks.

For an arbitrary fixed inspection time, or any independent distribution over such times, the rank-four null never signals in the ideal device. In a sector containing $-4$, a wrong decisive answer requires both reference level at least 96 and the designated target level at most 40. With $Z\sim\mathrm{Bin}(128,u)$, split at $u=17/32$.

* At or below the split, $\Pr(Z\ge96)<2.924\times10^{-7}$.
* At or above it, $\Pr(Z\le40)<4.724\times10^{-7}$.

These follow by binomial monotonicity and [integer and rational evaluation](clock.py). Adding the probability of drawing no such sector gives an unconditional wrong-decision probability below **0.008328** under the given alternative. It is a joint probability of being ready and wrong. Conditioning on a rare ready reading at a bad time could give a very large error. At time zero, or a full recurrence, the apparatus always abstains.

For $u\ge7/8$ the probability of abstaining is below 0.00003442. Even charging abstention as failure, either error is below **0.008362** there. Around the first peak the interval is

```math
 \left|t/t_*-1\right|\le(2/\pi)\arccos\sqrt{7/8}.
```

A misprepared joint state at trace distance $\eta$, an integrated generator error $`\delta=\int\|\Delta H(t)\|dt`$ and a final event-probability error at most $\xi$ add at most $\eta+\delta+\xi$ to each bound. Use trace-distance contraction, the unitary Duhamel bound and the triangle inequality. A total allowance of 0.0016 still gives less than 1% failure in this interval. Exact darkness is sensitive to unwanted couplings. Errors accumulating indefinitely need not respect any time-independent guarantee.

## 4. Cost and a sharp pointer-size limit

The reference and 34 detectors use $129^{35}$ joint pointer levels, about 245.39 binary digits of dimension. There are 697 swap–pointer couplings when the pointer matrix for each pair is grouped, plus pointer-only terms. Every pointer is supplied blank, with degenerate free energy. The model charges no reset because it is a single run. A further physical device for reading and reusing it is not included.

The interaction commutes with any common additive free carrier energy $\sum_i H_0^{(i)}$, since every whole swap does. Thus no energy is borrowed from a master timer during the run. This does not create the prepared state or provide the interaction for free. The absolute edge factors for pointer $j$ are at most $j+2$ by $|c_j|\le j-1$ and the formula for $f$. The positive reference path has norm one. Comparison of the absolute quadratic forms gives $`\|H_{\rm int}\|\le800\gamma`$, including the reference. Its initial mean is zero. The first hops land on mutually orthogonal pointer states. Bounding their factors by $(j-1+37)/41$ gives initial variance at most $(58683/107584)\gamma^2$. The common free energy, input preparation and memory quality remain inputs.

**How small could the last pointer be?** Suppose the last detector alone depends on $J_{38}$ via a finite Hermitian pencil $A+c B$ on $D$ levels, with fixed input and fixed readout. It must never signal on a forbidden value at any time, and must sometimes signal at $-4$. Count all degrees of freedom participating in that pencil.

The forbidden last values fill all 41 integers $-3,\ldots,37$. For negative values take a hook with the last box in the first column. For $0\le c\le17$ place the last box at the end of row two in shape $(36-c,c+2)$. For $18\le c\le37$ use row one of $(c+1,37-c)$, dropping an empty second row. Each indicated corner is removable. These sectors have positive weight for a full rank-four launch. Any earlier pointer reading at least 41 is also forbidden under the null, so this is a necessary condition for this local detection rule.

For a transition amplitude to a detection direction, each Taylor coefficient apart from its known scalar factor is a matrix entry of $(A+cB)^k$ in a fixed basis, polynomial of degree at most $k$. For a general positive signal effect, resolve its positive eigenvectors. A zero probability forces zero amplitude to each of them. Resolve mixed initial states likewise. A pair with a nonzero target amplitude must be orthogonal at time zero, so choose both as basis directions. If $D\le41$, the first $D$ polynomials vanish identically because of the 41 distinct zeros. Cayley–Hamilton forces every higher moment to vanish at the target. This contradicts detection. The [Lean theorem](Exchange.lean) proves this matrix lower bound from the finite list of zero moments.

**Exactly 42 levels suffice** for that single detector. Stop the displayed path just after edge 41, replace $L$ by 41 throughout its clock weights and use its endpoint. At the target it transfers perfectly at the corresponding peak. The longer path in the full design buys time tolerance. The size limit is for all-time dark affine pointers. It does not cover arbitrary circuits, nonlinear coupling, a joint detector for several contents or a single calibrated inspection time.

## 5. A physically meaningful failure test

A controlled realization can check for leakage on any launch confined to four known levels, check the predicted target profile on the alternating five-carrier sector, and then compare the two specified unknown launches. A signal above the charged imperfections under the null contradicts the joint model of the preparation, exchange dynamics and readout. It would not by itself isolate a failure of quantum mechanics. Repeatedly inspecting the same pointer also changes the protocol and can change the probabilities.
