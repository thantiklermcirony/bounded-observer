# From exchanged loops to a calibrated return

**R161 · An exact preparation bound and an operational limitation**

[Main paper](README.md) · [Independent calculations](loops.py) · [Results](loops.txt)

Can a detector give each occupied direction the same weight when the source heavily favours a few of them? Yes, with independent copies and coherent control of permutations. There is an exact price for preparing a particular reference this way. The cost can grow without bound even in a two-dimensional space.

## 1. Which trace is being read?

The [One Law definition](https://github.com/thantiklermcirony/bounded-observer/blob/ffd108ac45eb369673b9b77d527885f00a60d45e/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L107) asks positivity of exchange experiments at every finite size. Its [one-observer theorem](https://github.com/thantiklermcirony/bounded-observer/blob/ffd108ac45eb369673b9b77d527885f00a60d45e/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257) represents loop values as ordinary finite matrix traces. In a nonempty representation the identity has value $W(1)>0$ equal to the dimension. A unitary loop $U$ then has a mathematical return score $|W(U)/W(1)|^2$.

If calibrated complex loop values are already data, this division solves the reading problem. An instrument with a supply of systems in one unknown state has less access. Positivity of a formal exchange sum does not build a permutation device.

Here is the extra experiment. Take independent copies of a density matrix $\rho$ of rank $r$, supported on a plane $S$ in dimension $d$. Let $P$ project onto $S$. No eigenbasis or equality of the positive eigenvalues $p_i$ is required. Assume the apparatus can perform collective quantum operations specified below, including coherent exchange of labelled slots. The target is

$$
s_S(U)=|\mathrm{Tr}(PUP)/r|^2.
$$

This equals the One Law score if $S$ is the represented space and the supplied evolution is that loop. If $S$ is smaller, this experiment sees a compression. For instance a source confined to the first of two basis states gives the same return for $I$ and $\mathrm{diag}(1,-1)$. The full scores are one and zero. A larger ambient dimension can also represent repeated copies. Connecting the source to the particular loop representation requires evidence.

## 2. The reference

Write $D_S$ for the normalized alternating product of any orthonormal basis of $S$. The choice of basis changes only its phase. Its one-slot reduced state is $P/r$, by expansion in the basis. For the projection $A_r$ onto antisymmetric states of $r$ slots,

$$
A_r\rho^{\otimes r}A_r=\left(\prod_i p_i\right)|D_S\rangle\langle D_S| .
$$

Only products with all directions distinct survive. There are $r!$ orderings and each has squared overlap $1/r!$. Thus a successful projection prepares a uniform marginal from a possibly very uneven source. This is the alternating sum over exchanged paths divided by $r!$, implemented here as a quantum operation.

Act on one slot with $U$. The squared overlap with the initial reference is exactly $s_S(U)$. When $U$ preserves $S$, testing alternation again suffices. If it can leak out of $S$, the alternating space in the ambient system can be larger. At rank two, exchanging one occupied direction with an unused one gives true overlap $1/4$ and alternating probability $1/2$.

For a leakage-safe experiment prepare two successful references in independent batches. Apply $U$ to the first slot of one reference and measure the swap of the two entire registers. Its mean sign is $s_S(U)$ since the swap expectation on a product of unit vectors is their squared overlap. This uses only one call to $U$. The other registers must stay coherent. The same measurement with a channel gives the probability of projecting the evolved joint state onto the original reference.

## 3. Exact optimum for an unknown support

The following is a calibration result for **preparing the determinant reference**. A procedure tailored to one known loop could avoid preparing it.

Fix $`1\le r<d`$ and positive spectrum $p_1,\ldots,p_r$. A device gets $m\ge1$ independent copies and knows $r,d$. It may know the spectrum. The support and the eigenbasis are unknown. Compare arbitrary quantum operations with fixed ancillary resources independent of this orientation. Write $H$ for the number of rows in the Young diagram from weak Schur sampling on these $m$ copies.

* The largest guaranteed probability of heralding the exact pure state $D_S$ is $\Pr(H=r)$.
* Without failure flags, the maximum worst-orientation fidelity, defined here as the expected overlap with the **projector** onto $D_S$, is

```math
F_*=\mathbb E\left[\binom{d-H}{r-H}^{-1}\right].
```

The formulas use established preparation and sampling ingredients. [Bene Watts et al., Section 4.2](https://arxiv.org/pdf/2610.06737#page=19) use Schur sampling for antisymmetrization. [O'Donnell and Wright, Sections 2 and 6](https://arxiv.org/pdf/1501.05028#page=56) connect rank testing with a random word. We give the argument for the finite orientation bounds here. No priority claim is made.

### Construction

In the Schur–Weyl decomposition of $m$ tensor factors, each diagram $\lambda$ labels an irreducible product of a unitary-group representation and a permutation representation. Only diagrams with at most $r$ rows occur in $S^{\otimes m}$. For a diagram of height $h$, one can extract $h$ alternating slots by operations in the permutation algebra. Here are details giving a possibly expensive implementation.

For each $h$-subset $J$ of slots let $A_J$ alternate those slots. Set $K=\sum_J A_J$. It is central in the permutation algebra since conjugation permutes the subsets. On a diagram of height $h$ it is a positive scalar $k_\lambda$. Indeed the first column has length $h$, and a column-antisymmetrized Young polytabloid in that representation is nonzero and alternating on that column. Equivalently the branching rule allows removal of boxes down to the single column of length $h$. On diagrams with fewer rows no such column is reachable by removal. Conditional on $\lambda$, the operators $A_J/\sqrt{k_\lambda}$ constitute a complete measurement because their adjoint products sum to the identity on that block. Keep the indicated slots and discard the rest. Their state is supported on $\bigwedge^h S$. At $h=r$ the state is exactly $D_S$.

To fill the remaining $r-h$ slots for a deterministic output, take an ambient orthonormal basis and exterior products $e_J$ of $r-h$ distinct basis vectors. Use the channel with Kraus operators

$$
v\longmapsto\binom{d-h}{r-h}^{-1/2} e_J\wedge v .
$$

Use the convention that exterior products of distinct orthonormal vectors have norm one. Each basis $h$-tuple admits exactly $\binom{d-h}{r-h}$ disjoint choices. Distinct surviving tuples under one operator stay orthogonal. This proves trace preservation. The sum over $J$ is independent of the chosen basis by unitary mixing of the Kraus operators. In a basis adapted to $S$, each basis $h$-tuple in $S$ has just one complementary tuple giving the determinant, and distinct tuples have different complements. This gives fidelity $1/\binom{d-h}{r-h}$ for every state on $\bigwedge^h S$.

### Why a general device cannot improve the guarantee

Choose a uniformly random support $S$, then a uniformly random eigenbasis within it. A worst-case guarantee cannot exceed this average. Conditional on $S$, the averaged input is a mixture of normalized Schur projectors on $S^{\otimes m}$, by invariance under both the unitary group of $S$ and slot permutations. The weights are the weak Schur probabilities, independent of $S$. This identity concerns the input density matrix itself, so the competing device need not perform a Schur measurement.

In the component of height $h$, sample a uniformly random $h$-plane $L$ in $S$ and give the device the normalized projector for the **same diagram** on $L^{\otimes m}$. Averaging this state over $L$ reproduces the normalized projector for $S$. Indeed it lies entirely in that component, has trace one, and the average has both invariances just used. Even giving the device the name of $L$ cannot hurt it.

Conditional on $L$, the remaining choice of $S$ is a uniform $(r-h)$-plane in $L^\perp$ adjoined to $L$. The input now depends on $L$ alone. The target projector averaged over these completions is the normalized projector onto

$$
D_L\wedge \bigwedge^{r-h} L^\perp .
$$

To see this, independent basis phases on $L^\perp$ kill the off-diagonal entries and basis permutations equalize the diagonal entries. The largest eigenvalue is $1/\binom{d-h}{r-h}$. No output based on this input can exceed that conditional mean fidelity. Summing proves the deterministic bound.

For a success branch, multiply the same bound by the branch's success probability conditional on $L$ and the diagram. If success must be exact for every orientation, the total unnormalized fidelity equals total success. Every component with $`h<r`$ has a strict loss factor and contributes nonnegative loss. Such components must have zero average success. This bounds guaranteed success by $\Pr(H=r)$. The construction attains it. If $r=d$ and the whole space is known, a general device can prepare its determinant directly.

## 4. Prices and the missing rank

By the Schur sampling and Robinson–Schensted–Knuth correspondence, $H$ has the law of the longest strictly decreasing subsequence in a length-$`m`$ word of independent letters of probabilities $p_i$. Height $r$ occurs exactly if the word contains $r,r-1,\ldots,1$ in that order, allowing gaps. Taking each first available match is optimal. Successive waiting times are independent geometric variables counting the successful draw, so

$$
\Pr(H=r)=\Pr(T\le m),\qquad T=\sum_i \mathrm{Geom}(p_i),\qquad
\mu=\mathbb E T=\sum_i 1/p_i.
$$

For six equally weighted directions the direct six-copy filter succeeds once in 46,656 trials on average. The collective 36-copy operation succeeds with probability 0.569124, rising to 0.986628 at 72 copies. These are copy counts. No efficient gate count follows from the construction.

For $`p_*=\min_i p_i`$ and $`t=p_*/2`$, the geometric generating function gives

$$
\mathbb E e^{tT}=\prod_i[1-(1-e^{-t})/p_i]^{-1}\le e^{2t\mu}.
$$

Each subtracted quantity lies in $[0,1/2]$, where $-\log(1-x)\le2x$. Thus $`m\ge2\mu+2\log(1/\delta)/p_*`$ suffices for success at least $1-\delta$. Conversely $\mathbb E e^{-T/m}=\prod_i[1+(e^{1/m}-1)/p_i]^{-1}\le1/(1+\mu/m)$. Consequently $\Pr(H=r)\le e/(1+\mu/m)$. Since $`F_*\le(1+\Pr(H=r))/2`$, any fixed fidelity strictly above one half requires order $\mu$ copies up to constant factors. Even the best deterministic device pays for weakly occupied directions in this task.

If $r$ is unknown but $p_i\ge p>0$ is promised for every occupied direction, use $2d/p+2\log(1/\delta)/p$ copies rounded up. Extract $H$ alternating slots without filling. With probability at least $1-\delta$ the observed height is the actual rank and the extracted state is correct. For two independent batches the failure probability is at most $2\delta$. A known upper bound on rank can replace $d$ here.

Without a floor there is no uniformly reliable finite rank test. Compare a pure source and a mixture putting probability $\epsilon$ on a second orthogonal direction. In $m$ copies the trace distance is $1-(1-\epsilon)^m$. Their optimal equal-prior distinction tends to a coin flip as $\epsilon$ tends to zero at fixed $m$. A fixed phase reversal on the second direction gives squared normalized traces one and zero on the two supports. This is an obstruction even to direct reading from the source and that fixed operation when the rank is unknown.

The price paid here is independent copies, control of exchange, a source that covers the intended sector, and either knowledge of its rank or a quantitative promise. The One Law gives the trace representation. Which of these operations an internal observer can actually perform remains physical input.


## 5. When one successful preparation is enough

If each tested $U$ preserves $S$ and can be reversed, the detector can reuse one successful reference. The following applies the alternating measurement method of [Farhi et al., p. 8](https://arxiv.org/pdf/0912.3823#page=8) to the determinant. It requires projective readouts that preserve coherence within each outcome subspace.

Within $S^{\otimes r}$ the alternating projector $P_0=A_r$ has rank one. Write $Q=U_1^\dagger P_0 U_1$ for its conjugate by evolution of the first slot. Starting on the reference, with initial sign yes, test $Q,P_0,Q,P_0,\ldots$. The squared overlap of their lines is $s=s_S(U)$. All states remain in the span of the two lines. In that plane after either outcome, the probability of the **same** outcome on the next test is $s$, even after conditioning on the entire history. Thus the successive agreement indicators are independent bits of mean $s$ at a fixed setting. At $s=1$ the line is common and every test succeeds. At $s=0$ the signs alternate.

To change settings after one recorded $Q$ bit, test $P_0$. A yes restores the reference. Otherwise repeat the pair $Q,P_0$ until restoration. Put $b=2s(1-s)$. The first pair fails to restore with probability $b$ because the two transitions must include exactly one change. After a failure each additional pair restores with probability $b$ by the same calculation. The expected number of extra pairs is one for $`0<s<1`$ and zero at the endpoints. The probability of needing more than $L$ extra pairs is

$$
b(1-b)^L\le 1/(L+1).
$$

Sum the first $L+1$ terms of the geometric distribution for the bound. Keep the first answer regardless of the time taken to recover. Selecting only fast restorations can bias the answer. If a trial times out, use a fresh successful batch before the next trial or account for the missing trials. This construction removes a repeated preparation cost at the price of a reversible evolution, a controllable projection and a variable waiting time. Leakage out of $S$ invalidates the two-line argument.

Run **python -B loops.py**. The [replay](loops.txt) compares exact sparse ranks of alternating subspaces with word counts, checks the waiting time law, tests the extension channel on rotated subspaces, illustrates leakage and tests the repeat-use identities. The orientation argument is a written proof. No device measurements are reported.
