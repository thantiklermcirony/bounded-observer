# A test built from four shared pieces of a journey

**Daniel John Murray · Bounded Observer R410 · 30 December 2026 · Mathematical draft for review**

[Why timing matters](Blind.md) · [A qubit application](Interval.md) · [Checks](routes.py) · [Transcript](routes.txt)

## 1. What we keep from a clock

Suppose a laboratory can assemble an experiment from a first part $x$ and a second part $y$. Each part can be selected separately and repeated with another partner. The result is a real number in expectation. Write $K(x,y)$ for the difference in signed means between a device and a reference. New launches are independent conditional on the chosen parts. The reference may be a known model or another apparatus with the same interface.

The observer has access to two sampling laws $\mu,\nu$ for the parts. No coordinates, distance, direction or commutative composition are needed. Suppose the difference factors through at most $m$ real or complex coordinates,
$$
 K(x,y)=\sum_{j=1}^m f_j(x)g_j(y)
$$
with square-integrable factors. The equality must hold on the comparisons of interest, including correlated choices, rather than just almost everywhere under independent sampling. For example a sequence of finite quantum channels has this form. The first part prepares a matrix, the second supplies an effect and the mean is their trace pairing. A quantum memory of dimension $D$ at the cut contributes at most $D^2$ coordinates. Subtracting two devices adds their bounds. The cut must count **everything persistent** on which the continuation depends, including any retained labels or clocks. Extra hidden information transferred outside it can invalidate the bound.

**Two ways to sample.** Independent parts are easy to draw. A particular question may instead need highly correlated parts. To return to a starting point, for instance, the second part might have to undo the first exactly. Independent draws from a continuum then have zero probability of giving a return.

A comparison of interest is described by a joint probability law $\pi$ on pairs. Its two marginals obey $\pi_X\le c_X\mu$, $\pi_Y\le c_Y\nu$ as measures. We impose no upper bound on the joint density. The law may be concentrated on a graph. We want to bound the mean discrepancy under this law.

## 2. The inequality

Draw $X,X'$ independently from $\mu$ and $Y,Y'$ independently from $\nu$, all four variables independent. Define

```math
 Q=\mathbb E\,K(X,Y)^2,\qquad
 R=\mathbb E\,K(X,Y)K(X,Y')K(X',Y')K(X',Y).
```

The second experiment forms a rectangle of four crossed combinations. For real kernels,

```math
 \boxed{\quad
 \left|\mathbb E_\pi K\right|
 \le\sqrt{c_Xc_Y}\min\{\sqrt{mQ},\ m^{3/4} R^{1/4}\}.\quad} \tag{1}
```

In particular $R\ge0$. If $K$ has one value on a prescribed family of coupled routes, (1) bounds that value. Otherwise it bounds the mean under each permitted coupling. It need not control a single exceptional pair whose marginals violate the premise.

**Proof.** Restrict each factor space to the span in the two $L^2$ spaces and choose orthonormal bases. Finite-dimensional singular value decomposition gives $K=\sum_{j=1}^r s_j u_j v_j$ with $r\le m$, $s_j>0$ and real orthonormal left and right families. Complex factors of a real kernel give the same rank bound by complexification of the real operator. The representation remains valid for $\pi$: the only possible failures when replacing a finite list of factors by basis combinations occur on a finite union of marginal null sets. With an initially complex factorization, take real and imaginary parts for this marginal-null-set argument before reducing to the true rank. A change on an arbitrary null subset of the product would not be justified.

Expanding under independent sampling and integrating at each vertex gives
$$
 Q=\sum_j s_j^2,\qquad R=\sum_j s_j^4.
$$
For each $j$, Cauchy–Schwarz under $\pi$ gives
$|\mathbb E_\pi u_j(X)v_j(Y)|\le\sqrt{c_Xc_Y}$.
Sum and apply the two power-mean inequalities $\sum s_j\le\sqrt{m\sum s_j^2}$ and $(\sum s_j)^4\le m^3\sum s_j^4$. This proves (1). The argument is unchanged when some factors are linearly dependent or the whole discrepancy is zero.

