# When does the inspection survive error?

**Daniel John Murray · Bounded Observer R540 · Local paper proof**

[Apparatus and exact theorem](Evidence.md) · [Reproduction code](robust.py) · [Exact results](robust.txt)

The previous calculation separates seven and eight by a small margin. This paper asks how far the inspected count distribution can move from its ideal value before a reader can fall to 97.5% accuracy. The answer favors inspecting nine when a complete count is costly.

## 1. What the error measures

Keep the fixed, calibrated, zero-false-answer test and the independence of the inspection list from the prepared evidence. Use a uniformly chosen subset of size $k$. Let $z$ be its count law, $y=\mathrm{Bin}(k,27/128)$ the reference law, and $q$ the probability all thirteen erase. Define total variation by

$$
 D(z,y)=\tfrac12\sum_j |z_j-y_j|=\sum_j\max(z_j-y_j,0).
$$

Single-batch hit probabilities may drift except where stated. The aim is a strict guarantee for all admissible sources. The radii below are the smallest distances at which $q=1/20$ is possible. **Use strictly less than the radius.** The exact fractions are in the [transcript](robust.txt).

| Inspected | Further constraint | Sharp radius, rounded |
|---:|---|---:|
| 8 | None | 0.000399829061 |
| 8 | Mean hit fraction exactly $27/128$ | 0.000429040574 |
| 9 | None | 0.002292853656 |
| 13 | None | 0.004032778474 |

The radius concerns the probability distribution of the observed count. It is neither an error bar on an individual signal nor a tolerance on each histogram bin considered separately.

## 2. One score per inspection

With $J$ hits among the selected batches, record entry $J$ in one of the following lists, starting at zero, divided by its denominator.

| $k$ | Integer entries | Denominator |
|---:|---|---:|
| 8 | 161, 70, 135, 70, 161, 0, 315, 0, 273 | 315 |
| 9 | 210, 0, 105, 30, 105, 12, 138, 0, 112, 210 | 210 |
| 13 | 1 followed by thirteen zeros | 1 |

Each score $g$ lies in $[0,1]$. With $H$ defined in the [count reduction](Evidence.md), the following fourteen inequalities per score can be checked by integer arithmetic,

```math
 \sum_j H_{jt}g_j\ge a+c\,\mathbf1_{\{t=0\}},\qquad t=0,\ldots,13.
```

Use $(a,c)=(1/3,8/45)$ for eight, $(4/13,9/13)$ for nine and $(0,1)$ for thirteen. Average over $t$ and use the one-sided score bound to get

$$
 a+cq\le \mathbb E_z g \le \mathbb E_y g + D(z,y).
$$

Thus even a single expected score below $a+c/20$ suffices. At eight the cutoff is $77/225$ and the reference score is about $0.3418223932$. At nine the cutoff is $89/260$ and the reference score is about $0.3400148387$. The difference between cutoff and reference is the stated radius.

If the mean total number of hits is fixed at $13p$, use the additional row term $bt$ with $(a,b,c)=(94/117,-44/819,23/117)$ and scores $(504,299,370,211,328,0,504,0,208)/504$. The cutoff becomes $a+13pb+c/20$. This condition can follow from independently established single-batch states. It cannot be silently added when an observed rate is only approximate.

**Sharpness.** For eight use total-count support $`\{0,1,2,3,4,6,7,12\}`$, including in the fixed-mean case. For nine use $`\{0,1,2,3,4,6,7,10\}`$. Each node saturates its row bound. Set $w_0=1/20$, normalize, impose the mean only when required, and match $`(Hw)_j=y_j`$ wherever $`0<g_j<1`$. The [exact linear solves](robust.py) return nonnegative weights and verify that positive changes occur only at score one, negative changes only at score zero. For thirteen transfer the required probability from one hit to zero. Both inequalities are then equalities. The restricted product construction of the first paper realizes all four examples as physical states in the model. With unchanged single-batch states use the fixed-mean example. No floating point optimizer is needed to verify these certificates.

## 3. A finite collection of inspections

A statement about an expected score requires a sampling design. Here is one conservative procedure. Fix the number $m$ of groups of thirteen before data collection. In each group the complete latent hit pattern must be independent of that group's fresh uniform inspection choice, conditional on the past. It suffices to have a joint counterfactual law for all the local tests unaffected by which ones are read. An ordinary realization fixes a whole array of patterns first, then samples positions independently in each group. The patterns may repeat or share causes across groups.

Let $\bar g$ be the observed mean score. For the three unrestricted-mean tests, with probability at least $1-\alpha$, the **actual fraction** $f_0$ of wholly empty groups in this array obeys

$$
 a+cf_0\le \bar g+\sqrt{\frac{\log(1/\alpha)}{2m}}.
$$

Indeed, conditional on each pattern and the past, the mean score $\mu_i$ satisfies the row bound. For $\lambda>0$, the conditional exponential moment of $\lambda(\mu_i-g_i)$ is at most $\exp(\lambda^2/8)$ by the bounded-variable Hoeffding lemma. Iteration, Markov's inequality and optimization give the displayed result. For background see [Howard, Ramdas, McAuliffe and Sekhon](https://arxiv.org/abs/1808.03204). Only the audit choices need the specified randomness for this fixed-array inference.

At $\alpha=0.05$, these are sufficient sizes to put that margin below the gap if the observed mean equals its reference. They are conservative and do not guarantee that the observed mean will equal its reference.

| Inspected per group | Required by this margin calculation |
|---:|---:|
| 8 | 9,369,670 |
| 9 | 284,919 |
| 13 | 92,101 |

For thirteen, once every position is counted, $f_0$ is directly observed and needs no sampling margin for that array. The last row is only a comparison under the same generic bound. If all thirteen can be tested, record whether *any* hit occurred. A single bit suffices for this check. The sign verdict itself has three states including “undecided”. If the budget permits nine, that choice has about 5.73 times the tolerance of eight under the stated error model.

The bound controls the expected accuracy of the full rule on a uniformly chosen group of this collection, averaging the fair fallback guess. It does not certify an arbitrary future group, the realized outcomes of guesses or a stable law of nature. A measured upper bound $e$ on the probability of a wrong first conclusive result costs another $e$ in guaranteed accuracy. A score below cutoff cannot rule out false signs by itself.

## 4. Where the independence assumption moved

Suppose one can bound the total variation between the joint law of the pattern and list and the product of the pattern law with a uniform list by $\eta$. Taking the observed count cannot enlarge this distance. Add $\eta$ to the measured count discrepancy in the population bound, or to an upper bound on the expected score. An unconditional bound alone does not supply the conditional assumptions for the sequential confidence calculation.

When the list and evidence share an unconstrained history, the [explicit counterexample](Evidence.md) passes the entire inspected product check. A reliable experiment must therefore explain how the choice was made and what could influence it. This still leaves a physical question about the source of audit choices within a closed finite system.
