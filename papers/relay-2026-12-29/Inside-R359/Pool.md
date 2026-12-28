# One joint score for two readers

**R359 · Population bound with unknown preparations**

[Simultaneous supply](Batch.md) · [Full conditional covariance](Joint.md)

Averaging the answers can hide a correlation. The example at population ratio 80 in [Joint](Joint.md) shows exactly that. At smaller ratios a single pooled score on each pair of routes can still rule out independence near the prescribed local tables. It uses the joint frequency of two correct answers and the two local frequencies. No estimate of each of the 144 joint cells is needed.

## 1. Inputs to the bound

Use the two simultaneous squares, product qubit preparations, fixed sharp anticommuting triples, fixed marginal channels, no selection, local product measurements and common supply of [Joint](Joint.md). The minority fraction is $1/4$. Assume a finite upper bound $K\ge33$ on the ratio of the largest to smallest supply population. For each fixed route pair sample the label and question independently and uniformly at each position, independently of the apparatus. Neither question can influence delivery. The apparatus receives the prepared states without additional label information.

For each local route use the prescribed signed permutation $O$, the matrix $S$ of tetrahedral signs and the three-by-four table $E$ of actual sign expectations. Define

```math
M=(\sqrt3/4)ES^T,\qquad P=O^TM,\qquad
\mathrm{sym}\,P=(P+P^T)/2.
```

Use $q=5/6$. Suppose **all eight local routes** satisfy

```math
\|\mathrm{sym}\,P-qI\|_F\le D<q .
```

The full Frobenius distance $`\|P-qI\|_F`$ also suffices. These are conditions on the population tables. A finite design needs a separate allowance for estimating them. The argument only needs six symmetric contrast entries per route. The quantity $D$ is measured in matrix units, not individual probability errors.

Let $M_1,M_2$ now denote the two binary indicators of matching the prescribed signs on a trial. Set

$$
c=(1+1/\sqrt3)/2,\quad L_i=3\sqrt3(c-M_i),\quad
\alpha=9/(K-9),\quad \beta=(K-9)/(K+15).
$$

For any fixed $\lambda\ge\alpha$, use the score

$$
V=\mathbb E[L_1L_2+\lambda(L_1+L_2)].
$$

In terms of the pooled match probabilities $p_1,p_2$ and the probability $p_{11}$ of two matches, this is

```math
27[p_{11}-c(p_1+p_2)+c^2]+3\sqrt3\,\lambda(2c-p_1-p_2).
```

**At least one of the sixteen route pairs satisfies**

$$
V\ \ge\ \lambda(1-\beta-3q/2+D)
+3\left[\frac{(\alpha\beta+\lambda q/2)\lambda^2(q-D)^2}{4}\right]^{1/3}.
$$

If the two positions were independent and both local tables were exactly on target, $V$ would equal $1/16+\lambda/2$. At $K=33,\lambda=3/8$ this is $0.25$. With $D=0.20$ the bound is above $0.3014$, and with $D=0.25$ it is above $0.2931$. These examples compare the whole score against one specified alternative. Changing the local means also changes the score. For fixed observed population means $\ell_i=\mathbb E L_i$, the pooled covariance of the match indicators is exactly $[V-\lambda(\ell_1+\ell_2)-\ell_1\ell_2]/27$.

## 2. What averaging actually measures

Write the four input Bloch columns as $A S/\sqrt3+r\mathbf1^T$. Centering gives $`\|A\|_F^2\le3`$. The reader's three expectations on an input with Bloch vector $v$ are $Tv+b$ with $`\|T\|_{\rm op}\le1`$. Hence $M=TA$. Positive definiteness of $`\mathrm{sym}\,P`$ implies $\det P>0$ by interpolation to identity without crossing a singular matrix. In particular $A,T$ are invertible. The product of the signs of $\det T$ on each square is negative in majority coordinates. Choose one negative route on each square. On those two routes the favourable sectors are the minorities.

Use the normalized joint Choi state as in [Joint](Joint.md). On one position the averaged score $L$ corresponds to the operator

```math
\mathcal L=\frac12\left(3I-\sum_{ij}(OA^T)_{ij}\,\sigma_j^T\otimes\gamma_i\right).
```

Indeed, the sign for label $p$ and question $i$ is $`(Os_p)_i`$. Weight the output sign by this entry and use $2\rho_p^T$ on the input reference. The row sums vanish, eliminating the identity and the centroid. The remaining coefficient matrix follows from $SS^T=4I$. Thus $`\ell=\mathbb E L=(3-\mathrm{tr}\,P)/2`$. Independent settings, product inputs and product readouts give the same correspondence for $\mathbb E[L_1L_2]$ with $\mathcal L_1\mathcal L_2$. A single observed $L$ may be negative even though $\mathcal L$ is positive.

Write the singular values of $A$ as $a_1\ge a_2\ge a_3>0$. The largest eigenvalue of the sum of Pauli products in $\mathcal L$ is $a_1+a_2+a_3$ on a favourable copy and $a_1+a_2-a_3$ on an unfavourable copy. To see this, decompose $OA^T$ by proper rotations and a diagonal of singular values with any required reflection on the last axis. Its determinant has the sign of $\det T$. On a favourable copy the three signed Pauli products commute, square to identity and have product $+I$. The Bell basis has all four sign choices with product $+1$. On an unfavourable copy the product is $-I$ and one sign must be lost. The sum of singular values is at most three by Cauchy–Schwarz. Consequently for the favourable projector $F$,

