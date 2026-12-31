# What a finite data set could justify

**R521 · A prospective error budget**  
[Repeatability](Repeat.md) · [Shared labels](Shared.md) · [Slow switching](Slow.md)

The exact tests act on probability laws. A finite observer gets counts. These are three distinct routes for using the mathematics without rounding a small nonzero probability to zero.

## 1. A direct finite-horizon claim

Fix a target of $h$ consecutive trials. Record independent restarts of length $L+h-1$. Treat both erased comparisons as marginal tables on the same data. For each of $K$ predeclared event probabilities estimated from $B$ independent runs a simultaneous error radius at confidence at least $1-\alpha$ is

$$
u=\sqrt{\log(2K/\alpha)/(2B)}.
$$

This follows by the two-sided bounded-variable inequality and a union bound. Within-run events can be dependent. A TV distance between two $D$-cell tables is at most its estimate plus $Du$, capped at one. Insert upper bounds for both discrepancies in [Step 2](Repeat.md). This certifies proximity over the chosen horizon to **some** iid mixture. It does not identify the mixture, guarantee physical realizability of every fitted atom, or extend the horizon forever. A [separate construction](Memory.md) with a declared quantum memory bound gives a finite mixture of physical single-use laws from histogram comparisons.

## 2. Extrapolation when the predictive rank is independently bounded

Suppose rank at most $r$ is justified externally. Choose $r$ prefix and $r$ suffix words giving an invertible matrix $A_{ij}=p(u_i w_j)$. These exist with lengths below $r$ if the rank actually equals $r$ by the span argument in both directions. Selection from the data requires simultaneous coverage for every candidate or a separate pilot. Let

$$
D_0(w)=p(w)-\sum_b p(bw),\qquad
D_i(w)=p(iw)-\sum_b p(ibw)
$$

where 0 in the subscript denotes the start and $i$ ranges over letters with separate names. Each residual is a linear combination of predictive rows. Write $d$ for its row of values on the chosen suffixes. Then its coefficients on the prefix basis are $d A^{-1}$. Its sum of absolute values on **any** fixed length of suffixes is at most

```math
\sum_j |(d A^{-1})_j|p(u_j)\le \sqrt r\,\|d\|_2/\sigma_{\min}(A).
```

Use half this bound for the start comparison and half the sum over retained letters for the second comparison. For simultaneous entry radius $u$ on the raw marginal probabilities, a valid denominator is $\sigma_{\min}(\widehat A)-ru$ when positive. Bound each numerator norm by $`\|\widehat d\|_2+2\sqrt r\,u`$. Directly count each summed marginal as a single event. A missing or ill-conditioned basis can make the certificate vacuous. The exact zero test itself needs no invertible estimate.

For uniform population bounds $\sigma,\epsilon$, pass to a common weak limit in Step 2. For each $h$ the same mixture then has TV error bounded by

$$
b_h=\min\left(1,(h-1)\sigma+
\sqrt{a\epsilon/2}\sum_{j=1}^{h-1}\sqrt j\right).
$$

Its one-symbol mean is exactly $P_1$ since every conditional forecast in that construction has this mean. Thus its total component variance is at most $\sum_i[p(ii)-p(i)^2]+b_2$, using the diagonal agreement event. An ordinary iid law with parameter $P_1$ incurs at most the additional TV cost $h\sqrt{a\max(0,\sum_i[p(ii)-p(i)^2]+b_2)}/2$ by telescoping products and Cauchy–Schwarz. With estimated probabilities use an upper confidence bound for the variance expression. Slow drift can defeat any horizon-free small error promise.

## 3. Certifying the number of shared values

Assume the stable model of [Shared](Shared.md) with $m\ge2$, each setting weight at least $w>0$, and distinct marginal types on each side separated by at least $\gamma\in(0,1]$ in maximum coordinate distance. These are additional promises. Take $t=m-1$ and $D=|\mathcal X|^t+|\mathcal Y|^t$. Every positive eigenvalue of the three population Gram matrices is at least

```math
\lambda_*=\frac{w\gamma^{2t}}{4m^3 D}.
```

For a proof factor the stacked feature matrix as $F B$. Here $F$ is block diagonal with one local word column per vertex and $B$ is unsigned vertex-edge incidence. For each vertex multiply at most $t$ affine factors separating it from all same-side rivals. On distinct trial slots each factor is a centered indicator divided by a separation of at least $\gamma$. Pad by constants. Their product gives a left inverse row for that vertex with absolute entries at most $\gamma^{-t}$. Each block has at most $m$ rows in its left inverse, so the least singular value of $F$ is at least $\gamma^t/\sqrt{mD}$.

Flip signs on one vertex class to obtain oriented incidence. On a connected component with $v$ vertices, a vector of mean zero has each absolute entry at most the largest pair difference. Bound this difference by $\sqrt{v-1}$ times the square root of the sum of squared edge differences along a path, by Cauchy–Schwarz. Thus the smallest positive singular value is at least $1/v\ge1/(2m)$. The one-side incidence tables have disjoint nonempty rows, giving an even larger lower bound. Multiplication on the left by the injective $F$ preserves the kernel. Finally $G=FB\mathrm{diag}(\pi)B^\top F^\top$ dominates $w FBB^\top F^\top$. This proves the displayed bound.

Use $2t$ trials per restart and symmetrize the estimated Gram. With $K=D^2$ the operator error on all three matrices is at most $Du$ on the simultaneous confidence event. If $`Du<\lambda_*/2`$, count eigenvalues above $`\lambda_*/2`$ and apply the three-rank formula. Under an independently certified block TV error $\eta$ relative to such a model, replace $u$ by $u+\eta$. This certifies the count of the specified approximating model. It cannot establish the exact absence of a rare connecting setting in nature. The bound is conservative and can be extremely expensive. The shorter rectangular test has a distinct conditioning problem near collinear tables.
