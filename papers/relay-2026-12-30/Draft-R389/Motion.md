# From replayable comparisons to a fixed law of motion

**Daniel John Murray · Bounded Observer · R389 · 29 December 2026 · Written proof**

[Duration theorem](Time.md) · [A three-reading obstruction](Four.md) · [R388 identification theorem](../Draft-R388/Motion.md) · [Guide](README.md)

R388 began with finite systems evolving under fixed Hamiltonians and a calibrated delay. Here we ask what the recorded comparisons would have to do for such a description to exist in the first place. The answer has two parts. **One type of repetition fixes duration. A stronger type fixes a generator for the visible motion.** Both can fail.

## 1. A specific comparison model

Take a finite nonempty list of kinds of carrier. Each uses a copy of the same finite complex space $\mathcal H$ of dimension $D$, with identified parts. At the first cut $e$, $F_i^{\alpha\beta}(e)$ is the ordinary exchange of part $i$ between carriers of kinds $\alpha,\beta$, allowing identical kinds. [R388](../Draft-R388/Parts.md) discusses how one might test the part assumption.

At each cut $x$ take a tuple $Y(x)$ of Hermitian involutions $F_i^{\alpha\beta}(x)$ on the corresponding pairs in **one common initial representation**. At this stage the functions of $x$ are arbitrary. No law transporting the operators, time coordinate, speed or spatial geometry is given. We assume a common representation for the operations through the history, independent copies and the following observation rules.

1. A pair is initially maximally mixed. Binary readings are the two spectral projections with the usual projective state update, acting in this common representation. Write $\tau$ for trace divided by dimension and $`\|A\|_2^2=\tau(A^\dagger A)`$. The squared distance of tuples is

```math
d(x,y)^2=\sum_{i,\alpha,\beta}\|F_i^{\alpha\beta}(x)-F_i^{\alpha\beta}(y)\|_2^2
=4\sum_{i,\alpha,\beta}\Pr(\text{different signs at } x,y).
```

Indeed the two-sign mean product is $\tau(F(x)F(y))$ by summing the projected probabilities.
2. Stronger comparison experiments supply the complex normalized traces
$$
\tau\left[\left(\bigotimes_{\ell=1}^{m} F_{i_\ell}^{\alpha_\ell\beta_\ell}(x_\ell)\right)P\right]
\tag{1}
$$
for every finite list, with fresh disjoint pairs and repetitions allowed. $P$ permutes **whole carriers within each kind**. This is coherent comparison access. It can require a clean control, a phase convention and arbitrarily many copies across the experiment family. In a fixed-generator realization it has the path interpretation in [R388](../Draft-R388/Motion.md). In the abstract model it is an input rule.

The [founding representation](../Draft-R373/LawPair.md) motivates trace comparisons. The assumptions about usable operations, histories, preparation and repeated trials add physical content beyond that theorem.

## 2. The equivalence

Let $X$ be a dense linear order with first cut $e$ and another cut $u>e$. Test $E_j$ by $d(x,y)\ge 1/(j+1)$ for $`x<y`$. Impose visibility and finite packing as in [Time](Time.md). Require that each tail admits an order isomorphism $p_a$ from $X$ preserving the two-reading probabilities and **all** of (1) under simultaneous replacement $x_\ell\mapsto p_a x_\ell$. Take $p_e$ as the identity.

**Then** the normalized clock $T$ from the readings is unique. There exist fixed Hermitian matrices $H_\alpha$, one per kind, such that simultaneously for every cut and label,

$$
F_i^{\alpha\beta}(x)
=e^{iT(x)J_{\alpha\beta}}F_i^{\alpha\beta}(e)e^{-iT(x)J_{\alpha\beta}},
\qquad J_{\alpha\beta}=H_\alpha\otimes I+I\otimes H_\beta. \tag{2}
$$

**Conversely**, take a nonconstant orbit of this form restricted to the nonnegative part of any dense additive subgroup of the reals containing the unit. Translations onto tails preserve all the stated tests. The orbit has bounded speed on finite intervals, so packing at fixed resolution is finite. It is nonconstant on every positive interval by translation and continuity, giving visibility. This proves equivalence within the specified model.

## 3. Why one change of frame works for every cut

Let $G=\prod_\alpha U(D)$ act on each pair by conjugation with $g_\alpha\otimes g_\beta$. Write $\rho$ for the induced orthogonal action on the real space of tuples. The contractions (1) separate the simultaneous $G$-orbits of any finite list of tuples.