```math
\mathcal L\ \ge\ \tfrac12(3-\|A\|_*)I+a_3(I-F)\ \ge\ a_3(I-F).
```

Here $`\|\cdot\|_*`$ is the sum of singular values. The factors at the two positions act on separate registers. Write $s,t$ for the favourable probabilities on the mixed probes and $h,n$ for the probabilities of both and neither. If the least singular values are $`a_3,a'_3`$, then $`\mathbb E[L_1L_2]\ge a_3a'_3 n`$.

## 3. How much local distortion is possible?

Write $A=UH$ in polar form with $H>0$, and put $B=H^{-1}$, $`z_i=\|B-I\|_F`$ on position $i$. Then $a_3\ge1/(1+z_i)$. Moreover

```math
\mathrm{tr}\,B-3
=\sum_j\left[(1-a_j)+\frac{(1-a_j)^2}{a_j}\right]
\ \ge\ \sum_j (a_j+a_j^2/2)(1/a_j-1)^2
\ \ge\ z_i-\tfrac12+\frac1{2(1+z_i)^2}.
```

The first inequality uses $\sum_j a_j^2\le3$. For the last, bound each $a_j$ below by $1/(1+z_i)$ and simplify. Denote the final expression by $\phi(z_i)$. It is convex on the nonnegative line.

The signed sector bound from [R358](../Inside-R358/Sector.md) gives $`\|T\|_*\le1+2s`$. In the opposite direction, $T=OPBU^T$. Hence

```math
1+2s\ \ge\ \|PB\|_*\ \ge\ \mathrm{tr}(PB)
\ \ge\ \mathrm{tr}\,P+q\phi(z_1)-D z_1.
```

Only the symmetric part of $P-qI$ contributes to its trace pairing with $B-I$. This is the reason for the local calibration condition. Thus $s\ge1-\ell_1+[q\phi(z_1)-Dz_1]/2$, with the corresponding statement for $t$.

## 4. Eliminate the hidden quantities

The two favourable projectors have rank fractions $1/4$ on their own registers. The supply ratio therefore gives $9h\le Kn$ and $h\le K/(K+15)$, since each of the other fifteen equal rank fractions has at least $h/K$ in mass. Set $d=s+t-1=h-n$. Then

$$
n\ge\alpha d,\qquad d\le\beta,\qquad
\ell_1+\ell_2\ge1-d+q\phi(z)-Dz,\qquad z=(z_1+z_2)/2.
$$

The last inequality uses convexity. Also $`a_3a'_3\ge1/(1+z)^2`$ by the arithmetic–geometric mean inequality. This yields

$$
V\ge \lambda[1+q\phi(z)-Dz]
+[\alpha/(1+z)^2-\lambda]d .
$$

For $\lambda\ge\alpha$ the coefficient of $d$ is nonpositive. Use $d\le\beta$, put $y=1+z$, and obtain

$$
V\ge\lambda(1-\beta-3q/2+D)+\lambda(q-D)y+
\frac{\alpha\beta+\lambda q/2}{y^2}.
$$

Taking half the linear term twice together with the inverse square term in the arithmetic–geometric mean inequality proves the displayed bound.

**A refinement for small calibration errors.** The least singular value of $A$ is at least $q-D$, since $`\|Av\|\ge\|Pv\|\ge v^TPv`$ on unit vectors. Therefore replace $1/y^2$ multiplying $\alpha\beta$ by $\max(1/y^2,(q-D)^2)$. The minimum of the refined expression occurs at

```math
y=\min\left\{\frac1{q-D},\left[\frac{2\alpha\beta+\lambda q}{\lambda(q-D)}\right]^{1/3}\right\}.
```

Indeed below the cutoff the unconstrained stationary point is the cube root above. Beyond the cutoff the variable part has derivative $\lambda(q-D-q/y^3)\ge0$. One may choose $\lambda$ in advance for the desired alternative. At exact tables and $K=33$, $d\le1/2$ together with $\ell_1+\ell_2=1/2$ forces $\phi(z)=0$, hence $z=0$. The sharp pooled covariance is then at least $1/216$, attained by [Batch](Batch.md).

## 5. Why the local check survives

One overall match frequency per route is insufficient, even at $K=33$. Use preparations with $A=\mathrm{diag}(1/3,b,b)$ and $b=\sqrt{13}/3$, so the tetrahedral images have unit length. Put a favourable label on a fraction $1/4$ of the available directions with probability $p$ chosen by

$$
2b+(2p-1)/3=5/2.
$$

This gives $p\approx0.64445$. On both squares independently, use the exact target rotation on that label. On a remaining unfavourable copy flip just the first target axis, a proper rotation in its convention. On a remaining favourable copy this particular reflection would be improper. Instead, for a majority-favourable route permute the labels probabilistically to give **total** favourable mass $p$, and use the exact target on all favourable copies. This is feasible because the sole bad slot can receive any mass between $(1-p)/3$ and $p$, including $1-p$. Uniform controls can implement the required mixture by a two-label unitary rotation and dephasing of the copy label. The two product supplies have joint ratio $[3p/(1-p)]^2<33$. Every pooled match frequency equals the target and the two sides are independent, but their directional contrasts differ sharply from the target.

The theorem retains the local checks and pools only the joint statistic. It does not remove the example at $K=80$ or claim the bound is sharp away from the indicated endpoint. The [trial protocol](Trial.md) derives a finite test from this bound. A [supplement for exact tables](SixtyEight.md) establishes positivity through ratio 68. No measurements or statistical confidence levels are inferred from these population calculations alone.
