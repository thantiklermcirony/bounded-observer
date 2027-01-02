# How fast can the doors themselves generate the probes?

**R569 · Response to the third reader's internal synthesis question**  
[What probes must match](../Draft-R567/Probes.md) · [Ordinary return gap](Decay.md) · [One-copy construction](Blank.md) · [Finite comparison](synthesis.py) · [Output](synthesis.txt)

The reader suggested a telescoping lower bound, saw a quadratic gap at fixed size and found rapid population transfer using a repeated eigenphase. Those are distinct tests. Here is an analytical speed separation for an entire moment operator that requires no repeated eigenphase. It is a fixed-dimension theorem. We give separate bounds for growing dimension.

## 1. Hypotheses and result

Use relative trips $V_j(\epsilon)=D_j+O(\epsilon)$ and inverses at one home site, with $D_j$ simultaneous diagonal unitaries. The common right factor of five physical doors is removed in these trips. Let $q\ge2$ and the desired positive moment order $t$ be fixed. Suppose

1. The $q(q-1)$ ordered ratios of distinct entries of $D_1$ are all distinct and none is one.
2. The loop $C=V_1 V_2 V_1^\dagger V_2^\dagger$ has $C=I+i\epsilon H+O(\epsilon^2)$ with $H$ Hermitian and every off-diagonal entry nonzero.

Both are generic in a smooth perturbation with continuously distributed phases and full-dimensional first derivatives. For example with $V_1=D_1$ and $V_2=e^{i\epsilon B}D_2$, $H=D_1 B D_1^\dagger-B$. This exhibits that each nonvanishing condition excludes only a proper linear subspace in the derivatives. The result concerns sufficiently small positive $\epsilon$, without a claim for every perturbation size.

For each word $W$ let $\mathcal R_t(W)$ conjugate by $W^{\otimes t}$ on matrices. Write $P_t$ for the Haar average, the orthogonal projector onto the common invariant space. A distribution on words has exact unitary moment $t$ if its mean equals $P_t$. This implies the correct pure-state probe moment for every initial vector. The converse need not hold. Testing only the symmetric tensor subspace tests less.

| Procedure | Result at fixed $q,t$ |
| --- | --- |
| Lazy independent elementary trips and reversals | Gap $\Theta(\epsilon^2)$ to the invariant space |
| Coherent repeated commutator words | A fixed moment contraction in $\Theta(\epsilon^{-1})$ calls |
| Calibrated finite list with positive weights | Exact moment $t$ with maximum word length $\Theta(\epsilon^{-1})$ |

Costs concern paths, allowing independent random selection with prescribed probabilities and ignoring calibration, precision of real weights and the cost of reading the probe. Constants can depend very strongly on $q,t,D_j,H$.

## 2. Why the whole moment space moves

Let $d\mathcal R_t(H)$ denote the derivative at zero of $\mathcal R_t(e^{isH})$. For $r=0,\ldots,q(q-1)-1$ put $H_r=D_1^r H D_1^{-r}$. The diagonal of $H$ is zero by differentiating the commutator at a commuting pair in the common eigenbasis. On the ordered off-diagonal coordinates the coefficient matrix of this list is a Vandermonde matrix times a nonsingular diagonal matrix. Thus the real span is the full Hermitian off-diagonal space. One can use real coefficients because complex linear independence already gives real independence in the Hermitian space of that real dimension. The skew generators and their brackets include all traceless diagonal directions, from the two quadratures of each pair. Their exponentials generate a dense subgroup of $SU(q)$ by the product and commutator formulas. Scalar phases act trivially in $\mathcal R_t$.

Consequently the simultaneous kernel of $d\mathcal R_t(H_r)$ is exactly the range of $P_t$. On its orthogonal complement the sum of the squared derivative norms has a positive minimum on the unit sphere by compactness.

**Elementary diffusion.** Conjugate $C$ by $V_1^r$ to get $C_r=I+i\epsilon H_r+O(\epsilon^2)$. Thus uniformly on the complementary unit sphere

```math
 \sum_r\|(\mathcal R_t(C_r)-I)X\|_F^2\ge c\epsilon^2.
```

For any word of bounded length its displacement on $X$ is bounded by the sum of the individual letter displacements on that same $X$, by telescoping from identity with unitary prefixes. Inverses have equal displacement. Hence the lazy walk assigning fixed positive symmetric weights to the elementary trips and inverses and at least half to identity has energy at least $c'\epsilon^2$ on the complement. Its spectrum is nonnegative. For the reverse bound take $X$ the projector onto $e_1^{\otimes t}$ minus its Haar average and normalize. The numerator is nonzero by permutations and each elementary displacement is $O(\epsilon)$. The variational principle gives the asserted gap. Consequently a contraction to fixed tolerance in $(0,1)$ takes order $\epsilon^{-2}$ steps. A lazy walk with an eigenvalue strictly between zero and one **never** equals the Haar moment exactly after any finite power. The same gap proof restricts to matrices on the symmetric power.

