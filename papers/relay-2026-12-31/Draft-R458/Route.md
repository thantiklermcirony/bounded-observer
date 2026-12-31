# Exactly how many inputs can stay local?

[Main statement](Main.md) · [Same-budget example](Example.md) · [Small realizations](route.py)

Suppose $`0<D_1<\log d`$ and $p$ has a unique most probable letter. This construction attains the [fraction bound](Main.md) for every fixed $L\ge2$. It uses a pure private launch, reversible permutations, unrestricted duration and exact scheduled gates. No approximation of a gate set is assumed.

## Park one part of the input

Choose $\xi=N^{-1/4}$. Use $n=\lceil N(D_1+2\xi)/\log d\rceil$ private $d$-level sites, all initialized in one basis state. Leave
$$
 f=\lfloor N(D_1-2\xi)/\log d\rfloor
$$
distinct input ports untouched until the last layer. For large $N$ these counts lie between zero and $N$. During preparation use the other $N-f$ ports and the $n$ private sites. Designate $f$ of the latter as provisional output sites. There are now $N$ places for the word and $n-f$ spare sites. The number of equally likely inputs available to this part is $M=d^{N-f}$.

## Prepare an entire word

Take words of positive probability whose information per letter is within $\xi$ of $H(p)$. Their total ideal probability $w$ tends to one by concentration of the bounded information on the positive support. There are at most $e^{N(H(p)+\xi)}$ such words, each of probability at most $e^{-N(H(p)-\xi)}$.

Condition on these words. Round $M$ times the resulting probabilities to nonnegative integers $k_y$ adding to $M$, by flooring and assigning the remaining units to the largest fractions. Every error in counts is at most one. The total variation cost is at most
$$
 1-w+\frac{e^{N(H(p)+\xi)}}{2M}\le1-w+\tfrac12e^{-N\xi}.
$$
There is enough room for every preimage label. Indeed
$$
 k_y\le M e^{-N(H(p)-\xi)}/w+1,\qquad
 \frac{M e^{-N(H(p)-\xi)}}{d^{n-f}}\le e^{-N\xi}.
$$
Since $w\to1$ and $d^{n-f}\to\infty$, each $k_y\le d^{n-f}$ eventually. Match the $M$ input strings bijectively to pairs $(y,j)$ with $1\le j\le k_y$. Extend this injection to a permutation of the active basis. All unused dimensions are counted.

## Deliver at the last contact

Swap each of the $f$ untouched ports with one provisional output in a final disjoint layer. Now the outputs are read at the original port sites. Each untouched input has a forward cone of exactly two sites. The construction therefore attains at least $D_1/\log d$ bounded-reach fraction and [Main](Main.md) gives the reverse inequality for a unique maximizer. No assumptions on how the other inputs spread were needed.

Swapping at the beginning would preserve the output law but would spoil this proof. A chronological path through a swap may leave on either wire. An early swap could connect these inputs to the entire preparation. The theorem uses reachable sets, which may exceed the actual supports of the transported operators. If the most probable letter is tied, this construction still gives the lower fraction $D_1/\log d$. We do not claim sharpness for the larger upper bound in that case.

## Why the geometry remains unidentified

Arbitrary finite permutations can be synthesized exactly by adjacent gates as in [R457](../Draft-R457/Tile.md). For equal site dimensions any required pair operation can also be routed on **any connected graph** by swapping along a path up to the last edge, applying the operation, then undoing the routing swaps. No spare site is needed. In particular the entire unrestricted final state can be identical on a path, a star, a square grid or a complete graph of the same size. Durations and causal supports may be different. Preserving the sharp reach construction additionally requires enough edges to prepare the active subsystem without touching the reserved inputs and to finish the disjoint swaps. Unrestricted pair choice suffices.

Thus terminal readings by themselves cannot identify a spatial geometry in this experiment. Measured time, restricted contacts or interventions at known intermediate sites can change the question. [The finite example](Example.md) demonstrates exactly such a difference with a bound on the number of layers.
