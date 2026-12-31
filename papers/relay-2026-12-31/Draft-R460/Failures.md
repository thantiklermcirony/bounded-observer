# What could break the inference?

[Main argument](Main.md) · [Exact examples](limits.py) · [Results](limits.txt)

A lower bound on self-exchange is a substantive assumption. The theorem does not imply that every finite observer lives in a finite-dimensional universe.

## 1. A single source reading cannot establish boundedness

With no nontrivial journeys, the coefficient of the identity permutation in the complex permutation algebra is a consistent positive normalized functional. Positivity follows by summing squared coefficient magnitudes. It is relabelling invariant and factors on disjoint sets. It gives zero on a transposition and $1/n!$ on the signed projection for every $n$. There is no finite last size. This is also the pointwise limit of the permutation tables of uniform launches of increasing rank. Each fixed set of experiments can look nearly like this limit.

Even positivity of **every individual** self-exchange signal does not give a common floor. Take a diagonal state with weights $2^{-j}$ for $j=1,2,\ldots$ and ordinary permutation experiments. Every successful filtered one-track output has positive purity, yet the alternating projection has positive probability at every finite size. Section 3 of [the argument](Main.md) bounds the corresponding signals by $1/n$. No finite-dimensional representation can work. All of this can happen with a one-letter vocabulary consisting only of identity.

## 2. Shared history is different from fresh copies

Draw a bit once and give the same basis state to all tracks. Compare with independent draws of that bit. Both marginal states are uniform. The chance of two zeros is $1/2$ versus $1/4$. The swap signal is one versus $1/2$. The common-draw functional is positive, consistent and exchange symmetric with a finite alternating cutoff at most two, even with all one-site histories permitted. It fails disjoint factorization and no independent-copy model can match both the single and joint bit tests. Comparing bare swaps without checking how copies are launched invites the wrong interpretation.

In another direction, correlations across repetitions can be classical drift. The [pair decision](Multiport.md) explicitly allows certain predictable changes of visibility. Its robustness does not cover entangled carrier inputs with the same one-track marginals.

## 3. Which system travels?

A pure two-level launch has zero bare two-fold antisymmetric weight. Apply a flip on one copy when the launch is a basis state. The two outputs are orthogonal, so the weight becomes $1/2$. Using the bare rank would miss one reachable direction. Conversely, tensoring all journeys by identity on a dormant, identically pure factor leaves the whole table unchanged and adds no reachable dimension.

If the hidden system stays behind the probe, permuting only the recorded outputs adds no power to distinguish two identical visible processes. Apply the same visible post-processing to identical record states, including to tensor powers of independent records. The results remain equal. In [the matching R459 examples](../Draft-R459/Heat.md) every visible controlled history agrees at the first setting. Even a perfect cyclic measurement on the resulting visible records cannot recover a higher power of the **hidden** launch. Moving the complete system is an added interaction. When extra motional modes also travel, their distinguishability can itself create a signal.

## 4. What a small measured leakage actually certifies

For an alternating filter of size $n$ with successful preparation $B$, let $`p=F(B^*P_n B)`$. Use as extra track the selected output of an independent second successful block. If $a$ is the weight of $P_{n+1}$ on the first block before its own filtering and that extra output, the coset identity gives
$$
 1-nq(P_nB)=(n+1)a/p.
$$
A small relative leakage controls the signal on this prepared output. It does not assert a universal ceiling. There is also a bound for any specific replacement in the proof. Set $P=P_n$, $D=P_{n+1}$ on the block plus the added slot. The exact identity $n P S_{iz}P-P=-(n+1)D$ implies

```math
 |F(X^*(nP S_{iz}P-P)Y)|
 \le(n+1)\sqrt{F(X^*D X)\,F(Y^*D Y)}
```

by positivity. This works for arbitrary contexts. It requires controlling the two displayed leakages, including any normalization constants from rare filters. A single idle comparison is insufficient.

## 5. Why a finite run cannot certify exact absence

Append an orthogonal fifth level of probability $\epsilon$ to the uniform four-level launch, scaling the original probabilities by $1-\epsilon$. With $N$ copies the probability of avoiding the new level is $(1-\epsilon)^N$. On that component every common measurement is unchanged. The gap in the probability of any event is at most $1-(1-\epsilon)^N\le N\epsilon$. At mass $10^{-8}$ the gap for 38 copies cannot exceed $3.8\times10^{-7}$. The [38-carrier test](Clock.md) has its quoted power for the specified alternative. Its one-sided protection for the null does not give that power uniformly over every larger rank.

The same issue occurs when a high-dimensional state has an extremely small least eigenvalue. In a uniform launch of dimension $d$, the bare top signed filter already costs $d^{-d}$ in success probability. Existence of an unbiased comparison is different from a claim that a finite laboratory can afford to estimate it.