**Coherent words.** For a sufficiently small fixed $u>0$, the common fixed space of $\mathcal R_t(e^{iuH_r})$ is precisely the derivative kernel. Take $u$ small enough that no nonzero eigenfrequency times $u$ reaches $2\pi$. Now

$$
 C_r^{\lfloor u/\epsilon\rfloor}\to e^{iuH_r}.
$$

This follows from the first-order expansion and telescoping. Lazy symmetric averaging over these long words has a fixed positive gap by finite-dimensional continuity. Repeating this average gives error $\le\delta$ in moment operator norm at cost $O(\epsilon^{-1}\log(2/\delta))$. This achieves a fixed contraction for the whole moment operator, far more than a single population transfer.

## 3. Exact finite moments with calibrated weights

The distinction between a limiting walk and a finite design matters. For the usual moment question see [Gross, Audenaert and Eisert](https://arxiv.org/abs/quant-ph/0611002). We allow unequal positive weights.

Take the real span of the centered moment matrices $\mathcal R_t(W)-P_t$ for all unitaries $W$. Every unit real linear functional on this span is positive on some centered moment. Otherwise its continuous values would be nonpositive and have Haar integral zero, forcing them all to vanish by full support. Compactness of the dual unit sphere gives a finite list for which the maximum in every direction is at least some $\kappa>0$. The convex hull thus contains a ball of radius $\kappa$ about zero within this span by separation. It still contains zero after any perturbations by less than $\kappa/2$ within the span.

Approximate each of those finitely many target moments to within $\kappa/4$ by finite products of the limiting rotations $e^{iuH_r}$ with individually chosen real times $u$, using the generation argument above. Approximate each rotation by an integer power of its corresponding $C_r$, allowing inverses. For sufficiently small $\epsilon$ the further error is less than $\kappa/4$ for every list member, at total length $O(\epsilon^{-1})$ per word. Their exact centered moment matrices are still in the same span. The ball argument gives a positive weighting after dropping zero coefficients. It matches the Haar moment exactly. The weights can depend on the actual tuple. We have neither a uniform bound on their precision nor a uniform count of words as $q$ increases.

For the lower bound use the same unit vector $X$ as for diffusion. A word of length $l$ displaces it by at most $C l\epsilon$. Thus a mixture giving any fixed contraction on this subspace requires mean length $\Omega(\epsilon^{-1})$, even allowing variable lengths. For a pure seed in a common eigenstate the third reader's direct telescope gives

```math
 \sqrt{1-|\langle e_1,W e_1\rangle|^2}
 \le l\max_j\|V_j-D_j\|_{\rm op}.
```

A state design must already have mean survival $1/q$ at first moment. This also requires a mean length of order at least $\epsilon^{-1}$, since the leakage probability is bounded by the leakage amplitude. This seed-specific argument does not apply to an arbitrary initial vector without checking its relation to the diagonal frame.

## 4. What carries over as the dimension grows?

* In the actual baseline model the commuting approximation error is **at most** $q^{-21+o(1)}$ in Frobenius norm with high probability. It is an upper bound and supplies no matching asymptotic formula for an individual leakage. The original certified $m$ bounds angular Fourier modes used in a proof. It does not limit total laboratory calls.
* The stronger obstruction of [Blank §2](Blank.md) applies to every unitary design of positive order. The first moment is a restriction of the $`t`$th by tensoring observables with identities. Fixed contraction requires mean length $\Omega(D)$ by the slow eigenmatrix and telescoping, with $D=q^{47.5}$ here. The compiled channel gives a matching fixed contraction at **first** moment. No dimension-independent higher-moment gap follows from that fact.
* Even for a single seed equal to a joint eigenvector of the commuting approximation, a stronger bound is available. Fix $V_1$ and its corresponding approximating eigenphase $z$. With high probability $`\|[V_1,V_j]\|_{\rm op}\le\sqrt{2S}=O(\sqrt q/D)`$ by [Decay §2](Decay.md). Thus $`\|(V_1-zI)W e_1\|\le o(1)+O(l\sqrt q/D)`$. In a first-moment state design the mean squared left side is $2-2\mathrm{Re}(\bar z\tau_q(V_1))=2+o(1)$ by angular equidistribution. Since the norm is at most two, mean length must be $\Omega(D/\sqrt q)$. The same proof tolerates a vanishing trace-norm error in the mean state.
* External mixing is one way to shorten probe preparation. A full two-design is unnecessary for the distinct [trace-pulse protocol](../Draft-R567/Pulse.md). Conversely preparation of a two-design alone supplies no measurement of an unknown expectation value.

**Open:** does the same compiled channel have a fixed gap on the complement of the permutations at second moment as $q\to\infty$? A claim about a single exact covariance for a pure probe, a uniform unitary design and a tiling of physical space would require different evidence.

The [script](synthesis.py) uses nondegenerate phases, checks the full second moment including the antisymmetric sector and solves a finite positive-weight feasibility problem. Numerical feasibility is a check on examples. The exact existence statement is the convex-hull argument.
