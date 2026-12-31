# How much setting dependence can imitate the whole table?

**R516 · A sharp classical alternative and a three-pair test**

[Six-source table](Draft-R516/Six.md) · [Exact rational certificates and tail search](R516-selection.py) · [Transcript](R516-selection.txt) · [Overview](Where-we-stand-R516.md)

If choosing which records to compare also changes which circumstances are sampled, the conclusion can change qualitatively. Here the cost of that freedom can be computed exactly.

## 1. Define the rival before testing it

The [Lean source](Draft-R516/Inside.lean) checks the scalar and weighted triangle inequalities, the binary implication, the two radius bounds from the stated inequalities, and the score ceiling. The rational constructions, tail calculations and probabilistic interpretation have separate checks below.

The nominal sign table is $H$ from Six. Each context supplies all six source distributions over classical labels and the comparator from the overview. Within a context, it compares independently sampled labels. The mean sign $g_{ij}$ is the match probability. A match always gives plus and a mismatch gives a fair sign. This is the dot product on probability vectors. Repeated preparations may use fresh independent samples. A more general class below permits weighted coordinates.

Let $\mu$ be one reference distribution over contexts, and $\mu_{ij}$ the distribution sampled for pair $i,j$. Measure the allowed selection effect by
$$
\epsilon=\max_{i\le j}\mathrm{TV}(\mu_{ij},\mu),\qquad
\mathrm{TV}(P,Q)=\sup_A |P(A)-Q(A)|.
$$
The reference can be chosen to help the rival. The target is exact agreement $\mathbb E_{\mu_{ij}}g_{ij}=H_{ij}$ on the 21 settings. Contexts must define the same functions of the labels regardless of the requested pair. Unrestricted devices allowed to read the setting and invent an answer are outside this comparison.

**Exact result.** The minimum radius is $1/15$ with at least three classical labels available, and $9/130$ for an ordinary two-label comparator. These are probabilities of selection in the total variation sense. They are neither observed machine error rates nor fractions of equipment that must fail.

## 2. Lower bounds

Write $m_{ij}=\mathbb E_\mu g_{ij}$. Since $0\le g_{ij}\le1$, we have $|m_{ij}-H_{ij}|\le\epsilon$. In any joint assignment, matching labels on pairs 2,4 and 4,5 implies matching labels on 2,5. Average this [partition triangle inequality](https://arxiv.org/pdf/1402.5769#page=2) over a draw of one label per source and then over contexts. It gives
$$
m_{24}+m_{45}-m_{25}\le1,\qquad
H_{24}+H_{45}-H_{25}=8/13+89/130-1/10=6/5.
$$
Thus $3\epsilon\ge1/5$. The same lower bound holds for an associative R514 product. Indeed a finite associative formally real Jordan algebra with positive invariant form is coordinatewise multiplication in an idempotent basis, obtained by simultaneous diagonalization of the commuting self-adjoint multiplication operators. The unit makes the diagonal representation faithful and dimension makes it onto. Weights on coordinate idempotents are positive. Normalized physical coordinates lie in $[0,1]$ by $p-p^2\ge0$ in the canonical order. Apply $xy+yz-xz\le y$ to the three coordinates in each slot and sum with those weights. The inequality follows from $y(1-x)(1-z)+(1-y)xz\ge0$. This covers arbitrary finite dimension. The upper construction below uses only three labels.

For two ordinary labels, whenever 2 and 4 agree, either 1 agrees with 4, or 5 agrees with 2, or 1 and 5 both carry the opposite label. Therefore
$$
m_{24}-m_{14}-m_{15}-m_{25}\le0,\qquad
H_{24}-H_{14}-H_{15}-H_{25}=18/65.
$$
Dividing by four gives the second bound. This extra argument uses genuine binary label assignments.

## 3. The full tables attaining both bounds

Each string in the [certificate](R516-selection.txt) is the list of six deterministic source labels in one context. The integer following it gives its probability numerator, over 130 for binary and 4680 for ternary. The weights were located by linear programming. No numerical optimization is needed to check them.

Use that distribution as $\mu$. For each distinct requested pair let $m$ be its reference probability of matching, and $h$ the desired mean sign. Multiply the matching masses by $h/m$ and all nonmatching masses by $(1-h)/(1-m)$. These factors are defined on every distinct pair in both certificates. Equal-input settings keep the original distribution. The new distribution has match probability $h$ and total variation distance exactly $|h-m|$. [Rational arithmetic](R516-selection.py) checks the probability sums, all 21 targets and both maximum radii, including the strict use of one reference in each construction.

These competitors imitate the **pair table**. They do not reproduce all histories. If the setting is kept fixed for two conditionally independent comparisons of pair 2,3 in one context, the two certificates give 75% sign agreement, while the ideal qubit gives 62.5%. The fixed choice to perform a longer experiment is itself a setting whose consequences must be considered.

## 4. Three pairs suffice for a prospective challenge

Before drawing the setting, prepare one record from each of sources 2, 4 and 5. Choose one pair uniformly, independently of the prepared triple. Route only those records to the same comparator, with no address or other setting-dependent side input. Score a hit for plus on 2,4 or 4,5 and minus on 2,5. Retain all trials. A defensible implementation must specify a result or a conservative failure rule for every attempted trial before collecting data.

The probability of a hit is
$$
\frac12+\frac{m_{24}+m_{45}-m_{25}}6 .
$$
The common-context associative bound is $2/3$. The specified ideal table gives $7/10$. Even when the device changes in response to past trials, these two conditional probability bounds suffice if they hold given the entire past on each trial. The ideal alternative requires a conditional hit probability at least $7/10$ throughout. A claim about a global average alone does not suffice for that power calculation.

| Fixed design | Decision or bound |
|---|---:|
| Scored trials | 2,122 |
| Reject the stated associative null at or above | 1,451 hits |
| Largest null rejection probability | 0.0489900036 |
| Largest miss probability under the specified alternative | 0.0496766720 |

To justify the tails, generate each hit by comparing a fresh uniform variate with its conditional success probability given the previous hits. Those probabilities inherit the bounds by conditioning. Use the same variates with constant cutoffs $2/3$ or $7/10$ for pathwise upper or lower binomial comparisons. This allows dependence on past outcomes. Similar concerns about memory motivated [linear trial scores in Bell tests](https://arxiv.org/abs/quant-ph/0205016). This is a single-comparator test with explicit preparation assumptions. It makes no Bell nonlocality claim.

The [script](R516-selection.py) checks integer binomial tails and searches the smallest fixed sample size with a **nonrandomized one-sided count cutoff** meeting both 5% targets. At each size it keeps the least cutoff respecting the null tail. A stricter cutoff only reduces power. Going from one trial count to the next, this cutoff stays fixed or increases by one. The final tails are independently summed with binomial coefficients.

**What could defeat it?** A setting radius ε per trial raises the null hit ceiling to $2/3+\epsilon/2$ under the same uniform choice and response assumptions. At $1/15$ it reaches the ideal value. The listed cutoff presumes zero such selection. Biased routing, unrecorded losses, pair-specific gates, correlated preparations outside the modeled class or measuring the same stored sample twice can all spoil the interpretation. Randomization after preparation helps isolate these risks but cannot certify its own independence. Passing the challenge can reject the stated associative model. It cannot on its own establish the full six-source reconstruction, quantum theory in general or a theory of nature.