Here are the details. A polynomial in entries and complex conjugates on the Hermitian inputs can be written in entries alone by interchanging indices. Each monomial is a trace against a coefficient matrix on the relevant disjoint tensor slots. Averaging over $G$ averages that coefficient into the commutant. Group the slots by kind. The Schur–Weyl commutant for each unitary factor is spanned by permutations of its slots, including when there are more slots than the dimension. Thus each averaged monomial is a linear combination of (1) with known dimension factors. Two disjoint compact orbits can be separated by a continuous invariant function, for instance distance from the first orbit. On their union approximate it uniformly by real polynomials in coordinates and average. Sufficiently close approximation still separates them. This proves the claim. Related methods appear in [Leifer, Linden and Winter](https://arxiv.org/abs/quant-ph/0308008) and [Turner and Morton](https://arxiv.org/abs/1507.03350).

Fix a replay. Every finite list admits one $g$ taking $Y(x)$ to $Y(p_a x)$ for all cuts in that list. These are closed conditions in compact $G$. The finite intersection property gives a **single** $g_a$ working on all of $X$. No compatibility of the choices $g_a$ is required.

## 4. Why the representation is continuous

[Time](Time.md) gives a unique count-calibrated duration. The tuple must be uniformly continuous in that duration. Otherwise arbitrarily short positive gaps would have chord at least some fixed $\epsilon>0$. Pull a gap back to $[e,v]$ by replay. Choose one sensitivity below $\epsilon$. For any $n$, choose such a gap of duration less than $1/n$. Concatenate $n$ copies before $u$ by replay. This contradicts finite packing at that sensitivity.

Put $`V=\mathrm{span}_{\mathbb R}\{Y(x)\}`$. The restriction $`L_{T(a)}=\rho(g_a)|_V`$ takes $V$ into itself. It is orthogonal and onto $V$ by finite dimension. Its action on the spanning set determines it independently of the lift. Additivity and injectivity of the clock imply $L_s L_t=L_{s+t}$ on the available durations. Choose a finite basis of tuples. The images of those basis vectors vary uniformly continuously with the shift, so the operators do as well. Extend to the closed positive half-line by limits and to negative times by inverses. This extension is mathematical. It makes no assumption that each added cut can actually be inspected.

A continuous orthogonal one-parameter group has $L_t=\exp(t\Omega)$ for a skew generator. Indeed the commuting normal matrices are simultaneously diagonalizable over the complex numbers. Their diagonal characters admit continuous arguments near zero, additive there by continuity and the group law. Local additivity forces linearity, extended by subdivision. Differentiating orthogonality gives skew symmetry. See also [MIT Lie groups notes](https://ocw.mit.edu/courses/18-755-lie-groups-and-lie-algebras-ii-spring-2024/mit18_755_s24_lec_full.pdf).

## 5. Lifting the motion to a Hamiltonian for each kind

An orthogonal action on the visible tuple space might appear too weak to give a Hamiltonian on the original carriers. Compactness of the frame group supplies the extra step.

Take $s_n=T(a_n)>0$ tending to zero. Pass to a subsequence with $`g_{a_n}\to g_*`$. Its limiting action is the identity on $V$. Hence $`h_n=g_{a_n}g_*^{-1}\to I`$ acts on $V$ by $L_{s_n}$. Write each component as $h_{n,\alpha}=\exp(iB_{n,\alpha})$ using the small Hermitian logarithm, with $`\|B_{n,\alpha}\|\to0`$.

On a pair the principal log of the conjugation action for sufficiently large $n$ is exactly

$$
A\longmapsto i[B_{n,\alpha}\otimes I+I\otimes B_{n,\beta},A].
$$

In eigenbases every phase difference is small enough to lie inside $(-\pi,\pi)$. The log restricts to the log on $V$, by its convergent power series near the identity. There it equals $s_n\Omega$ for all sufficiently large $n$. Pick **one** such index and put $H_\alpha=B_{n,\alpha}/s_n$. Its derivation preserves $V$ and restricts to $\Omega$. Exponentiating and acting on $Y(e)$ proves (2). The matrices $B_{n,\alpha}/s_n$ need not converge. No compatible family of logarithms was assumed.

## 6. What this explains and what it leaves out

The clock and a fixed generator for the recorded comparisons can be derived together from the two replay requirements. The input of exact homogeneity across *all* tests is powerful. A [three-reading experiment](Four.md) shows why promoting pair agreement to this stronger hypothesis is unsafe.

When comparing two descriptions, (1) aligns them by one whole-carrier frame per kind. At the first cut those frames must preserve all specified exchanges. For a single kind, the exchange on part $i$ has as its matrix slices on the first carrier the full part algebra, so the frame normalizes each such algebra. A unitary automorphism of a full matrix factor is inner on that factor. Removing the product of those inner unitaries leaves a scalar. The cross-kind exchanges then require the respective part unitaries to agree up to phase. Thus the remaining basis freedom is one shared product basis. After alignment, scalar shifts of the energies and precisely the invisible common one-body fields characterized in [R388](../Draft-R388/Motion.md) remain undetermined. The equality on dense durations extends to all times by continuity.

For the discrete case of [Time](Time.md), apply the frame argument only to the successor. Powers of one frame give the observed motion on ticks. A logarithm exists but replacing an eigenvalue by itself plus $2\pi$ per tick changes no tick record. Sparse observations lose frequencies.

The result concerns the common comparison model. It neither determines evolution on inaccessible degrees of freedom nor selects which Hamiltonian describes matter in nature. It also leaves open why real observers have reliable copies, a usable order, or the stronger replay symmetry. A [finite reader](Reader.md), [a shared irregular bell](Noise.md) and [a network of laboratories](Patches.md) address three different access assumptions.
