[All studies](../../ORDER.md) · [Original source](../../collection/Selection-Clock/Matching.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How much order can one history supply?

**The Bounded Observer · Daniel John Murray’s research programme · 22 December 2026**  
[Chapter guide](README.md) · [The older equations](../Collective/Negentropy.md) · [Energy and selection](Engine.md) · [Exact calculations](../../collection/Selection-Clock/packing.txt)

Take a recording of a conversation. Keep exactly how often each word occurred. Rearranging the words can still destroy a great deal of structure. How much of that structure could an instrument physically transfer to initially random memory while retaining the word counts?

There is a sharp answer for a finite alphabet under stationary ergodic sampling. Here ergodic means that time averages of every fixed block frequency give the ensemble frequencies almost surely. The device below takes a single long record and works without knowing its probability law. It rewrites the order. Retaining an untouched, readable copy would change the accounting.

## 1. Statement

Take $L$ consecutive letters on an alphabet of size $d\ge2$. Keep the multiset of those letters and, optionally, protect one extra letter at each end. Supply an independent bank of $b=cL$ fair bits with fixed positive integer $c\ge\log_2 d$. Allow any bijection preserving the multiset and protected ends. Let $p_L$ be the expected fraction of ones in the output bank. Treat all orderings within a multiset as energetically degenerate.

Use nats throughout this paper. Let $H_1$ denote single-letter entropy, $h$ entropy rate per letter, and

$$
J(z)=\tfrac12[(1+z)\ln(1+z)+(1-z)\ln(1-z)].
$$

**The order recovered per letter has the following sharp limit.** For any finite stationary ergodic process, the best attainable $p_L$ converges to $`p_*\in[1/2,1]`$ defined by

```math
\boxed{c J(2p_*-1)=H_1-h.}
```

One sequence of permutations attains this for all such processes on the alphabet. For a first-order Markov chain, $H_1-h=I(X_0;X_1)$. In general it equals the information shared by the next symbol and the entire past, by the entropy chain rule. It can exceed adjacent-pair information. This theorem concerns a sequence of finite readers of growing size. It gives no bound on decoding time.

There is a paired version. Supply $L$ independent pairs $(X_i,Y_i)$, protect the ordered $X$ sequence and the multiset of the $Y$ letters, and permute only the $Y$ assignments and bank. Then the same answer holds with $I(X;Y)$ on the right and $d$ the size of the $Y$ alphabet. The pairs can be classical records of measurements.

The [earlier work](../Collective/Negentropy.md) found this $J$ for a binary posterior. Here it appears because the bank is binary, the fair state is the reference and permutations are reversible. A different memory alphabet or feedback objective can change what the observer favours.

## 2. Finite ceiling

Fix the protected information $C$ including the multiset. There are $K=L!/\prod_a n_a!$ distinct arrangements. Let $q_C$ be the conditional law of their order. The available relative entropy against a uniform shuffle is

```math
F_L=E\,D(q_C\Vert U_K)= E\ln K-H(\text{order}\mid C).
```

An allowed bijection preserves the uniform reference on arrangements and bank and hence preserves this relative entropy. Project to the bank and bound its entropy by the sum of its bit entropies. Concavity of binary entropy gives

$$
b J(2p_L-1)\le F_L .
$$

Equivalently compare the output to the same reference tilted to independent Bernoulli bits of common mean $p_L$. Nonnegative relative entropy gives precisely this inequality. [Lean](../../collection/Selection-Clock/Selection.lean) verifies the finite permutation and tilt steps for positive laws. Zeros follow by continuity on the finite support.

For pairs, under independent marginals the arrangements given $C$ are uniform and the marginal law of the bag is unchanged. The chain rule gives the exact identity

```math
F_L=L I(X;Y)-I(X^L;\mathrm{bag}\,Y^L).
```

The subtracted term lies between zero and $d\ln(L+1)$. For a single history the bag and two endpoints carry at most $d\ln(L+1)+2\ln d$ nats. Thus the conditional entropy of the order divided by $L$ tends to $h$. By the ergodic theorem and multinomial counting, $L^{-1}\ln K$ converges almost surely to $H_1$ and is bounded by $\ln d$. Consequently $F_L/L\to H_1-h$. This proves the ceiling.

## 3. A permutation that reaches it

Choose a ranking of the $K$ arrangements, starting at zero. Rank the bank's $B=2^b$ words in descending order of the number of ones. Resolve ties by any fixed ordering. Given arrangement rank $r$ and initial bank integer $u\in[0,B)$, compute

$$
n=rB+u,\qquad (\text{output bank rank},\text{spent arrangement rank})=
(\lfloor n/K\rfloor,\ n\bmod K).
$$

Reassemble $n$ and divide by $B$ to reverse it. This works for every $K$, including odd $K$. There is no separate blank register. For a known law, ranking arrangements by decreasing conditional probability is optimal even at finite $L$. Any inverted pairing of a higher probability with a poorer score can be exchanged to improve or preserve the expectation. Each input arrangement occurs in $B$ slots of equal weight and each output bank word has $K$ slots.

For the [reconstructed binary population](../Locality/Peak.md), every finite $A\ge0$ admits the **same optimal finite ranking**. Sort paired assignments by decreasing $\sum_i x_i y_i$, or a path by decreasing $\sum_{i=0}^{L}x_i x_{i+1}$ including the two protected endpoints. In the first case the assignment weight is proportional to $\exp(NA\sum_i x_i y_i)$. In the second, all single-site binomial factors and all transition denominators are constant once the bag and endpoints are fixed. The remaining weight is proportional to $\exp(NA\sum_i x_i x_{i+1})$. The device needs the sign of the coupling and this model class. Its magnitude cancels from all comparisons.

### Law-independent ranking

For pairs, group assignments by their table of joint counts. Rank smaller groups first. On a realized table $T$ the group has size $\prod_x n_x!/\prod_{xy}n_{xy}!$, at most $\exp[L\widehat H(Y\mid X)]$ by multinomial counting. There are only polynomially many tables for fixed alphabets. Therefore $\limsup L^{-1}\ln(r+1)\le H(Y\mid X)$ almost surely.

For a history, make a separate list for each context length $k=0,\ldots,L-1$. Within the fixed bag and boundaries, group words by their initial $k$ letters and counts of each following letter after each $k$-letter context, using only interior letters. Rank the smaller groups first. For fixed $k$ the number of groups is at most $d^k(L+1)^{d^{k+1}}$. A group has size at most the product of the individual context multinomials. Indeed, a word is reconstructed from its starting string by consuming, in order, the list of next letters attached to the current context. Some lists may fail to give a whole word, which only strengthens the upper bound.

Interleave the $L$ lists round-robin and omit repeats. The combined rank plus one is at most $L$ times any individual rank plus one in parentheses. For each fixed $k$, the logarithm of the group size divided by $L$ is at most the empirical conditional entropy times $(L-k)/L$. Ergodicity sends that entropy to $H(X_{k+1}\mid X_1,\ldots,X_k)$ almost surely. This holds simultaneously for all fixed $k$. Taking the infimum gives $\limsup L^{-1}\ln(r+1)\le h$. For first-order Markov sources the single list $k=1$ suffices. Including the two boundary transitions in the table also works, with the same limiting bound.

### Why high rank becomes a biased bank

Let $D$ be the right side of the boxed equation. Almost surely $(r+1)/K\le\exp[-L(D-o(1))]$. The normalized output rank, starting at zero, is strictly below $(r+1)/K$. For any $`1/2<t<p_*`$ the fraction of bank words with at least $bt$ ones is at least

$$
2^{-b}\binom b{\lceil bt\rceil}=\exp[-b J(2t-1)+o(b)].
$$

This eventually exceeds the rank fraction. Thus the output has at least a fraction $t$ of ones for all sufficiently long blocks, uniformly in the incoming bank word on each typical history. Taking expectations, then letting $t$ increase to $`p_*`$, proves attainability. For $D=0$ the ceiling itself gives $p_L\to1/2$. Together the arguments show convergence in probability of the output fraction as well. For $D=0$ this last assertion follows by applying relative entropy to the exponentially small uniform probability of a fixed deviation, giving probability at most $`(F_L+\ln 2)/(\mathrm{const.}\,b)`$.

The construction is a counting argument related to [universal lossless compression](https://www.princeton.edu/~kulkarni/Papers/Journals/j058_2006_CaiKulVer_TransIT.pdf). Its additional constraint here is keeping the bag fixed through a bijection while maximizing the bias of a specified bank. We have made no priority claim.

## 4. A test with identical pairs and different histories

In [the two histories from Chapter 50](../Collective/Negentropy.md), specialize to a fair hidden sign. Read it through independent sign noise with reliability $\sqrt{0.8}$, meaning each reading has that conditional mean times the sign. Compare a fair stationary Markov sign that repeats with probability $0.9$. Both have uniform one-letter margins and the **same entire distribution of every adjacent pair**. Every two-letter instrument has the same output law on a single adjacent pair.

* With a fixed hidden sign the letters are exchangeable. Every order conditional on the bag and endpoints is uniform, so **every allowed gate produces a fair bank for every length**. That sign is a nonergodic mixture parameter. Its information lives in the counts we chose to protect.
* With feedback the repeat probability is 0.9. The entropy rate is the binary entropy of 0.1. For $c=1$ the limiting fraction is **0.9**. The exact finite calculation with 256 interior letters and protected ends gives **0.893935042** for the matched ranking and **0.893521177** for the first-order table ranking.

A measured difference would discriminate these two specified source models. It would not uniquely identify the hidden cause. Independent paired restarts erase this distinction by supplying a different resource.

[The finite calculator](../../collection/Selection-Clock/packing.py) counts binary paths by runs. Starting at zero loses nothing for the matched score by reflection. The table ranking resolves equal group sizes by increasing switch count in the runs calculation. For $s$ switches there are $1+\lfloor s/2\rfloor$ zero runs and $\lceil s/2\rceil$ one runs. Split each letter count including endpoints into positive runs, then multiply the two counts. The results use exact integers and fractions. On a source that flips with probability 0.9 the table rule gives only 0.32 at length two. Even a universal large-sample rule can be poorly oriented on a short sample.

## 5. What this does and does not explain

No metric on physical space or absolute origin enters. Time ordering, a finite alphabet, a protected statistic, access to a whole block and a specified reservoir of initially fair bits all enter. Preserving counts is a physical constraint when letters carry fixed additive energies, or a deliberate experimental control. An unconstrained apparatus might also use the single-letter bias. Implementing the sort can be expensive. These costs must be counted before claiming any practical power output. The [reserve calculation](Engine.md) specifies one way the recovered bias can affect how long a reader holds its setting.
