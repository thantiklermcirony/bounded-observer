# A small opening and a large interior

**R259 · Which premise would connect area to hidden information?**

[Guide](README.md) · [Exact capacities](Escape.md) · [An operational test](Copies.md)

## 1 · Separate the counts

Suppose an edge has a measured area $A$. The proposed bound on the number $K$ of mutually distinguishable interior alternatives at the same boundary data is

$$
\log K\le A/(4\ell_P^2).
$$

Use natural logs. This is a possible extra physical law. We ask whether a finite system, reversibility, no outward influence and exact charge conservation already enforce a bound by the instantaneous size of its opening.

A conserved count $q$ with capacity $c$ per site requires at least $\lceil q/c\rceil$ sites. That is about **occupation**. In $n$ unconstrained binary sites the full space has dimension $2^n$, while the sector of exactly $q$ occupations has dimension $\binom nq$. At saturation there is one arrangement. Additional internal labels, constraints, energy windows and preparation rules can change the count again.

A bound on the full product of independent sites at the same measured area would give $n\log 2\le A/(4\ell_P^2)$. A bound on alternatives in one sector need not. This distinction invalidates an inference from a minimum number of carriers to a minimum radius unless that missing premise is stated. It leaves open the possibility of an independent gravitational constraint on the number of sites or on the energy required to carry the charge.

## 2 · A finite reversible counterexample to an instantaneous count

Consider a line of binary registers and an interface moving one site to the right per tick. Initially place a message on $2m$ consecutive sites ahead of it, with a fixed exterior tail after those sites. The interface reclassifies the next register as inside each tick. Reclassification is a unitary identification of the old and new tensor factors. It transfers exactly one two-level register inward. One may apply reversible number-conserving gates among registers already swallowed. For example, after each pair enters, swap its two sites. The new exterior depends only on the old exterior. It never needs an interior register and the entire history can be reversed given the schedule.

Choose one of $01$ and $10$ independently per pair. After $2m$ ticks the final exterior and all macroscopic interface labels are the same. The hidden subspace has dimension $2^m$ and charge $m$. If all half-filled words may be used, the dimension is $\binom{2m}{m}$. Coherent superpositions are allowed in either space. The current interface still has width one. This construction requires no exterior-to-interior metric or symmetry of the sites.

The incoming records **did differ** in the past. An exterior observer who recorded the whole incoming preparation can know them. If equal exterior histories are demanded from the initial time, put the alternatives on the inside initially and use the same exterior inputs throughout. This variant assumes the initial interior capacity and establishes only that the no-influence rule does not reduce it. No statement here identifies one moving register with a measured gravitational area.

For arbitrary full-space unitaries with no outward influence the one-step structure is already known. The old exterior can be decomposed unitarily into the new exterior and an inward register, then a unitary on the latter and the old interior makes the new interior. See [Lorenz and Barrett, theorem 2 and figure 5](https://arxiv.org/pdf/2001.07774#page=5) presenting the causal factorization. This requires full-space causal independence. Agreement of two measured trajectories is much weaker.

## 3 · A sufficient bridge to an area bound

If the **identity map on all relevant interior alternatives** factors through a single space of dimension $B$, then $K\le B$ by rank. The [formal rank lemma](Record.lean) checks this implication. For a network the ordered set of intermediate wires can act as this space when every path of the logical map is accounted for. Its capacity is bounded by the product of their dimensions. See [Cui et al., lemma 3.6](https://arxiv.org/pdf/1508.04644#page=9). An interface reused over many ticks can contribute many factors. The single current cross-section need never support the identity on the whole past.

To get the proposed coefficient one would need to show that for the physically admissible histories at fixed exterior data there is such a common factorization with $\log B\le A/(4\ell_P^2)$, or prove a different dynamical inequality implying the same bound. Equating the numerical resolution of a mesh with independent information supplies neither step. Refining a given initial solution by deterministic interpolation introduces no new free input.

This also explains why the gravitational literature distinguishes a restriction on a suitable light-sheet from a bound on an entire spacelike interior. See [Bousso, section 3.4](https://arxiv.org/pdf/hep-th/9905177#page=16). For the importance of the states reachable by boundary operations see [Marolf, section V](https://arxiv.org/pdf/0810.4886#page=16). A reversible register example does not decide those gravitational questions.

## 4 · When equal weights are justified

If each binary site is equally likely to be the one released, independently of the actual state in the fixed-charge sector, the expected outgoing occupation is $q/n$. This follows by averaging the site occupation operators, whose sum is $qI$. A fixed site has the same expectation for a permutation-invariant state. Neither condition follows from number conservation at a chosen site.

Uniform sampling without replacement gives the hypergeometric count law even for a **fixed** arrangement. A permutation-invariant density matrix has equal diagonal probabilities on words of a fixed weight, but can retain coherences. A coherent equal superposition of those words illustrates this. Invariance under independent onsite phase rotations removes the off-diagonal entries. Imposing both symmetries therefore selects the fully mixed state in that sector. These are additional assumptions about preparation or averaging.

[Escape](Escape.md) asks when the same outgoing statistics can instead hold for every possible hidden input. The answer depends on what the observer can jointly measure. A failure of that benchmark can reveal coherence, a changed ensemble, or accessible information about an input. These conclusions require different tests.
