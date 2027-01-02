# A single global singlet can protect a qubit against two losses

**R565 · Written proof with [integer checks](eight.py) and [transcript](eight.txt)**

**Claim.** Eight tensor qubits admit a two-dimensional total-spin-zero code of distance exactly three. It corrects every known pair of erased sites. No nonempty proper subset is a singlet in any code state. Thus protection against two erasures does not require additional singlet constraints on local groups of these spins.

## Two explicit words

Label the sites by $0,\ldots,6,\infty$ with $\infty$ written as $7$ in the check. Act by $x\mapsto x+1$ and $x\mapsto-1/x$ modulo seven, using the usual exchange of zero and infinity in the second map. These permutations are $`(0\,1\,2\,3\,4\,5\,6)`$ and $`(0\,7)(1\,6)(2\,3)(4\,5)`$. They act transitively on ordered pairs since translations fix infinity and permute the other sites transitively, and inversion moves infinity.

On subsets the following finite counts follow by repeatedly applying both permutations to every new image until the list stops growing. The [check](eight.py) enumerates all of them.

| Subset | Representative | Orbit size | Members containing any given triple |
| --- | --- | ---: | ---: |
| Triple | 012 | 56 | 1 |
| Four-set $A$ orbit | 0124 | 14 | 1 |
| Four-set $B$ orbit | 0125 | 14 | 1 |
| Four-set $C$ orbit | 0123 | 42 | 3 |

The last column follows from transitivity on triples by counting incidences. Let $|A\rangle,|B\rangle,|C\rangle$ be unnormalized sums of computational words with ones exactly on the four-sets of the indicated orbit. Each has total $J_z=0$. The collective ladder operator removing a one maps $a|A\rangle+b|B\rangle+c|C\rangle$ to the sum over all triples times $a+b+3c$. At $J_z=0$ the two ladder outputs have equal norm by their commutator. Setting the displayed coefficient to zero therefore gives singlets. An orthonormal logical basis is

$$
u=(|A\rangle-|B\rangle)/\sqrt{28},\qquad
v=(3|A\rangle+3|B\rangle-2|C\rangle)/\sqrt{420}.
$$

## What any two sites reveal

Write $P$ for the code projection and $E_{ij}=\vec\sigma_i\cdot\vec\sigma_j$. Site permutations in this group fix both codewords, so $PE_{ij}P$ is the same for every pair. On the code,

```math
0=P\mathbf J^2P=6P+\tfrac12\sum_{i<j}PE_{ij}P,\qquad PE_{ij}P=-\tfrac37 P.
```

Collective rotations fix the words. The only invariant vector is zero and the invariant two-index tensors are multiples of the identity. Thus $P\sigma_i^aP=0$ and $P\sigma_i^a\sigma_j^bP=-\delta_{ab}P/7$ for distinct sites. These operators together with identity span the pair algebra, so every pair operator compresses to a scalar. This is the [erasure correction criterion](https://arxiv.org/abs/quant-ph/9604034). Explicitly the reduced cross term vanishes and the pair state is always

```math
\tfrac1{14}\begin{pmatrix}3&0&0&0\\0&4&-1&0\\0&-1&4&0\\0&0&0&3\end{pmatrix}.
```

For a subset $S$ of size $s$, summing over its pairs gives

$$
P\mathbf J_S^2P=\tfrac{3s(8-s)}{28}P.
$$

This is strictly positive for all 254 nonempty proper subsets. Even a single pure code state cannot factor into disjoint singlets.

## Where the information returns

For sites $0,1,2$, index their words by $b_0+2b_1+4b_2$. In $`K=28\sqrt{15}\,\mathrm{Tr}_{3,\ldots,7}|u\rangle\langle v|`$ the entry $K_{1,2}=5$. The four nonzero contributions from the remaining triples $345,356,457,467$ are $3,2,2,-2$. Hence a three-site operator has nonzero off-diagonal logical compression. The distance is exactly three.

In fact the real basis words have identical three-site marginals on every triple. The integer check verifies this together with $K^T=-K$, $K^3=-75K$ and $`\|K\|_F^2=300`$. Thus $K$ has four nonzero singular values, all $\sqrt{75}$. The reductions of $(u\pm iv)/\sqrt2$ differ by $-2iK/(28\sqrt{15})$, with trace distance $\sqrt5/7$. Transitivity on unordered triples carries this result to all 56 triples.

The construction chooses a subspace fixed pointwise by the chosen permutation subgroup within the global singlets and assumes tensor qubits and flagged losses. It supplies neither a derivation of that tensor structure from a direct sum nor a physical dynamics selecting this code. It rules out a general inference from two-loss protection to local singlet constraints. No priority claim is made.
