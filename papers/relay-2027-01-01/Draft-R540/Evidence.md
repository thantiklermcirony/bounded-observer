# How many reports have to agree?

**Daniel John Murray · Bounded Observer R540 · 1 January 2027 · Local research edition**

[Reader’s guide](README.md) · [Error limits](Tolerance.md) · [Exact certificates](evidence.txt) · [Known inspection list](selector.txt)

## The question

A reader gets thirteen batches from one source. Every decisive answer is correct. Many batches give no answer at all. The reader keeps the first answer and guesses fairly if none arrive. We want better than 97.5% accuracy on a sign with equal prior odds. This target and the example below come from R539, before the subset calculation.

Thirteen independent batches suffice. How much joint evidence would justify the same decision if their preparation history were hidden?

| What the observer can establish | Sharp worst success using all thirteen |
|---|---:|
| Each batch has the right state | 60.546875% |
| Every pair has the product state | 89.633179% |
| Every six have the product state | 97.227345% |
| Every seven have the product state | **97.486962%** |
| Every eight have the product state | **97.686201%** |
| All thirteen have the product state | 97.701639% |
| The source knows the chosen eight in advance and those eight have the product state, with every individual state still correct | **92.486172%** |

All product conditions are conditional on the true sign. A statement about every subset is stronger than one about a particular inspection. The same first six optima follow from a much weaker observation, the **distribution of the number of decisive answers in a uniformly and independently chosen subset**. One draw cannot establish a distribution.

## 1. The apparatus and its limits

Each batch contains eight two-level systems of energies 0 and 1. A bit word $z$ has complement $\bar z$. Put

$$
 \rho_s=\frac1{256}\left(I+s\sum_{|z|=4}|z\rangle\langle\bar z|\right),\qquad s=\pm1.
$$

Here $|z|$ counts ones. Each complementary pair of balanced words has a positive rank-one block. Every proper subset of one batch has the same state for either sign. A reader sees the carriers in order, finishing a batch before starting the next, with no revisits. Its operations commute with a common time shift in the sense of covariance. All coherent memory carried between arrivals has energy span at most two. Neutral storage is available. Blank auxiliaries are stationary, independent of the source and carry no additional phase reference. The reader may retain a verdict across batches. The hidden preparation labels remain inaccessible.

For a word define $d_i=\sum_{j\le i}(2z_j-1)$. There are 54 words with $d_8=0$ and $|d_i|\le2$ throughout. Let $\Pi$ project on these words. Under either preparation the weight is $p=54/256=27/128$. On this subspace the two signs are orthogonal. On its complement every term carrying the sign crosses a gap larger than two. Under common time translation such a prefix operator has an oscillation frequency absent from the memory, so covariance kills it at that cut. This holds in each classical branch. Earlier completed batches in a product of these states contribute net frequency zero.

R539 gives a sequential instrument with conclusive effect $\Pi$. A direct construction keeps the sign of the path and its running difference in basis labels, with the first bit distinguishing complementary branches. For each available signed difference $d$, choose energies $r(d)$ in $`\{0,1,2\}`$ with $r(d)-r(-d)=d$. Start at $r(0)$. Upon bit $x$, update to $d'=d+2x-1$. Release energy $r(d)+x-r(d')$ relative to a fresh work store and, after the first step, the neutral bit $x$ XOR the first bit. The relative energy and neutral output agree on complements. Distinct surviving inputs at a step are recoverable from the new labels and spent bit, so the assignment is an isometry. A fresh store with energy two and levels zero through five covers every change. Route overflow into orthogonal failure outputs preserving the discarded inputs. At the end of a returning path the two first-bit labels have the same charge. Their symmetric and antisymmetric readout gives $s$ with certainty. All other paths give an erasure. This realizes the required test on the specified input family.

## 2. Reduction to a finite count

Run this same test on each batch with a reset working register, retaining all answers for purposes of the argument. Let $T$ count decisive responses across the thirteen, $w_t=\Pr(T=t)$, averaged over the sign. Zero probability of a wrong decisive response on each marginal implies zero for the union, even with entanglement between batches. The first decisive response therefore yields

$$
 P_{\rm correct}=1-\frac{w_0}{2}.
$$

If a uniform independent subset of size $k$ is tested, its count $J$ has law

$$
 y_j=\sum_{t=0}^{13} H_{jt}w_t,\qquad
 H_{jt}=\frac{\binom{t}{j}\binom{13-t}{k-j}}{\binom{13}{k}} .
$$

