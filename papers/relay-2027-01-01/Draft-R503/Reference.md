# How much of the budget should go to checking the reference?

[R503 guide](README.md) · [Which sign is missing?](Copies.md) · [Exact checks](reference.py) · [Results](reference.txt)

**With ten equal-cost pairs, five observations and five calibrated references can beat nine observations and one reference.** For the example below the best chances of identifying the correct sign are 89.09% and 78.83% respectively. Here both counts are fixed before the trial. All local real processing and classical communication on those stocks are allowed. [Adaptive allocation](Adaptive.md) improves the ten-pair optimum to 91.44% if the counts can change in response to the record.

## The decision problem

Use the fixed laboratories of [Copies](Copies.md) and the source

```math
\rho_s=(I+sR\otimes R)/4,\qquad R=\begin{pmatrix}0&-1\\1&0\end{pmatrix}.
```

A hidden label $H=\pm1$ is chosen with equal probabilities. Supply $k\ge1$ independent target pairs in $\rho_{Hs}$ and $m\ge0$ independent reference pairs in $\rho_t$, with known $s,t\in[0,1]$. The independence is conditional on $H$. There is no additional nonlocal resource. The task is to guess $H$ correctly. The reference stock is explicitly charged to the experiment. An arbitrary number of local real operations within each laboratory, local memory and classical messages are allowed.

For $a\in[0,1]$ put $p=(1+a)/2$, $q=1-p$ and
$$
D_n(a)=\frac12\sum_{j=0}^n {n\choose j}|p^j q^{n-j}-q^j p^{n-j}|.
$$
Use $D_0(a)=0$. This is the total variation distance between the two laws of $n$ independent signs with respective means $a$ and $-a$.

**Exact answer.**
$$
P_{\mathrm{best}}(k,m)=\frac{1+D_k(s)D_m(t)}2.
$$
No amount of target data can overcome a fixed information limit in the reference. Neither the target nor reference terms are generic measures of the accuracy of a human observer. They refer to the specified binary decision problem.

## Why no permitted protocol can do better

Expand each pair as a mixture of $\rho_{+1}$ and $\rho_{-1}$ with the indicated sign probabilities. Conditional on the underlying sign string $x$, the product of the definite-sign sectors is fixed. Transposing the entire first laboratory flips every entry of $x$. Every permitted branch effect is invariant under that partial transpose, as shown in [Copies](Copies.md). Its probability can therefore depend only on the unordered pair $`\{x,-x\}`$. This argument applies even to a correlated classical mixture over the same sectors.

Conversely this whole unordered pair can be read exactly. Write $R_i$ for the local turn on the $`i`$th half held in a given laboratory. For each $i>1$ both laboratories measure their own $R_1 R_i$. These are commuting symmetric signs within each laboratory, since the different turns act on separate factors. Multiply the two replies for each $i$. The products are certainly $x_1x_i$. They determine the entire sign string up to a simultaneous flip. Thus this single local protocol gives all the information available to any allowed strategy. The classical optimal decision on its answers is attainable.

Let $A$ and $A'$ denote the probabilities of a target string and its negative under mean $s$. Let $B,B'$ be the reference analogues at mean $t$. The two hypothesis probabilities of the unordered pair are $AB+A'B'$ and $A'B+AB'$. Their difference is $(A-A')(B-B')$. Sum its absolute value over all strings, divide by two for double counting and again by two for total variation. It factors into $D_k(s)D_m(t)$. Choosing the more likely hypothesis at each observation gives the displayed success probability.

## Optimal allocation at equal strength

Suppose $s=t=a>0$ and both kinds of pair have equal cost. For a budget $N\ge2$, take the two nearest **odd** counts whose sum is the largest even number at most $N$. Divide the stock as evenly as those counts allow. This is optimal. An extra unpaired draw can be collected and ignored.

To see this, majority vote with a fair tie break is optimal for the signed coin problem defining $D_n$. Removing a uniformly chosen toss from an even sample leaves the majority unchanged except for an exact tie, where it gives the same fair decision. Thus $D_{2r}=D_{2r-1}$ for $r\ge1$. Adding one toss to $2r$ observations changes the mean signed decision only on a tie, so
$$
D_{2r+1}-D_{2r-1}=a{2r\choose r}(pq)^r.
$$
The increments decrease since the ratio of successive tie probabilities is $(4-2/(r+1))pq<1$. The positive odd-indexed values are therefore log-concave. If one odd count exceeds the other by at least four, moving two draws toward the smaller count cannot reduce their product. At $a=1$ every split containing both kinds is perfect. At $a=0$ all decisions are at chance. If strengths or costs differ one can optimize the displayed product directly.

## What the numbers license

For $s=t=0.6$ the best probability at nine targets and one reference is $0.788251136$. At five and five it is $0.8908694528$. Even infinitely many targets with only one reference have an 80% ceiling. At 101 of each the displayed probability rounds to one, with a strictly positive failure probability. [The script](reference.py) compares 400 exact rational Bayes risks with direct enumeration, checks 200 budget optima and constructs the commuting measurements for every sector at one through four pairs.

These are ideal synthetic results. Correlated sources, communication of quantum systems, extra shared reference states and uncertain measurement frames change the problem. The theorem does not imply an equal division of resources in other experiments.

**Prior work.** The use of one pair as the centre of a set of relative-sign measurements and majority decoding has a close antecedent in [Douglas, section 4](https://finite.works/papers/complexness/complexness-v1.0.4.pdf#page=7). The question here is the attainable finite decision probability with two separately charged stocks. This is a written derivation. No claim of priority is made.
