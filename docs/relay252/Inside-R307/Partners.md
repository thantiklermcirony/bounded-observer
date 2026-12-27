[Reading edition](../README.md) · [R307 overview](../R307.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R307/Partners.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R307/index.html)

# Two names or two partners?

Daniel John Murray · Bounded Observer · R307 · 27 December 2026 UTC

[Guide](README.md) · [Checks](../../../papers/relay-2026-12-28/Inside-R307/partners.py) · [Results](../../../papers/relay-2026-12-28/Inside-R307/partners.txt) · [Recorded histories](Bridge.md)

Consider one new $d$-level piece $D$. Two readings each claim to identify its Bell partner. Can a change of description keep both claims?

**If a physical procedure produces two separate qubit outputs in a single run and the first has 95% Bell probability, the second has at most 46.375%.** If both descriptions achieve 95% on the same state, the corresponding operations must overlap substantially in the precise sense below. A change of name that points twice to the same system is consistent. It grants no second independent test.

## 1 · Independent outputs

Let $P,Q$ project onto the Bell vector of $D$ with outputs $A,B$ respectively, tensored with identities. This includes two decoders on disjoint inputs or one joint channel with both outputs. The two success probabilities $f,g$ are marginals of the state before either Bell test. Actual tests share $D$ and need not commute. Directly tracing the Bell half gives

$$
 PQP=d^{-2}P,\qquad QPQ=d^{-2}Q.
$$

Purify the state with an unused reference. Split its vector under $P$ and $I-P$, and use $`\|QP\|=1/d`$ and $`\|Q(I-P)\|=\sqrt{1-d^{-2}}`$. Then

$$
 g\le \left(\frac{\sqrt f}{d}+\sqrt{1-f}\sqrt{1-d^{-2}}\right)^2 .
$$

Equality is attainable. Write $c=1/d$, choose a unit vector $v$ in the range of $P$, and set $w=(Qv-c^2v)/(c\sqrt{1-c^2})$ for $d>1$. Then $w$ is a unit vector in the kernel of $P$ and $Qv,Qw$ point the same way. Use $`\sqrt f\,v+\sqrt{1-f}\,w`$. For a guaranteed first score at least $f\ge d^{-2}$ the bound is decreasing, so it still applies. At 90% for a qubit it gives 55.981% rounded up. At 100% the other score is exactly 25%.

For $m$ separate candidate outputs and weights $w_i\ge0$,

$$
 \sum_i w_i f_i\le\lambda_{\max}(M),\qquad
 M_{ii}=w_i,\quad M_{ij}=\sqrt{w_i w_j}/d \quad(i\ne j).
$$

Indeed the map $(v_i)\mapsto\sum_i\sqrt{w_i} v_i$ from the direct sum of the projector ranges has squared norm $`\|\sum_i w_iP_i\|`$. Pairwise overlaps are at most $1/d$ times the norms, giving the matrix bound. For equality use a Bell vector in each range with every idle output in state zero. These vectors have pairwise inner product $1/d$, so the Gram matrix is exactly $M$ after weighting. With equal weights the sum is at most $1+(m-1)/d$. These are instances of [singlet monogamy and optimal cloning](https://arxiv.org/abs/0901.3626). A group with access to many different pieces poses a different many-body question.

## 2 · Two descriptions on one system

Let $A,B$ now be unital star representations of the $d$-dimensional system's full matrix algebra on a common finite physical register $K$ separate from $D$. For Weyl unitaries $U$ on $D$ use the projections

$$
 P=d^{-2}\sum_U\overline U\otimes A(U),\qquad
 Q=d^{-2}\sum_U\overline U\otimes B(U).
$$

The bar denotes entrywise conjugation. This is the standard Bell projection identity, following from Hilbert–Schmidt orthogonality of the Weyl basis. Define $`\epsilon=\max_{U,V}\|[A(U),B(V)]\|_{\rm op}`$. Then

```math
 \|PQ\|^2\le d^{-2}+(1-d^{-2})^2\epsilon .
```

For $V\ne I$, $P(\overline V\otimes I)P=0$ by tracelessness. In $P(\overline V\otimes B(V))P$ move $B(V)$ through the last projection. The commuting part vanishes and the commutator costs at most $(1-d^{-2})\epsilon$ since the identity term of $P$ commutes. Average over $V$, keeping the identity term. Use $`\|PQP\|=\|PQ\|^2`$.

Conversely $`\|PQ\|\ge\sqrt{fg}-\sqrt{(1-f)(1-g)}`$. For positive probabilities normalize the two projected vectors. Their components along the original state have lengths $\sqrt f,\sqrt g$ with positive sign. The perpendicular components can cancel at most the second term by Cauchy–Schwarz. A zero probability is trivial. Thus two 95% qubit claims on one state force $\epsilon\ge224/225$ in operator norm. This lower bound concerns the specified representations. Arbitrary state-dependent prescriptions need a separate common-domain test.

Transferring the recovered output by a swap can make a later reading refer to the same partner. The old location no longer holds it. None of this can change a record that stayed outside. See the [partial pointer calculation](Bridge.md) for the restriction on a sequence of records.

## 3 · What can be measured by exchange

Use the notation of [Typical §1](Typical.md). Put

```math
 p_k(x)=x\sum_{j=0}^{k-1}\binom{2j}{j}4^{-j}(1-x)^j,\qquad
 P_k=\mathrm{Tr}\,p_k(\rho)\,T(p_k(\rho)).
```

On $[0,1]$, $p_k$ increases pointwise to the square root by the binomial series, including zero by inspection. Positivity of $T$ and of traces of products of two positive matrices gives $P_k\le P$. Orthogonal projection contracts Hilbert–Schmidt distance, and $(\sqrt x-p_k(x))^2\le x-p_k(x)^2$. Hence

```math
 P_k\le F_*\le \min(1,\sqrt{P_k}+\sqrt{1-\mathrm{Tr}\,p_k(\rho)^2}) .
```

The inputs here are polynomial traces. To obtain $`\mathrm{Tr}\,\rho^i U\rho^j U^\dagger`$, take a cyclic permutation on $i+j$ independent copies with the two indicated matrix insertions at the block boundaries. Contracting indices along the cycle gives the trace. A coherent control with two readout phases gives its real and imaginary parts. The other traces need no insertions. For a pure global state one can also replace a cycle on $DE$ by the inverse cycle on $H$ in expectation with the same $D$ insertions placed before that cycle, since a simultaneous cycle of all systems fixes identical copies. Thus no operation on $E$ is required if $D,H$ are available together.

This last identity follows by writing $C_{DE}=C_{H}^{-1}C_{\rm all}$ with the simultaneous permutation rightmost. The proof needs identical independent preparations and suitable control. Sampling noise and alternating polynomial coefficients can make high degrees expensive. Even exact moments in this test converge to the interval $[P,\sqrt P]$. A sharper answer for a particular state can require the [decoder witnesses](Witness.md). The replay computes the polynomial tests by eigenvalues for a small example. It simulates no laboratory data.
