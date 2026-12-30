# How a short record constrains a long wait

**Daniel John Murray · Bounded Observer R437 · Context and derivation for review**

[Guide](README.md) · [Cycle checks](extremes.py) · [Output](extremes.txt)

The [two arrangements in R436](../Draft-R436/Prefix.md) gave identical short records and different long waits. R437 asks how far apart the waits can be, even when the probabilities of **every** short binary word are fixed. We allow stationary mixtures, arbitrary finite hidden dimension and no requirement of strict mixing.

## Waiting from a random time or from a mark

Write $s_k=P(0^k)$ for the probability of $k$ quiet visits, with $s_0=1$. In a stationary record the drop $`s_k-s_{k+1}=P(1\,0^k)`$ decreases weakly with $k$. This shape is classical. [Kupsa and Lacroix, §2](https://lacroix.univ-tln.fr/Publis_files/MY.pdf#page=4) derive decreasing jumps of the hitting-time distribution and give a periodic realization of admissible rational, finite-support distributions in their ergodic setting. [Haydn, Lacroix and Vaienti, §2](https://lacroix.univ-tln.fr/Publis_files/NSY.pdf#page=3) count positions in each gap to recover entry times from return times.

For $p=P(1)>0$, let $G$ be the distance to the next mark conditional on a mark now. Let $s_\infty$ be the probability of permanent silence. Summing the drops $pP(G>k)$ gives

```math
s_k=s_\infty+p\,\mathbb E[(G-k)_+],\qquad
p\,\mathbb E G=1-s_\infty .
```

This is the discrete residual waiting formula and Kac relation, including the component that never sees a mark. See [Marklof, equations (37)–(42)](https://arxiv.org/pdf/1605.02715#page=7) for the Palm formulation without ergodicity. Successive gaps need no independence. If $p=0$, all visits are quiet almost surely.

## A second route to the envelope

[Goldstein, Kuna, Lebowitz and Speer, equation (2) and Theorem 1](https://arxiv.org/pdf/1508.04448#page=5) extend consistent one-dimensional word probabilities by coupling the two ends independently given the middle. Their [Theorem 6](https://arxiv.org/pdf/1508.04448#page=13) identifies the extreme finite marginals with cycles of a de Bruijn graph.

We can vary their coupling. For each middle word $v$ of length $k-1$, choose a two-by-two table $P(avb)$ with row sums $P(av)$ and column sums $P(vb)$. Each table has total $P(v)$ and the choices are independent across middles. The resulting prefix and suffix marginals both reproduce the entire given $k$-word law. For $v=0^{k-1}$ the zero row and zero column each sum to $s_k$. Nonnegativity of the four cells gives precisely
$$
\max(0,2s_k-s_{k-1})\le s_{k+1}\le s_k .
$$
Starting at $k=m\ge1$, successively taking the lower endpoint keeps the last drop until silence reaches zero or the drop vanishes. Taking the upper endpoint keeps $s_m$ forever. Thus at any fixed $n>m$ the interval is

```math
[\max(0,s_m-(n-m)(s_{m-1}-s_m)),\,s_m].
```

Cycle mixtures realize the resulting finite marginals, and mixing the endpoints fills the interval. Real weights are allowed with a freely chosen stationary launch. For rational tables R437 also constructs both extrema directly with uniform finite labels, preserving all the original word counts. A uniform permutation has rational probabilities by construction.

## Quantum readout

[Girotti, Garrahan and Guţă, equation (2)](https://arxiv.org/pdf/2206.14223#page=5) spell out the classical outcome process and its stationarity under invariant launch. [Laneve, Tacchino and Tavernelli](https://arxiv.org/pdf/2210.10188#page=4) analyze monitored quantum hitting times. Here a fixed binary instrument with quiet map $\mathcal B$ and state $\rho$ invariant under the sum of both outcome maps gives $s_k=\mathrm{Tr}(\mathcal B^k(\rho))$. The same envelope applies even for noncommuting operations. To realize the cycle mixtures, take Kraus operators $|\pi(i)\rangle\langle i|$ grouped by the bit at site $i$, with $\pi$ the successor permutation and the initial diagonal weights constant within each cycle. A [quantitative refresh promise](../Draft-R436/Chain.md) supplies additional information that can narrow this interval.