**Sharpness as a rank statement.** For $m$ equally probable labels take $K(x,y)=1$ on equality and zero otherwise, and couple identical labels. Then $c_X=c_Y=1$, the requested mean is one, $Q=1/m$ and $R=1/m^3$. This is a classical equality test with a memory of $m$ distinguishable states. It attains both bounds. There is no dimension-independent version with a right-hand side tending to zero with $Q$ or $R$ over this class.

**Robustness.** More generally suppose the actual discrepancy has uniform error at most $\zeta$ from a rank-$`m`$ representation on the product and comparison pairs. Then

```math
 |\mathbb E_\pi K|\le\zeta+
 \sqrt{c_Xc_Y}\min\{\sqrt m(\sqrt Q+\zeta),\
 m^{3/4}(R^{1/4}+\zeta)\}.
```

Indeed the Hilbert–Schmidt norm of the perturbation operator is at most $\zeta$ on a probability space and dominates its Schatten four-norm. Use the triangle inequalities for those norms and bound the mean perturbation separately. An error bound only on an independently sampled average would leave the correlated question open.

## 3. A consequence of the founding law

For a finite list of journeys $a_i$, including possible repetitions, let $`G_{ij}=W(a_i^*a_j)`$ and $n=W(1)$. The One Law, with all its complex and exchange premises, gives a representation by matrices of size $n$ with ordinary trace. Stack their entries into columns of $A$. Then $G=A^\dagger A$ has rank at most $n^2$ and

```math
 (\mathrm{Re}\,\mathrm{Tr}\,G)^4 \le n^6 \mathrm{Re}\,\mathrm{Tr}(G^4).
```

This statement is proved directly from the published Law in [Lean](Routes.lean), theorem **Routes410.oneLawReturnTest**. The right side includes the phases of all products $G_{ij}G_{jk}G_{kl}G_{li}$. Substituting transition probabilities for complex returns is unjustified. The trace inequality uses power means twice on the nonnegative eigenvalues. Equality for a nonzero list requires $n^2$ equal positive eigenvalues. A list of matrix units in the full matrix monoid attains it.

**When four-way comparisons buy reconstruction.** For $n>0$, if

```math
 (\mathrm{Tr}\,G)^4>(n^2-1)^3\mathrm{Tr}(G^4),
```

the list must span the entire matrix space. Otherwise apply the same inequality with the smaller rank. This is sufficient, with possibly substantial slack for an ill-conditioned basis. Select independent columns, indexed by $J$, and obtain $G_J$ by restricting both indices. In this basis left multiplication by $g$ has matrix

```math
 G_J^{-1}B_g,\qquad (B_g)_{ij}=W(a_i^*g a_j),\quad i,j\in J.
```

Indeed these are the inner products against the basis after multiplication. The coordinates of the identity are $`G_J^{-1}(W(a_i^*))_{i\in J}`$. Multiply the corresponding matrices in word order and apply the row $`(W(a_i))_{i\in J}`$ to recover the trace of any product of the calibrated generators. This argument needs exact data, access to the indicated mixed returns and the law for all words. Passing the displayed inequality on a sample does not prove that law. The reconstruction and strict threshold are written consequences.

## 4. Relation to earlier mathematics

The rank argument uses ordinary frame and Schatten norm methods. See [Geometry of the Welch Bounds](https://arxiv.org/abs/0909.0206), [Hatami on graph norms and even cycles](https://arxiv.org/abs/0806.0047) and [spectral methods for weighted automata](https://arxiv.org/abs/2102.06860) for related constructions. Our question concerns how to arrange comparisons under a restriction on what survives the cut. The [time experiment](Interval.md) uses the same four-corner identity with a coupling supported on a line. No priority claim is made for the underlying linear algebra.