The local effects commute on distinct batches. Thus the count has this law even if the other batches go unread. No permutation symmetry of the actual state or reordering of the reader is required. The exact audit asks for $y_j=\binom{k}{j}p^j(1-p)^{k-j}$.

**Sharpness for all permitted readers.** Take any feasible $w$. Use the same distribution under both signs. Draw $T$, choose a uniform $T$-subset, and prepare each selected batch in the normalized restriction of $\rho_s$ to $\Pi$, the others in the normalized restriction to $I-\Pi$. Use the original states within the two blocks, including their residual coherences. For each fixed $k$-subset the probability of any particular pattern with $j$ hits is $y_j/\binom{k}{j}$. At the binomial target these are independent flags, giving exactly the product quantum reduction on that subset. For $T=0$ the prefix argument removes all sign information, including for a reader that retains coherent memory across batches. For $T>0$ even a stronger reader cannot exceed certainty. The same simple reader attains the bound.

Consequently the guaranteed optimal success in either model is

```math
 1-\tfrac12\max\{w_0 : w\ge0,\ \sum_t w_t=1,\ Hw=y\}.
```

The first model fixes all conditional quantum reductions of size $k$. The second requires zero false decisive answers and just the indicated sign-averaged count law under independent sampling. An individual source may be easier to read.

## 3. A certificate anyone can reproduce

For $B\sim\mathrm{Bin}(13,p)$ the audit fixes the first $k$ binomial moments of $T$ to those of $B$, by counting marked subsets. Indeed $\mathbb E\binom{J}{i}=\binom{k}{i}\mathbb E\binom{T}{i}/\binom{13}{i}$ for $i\le k$. Consequently it fixes the mean of every degree-at-most-$`k`$ polynomial.

Take nodes

* $`S_7=\{0,1,2,3,4,6,7,13\}`$,
* $`S_8=\{0,1,2,3,4,5,6,8,9\}`$.

For either choice $`Q(x)=\prod_{u\in S\setminus\{0\}}(1-x/u)`$ is one at zero and nonnegative at every integer from zero through thirteen. Consecutive roots pair up and the possible final factor $1-x/13$ is nonnegative. Thus $w_0\le\mathbb E Q(B)$. Put mass

```math
 w_t=\mathbb E\prod_{u\in S\setminus\{t\}}\frac{B-u}{t-u}
```

at each node, zero elsewhere. Interpolation reproduces the moments. [Exact arithmetic](evidence.py) verifies nonnegativity, normalization, all projections and equality in the bound for every order from one to thirteen. The two critical all-erasure probabilities are

$$
 \frac{49515004105703}{985162418487296}>\frac1{20},\qquad
 \frac{3334536314943817}{72057594037927936}<\frac1{20}.
$$

The gap at seven is real even though rounding both the target and the result to one decimal percent hides it. The evidence requirement is nested, so eight is the first order to cross the target in this family.

## 4. What if the source shares the inspection list?

Choose the $k$ positions uniformly. Let the source know them. Fill those positions independently with hit probability $p$. Write $q=(1-p)^k$. If none hit, make every uninspected position an erasure. Otherwise assign each uninspected position an independent hit with probability $p/(1-q)\le1$. Use the same restricted states as above.

Even conditional on the list, each single position still has hit probability $p$. The inspected quantum state is the exact conditional product. Yet all thirteen erase precisely when the inspection gives no hit. The all-erasure product is again blind. Hence the full reader's optimum is $1-q/2$, also a universal lower bound from using the selected positions alone. For eight this is **92.486172%**. The [replay](selector.py) checks the construction for every list size. At eight, drawing a new list independently from the same prepared run produces a count law at total variation distance 0.094802 from the original inspection law.

A uniform-looking list alone does not justify a uniform sample of evidence. Nothing in this example requires deception. Shared preparation history suffices. The next paper gives an error budget for imperfect sampling and a way to test the claim across a finite collection of runs.

## Prior work and scope

The discrete moment problem for limited independence has an established literature. Complementing the hit flags turns zero hits into all ones. See [Peled, Yadin and Yehudayoff](https://arxiv.org/abs/0801.0059) and [Berend, Ernst, Kontorovich and Kumar](https://arxiv.org/abs/2407.18688). The application here couples the finite count problem to the physically restricted sequential reader, matches the upper bound with actual source states, and prices knowledge of the inspection list. There is no claim to priority for the classical extremal problem.

[Finite error and sample size](Tolerance.md) · [Formal components](Threshold.lean) · [Replay guide](README.md)
