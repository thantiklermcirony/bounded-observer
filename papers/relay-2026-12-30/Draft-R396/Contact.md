# How a finite contact bounds the entire intervening motion

**Daniel John Murray · R396 · Supporting mathematical argument**

[One-to-one test](Return.md) · [Unknown free motion](Agreement.md) · [Numerical checks](return_test.txt)

A short perturbation can have a small absolute expansion error and yet completely miss a small difference of interest. Here the remainder is bounded by a multiple of the **difference itself**. This is why one fixed contact magnitude suffices even at arbitrarily high required precision. The bound holds without limiting the unseen frequencies of the system.

## 1. A probability measured without an auxiliary Bell pair

Fix the rest of the experiment. Regard the marked bit as an input and output qubit. Write its channel in the frame of the known bare rotation as an affine map $b\mapsto Mb+c$ on Bloch vectors. Choose equally among the six signed axis preparations of length $r$ and measure along the same signed axis. Averaging cancels $c$ and gives

```math
 P=\tfrac12+\tfrac r6\mathrm{Tr}\,M .
```

The Bell return probability for the same channel on half a mathematical Bell pair is $`F_e=(1+\mathrm{Tr}\,M)/4`$. Expand the Bell projector as $(I\otimes I+\sum_a \sigma_a\otimes\sigma_a^{\mathsf T})/4$ to verify the identity. The relation to average fidelity is standard, as in [Bowdrey et al.](https://arxiv.org/abs/quant-ph/0201106) and [Nielsen](https://arxiv.org/abs/quant-ph/0205035). No entangled preparation is needed in the experiment.

Let $Q$ be the Bell projector tensored with the identity on everything else and $P_\perp=I-Q$. Purify all other inputs and write $x$ for the normalized joint input with $Qx=x$. In the interaction picture let $J(v)$ for $0\le v\le1$ be the marked SWAP at time $v$, so $J(v)$ is a Hermitian involution. In [Return](Return.md) one has
$$
 QJ(v)x=x/2
$$
because the marked reader evolves independently in the background and its normalized partial trace of SWAP is $I/2$. In [Agreement](Agreement.md) the weaker identity $\langle x,J(v)x\rangle=1/2$ is all that is supplied. It follows there from traciality on the entire physical system and invariance of trace under conjugation.

## 2. The contact lemma

Allow **any** continuous Hermitian involutions $J(v)$ satisfying the weaker identity, a unit vector $x=Qx$ and an orthogonal projection $Q$. Define

```math
 y_v=J(v)x,\quad \bar y=\int_0^1 y_v\,dv,\quad
 V=1-\|\bar y\|^2,\quad h_v=Q y_v-x/2,
```

```math
 D=V+\|\bar h\|^2=\tfrac34-\|P_\perp\bar y\|^2,\qquad
 \bar h=\int_0^1 h_v\,dv.
```

These identities use $h_v\perp x$. In particular $`\int\|h_v\|^2dv\le D`$ by projection of the centered vectors.

Write $U_b'=-ibJ(v)U_b$ with $U_b(0)=I$. The terminal escape probability averaged over both signs of $b$ is

```math
 L=\tfrac12\sum_{b=\pm\lambda}\|P_\perp U_b(1)x\|^2 .
```

For a constant contact with $h_v=0$ it is $L_0=\tfrac34\sin^2\lambda$. We claim
$$
 \boxed{\tfrac12\lambda^2D\le L_0-L\le\tfrac32\lambda^2D.} \tag{A}
$$
This holds for $0<\lambda\le1/16$ generally, or $0<\lambda\le1/8$ when $h_v=0$ identically. In the latter case $D=V$. Since $F_e=1-L$ after sign averaging, multiplying the bounds by $2r/3$ gives [Return, equation (2)](Return.md).

## 3. Proof of the relative error bound

Expand the two propagators in the squared norm by their time-ordered integrals. The sum is absolutely convergent since the factors have norm one. Both word lengths $k,l$ must be at least one because $P_\perp x=0$. Averaging over signs leaves even total length $m=k+l$. Coefficients are then real and only real parts matter. The length-two term is $`\lambda^2\|P_\perp\bar y\|^2`$, already exactly $\lambda^2 D$ below the corresponding term for $L_0$.

At higher order compare an integrand

```math
 \mathrm{Re}\,\langle x,J_1\cdots J_k P_\perp J_{k+1}\cdots J_m x\rangle
```

to the ideal constant value (zero for even $k,l$ and $3/4$ for odd $k,l$). Subscripts here list all the times in their product order. Fix an extra time $w$, put $T=J(w)$, $E_i=J_i-T$, $`d_i=\|E_i x\|`$ and $`h=\|h_w\|`$. With every factor frozen at $T$, the discrepancy is at most $h^2$.

We need three elementary estimates. The first is $E_i T=-J_i E_i$, so $`\|E_i Tx\|=d_i`$. Second, in a real matrix element with one difference and endpoints $x$ or $Tx$, the possible values are bounded in magnitude by $d_i^2$. Indeed $\langle x,E_i x\rangle=0$, the mixed real part is $-d_i^2/2$, and
$$
 \langle Tx,E_i Tx\rangle=\langle E_i x,J_i E_i x\rangle
$$
by expanding $Tx=J_i x-E_i x$ and using the equal half means. Third, $P_\perp Tx=Tx-x/2-h_w$ while $P_\perp x=0$.

Telescope the product from left to right. For each term keep first its single difference with all remaining factors frozen, then telescope the unfrozen side from the far end. This leaves terms with two differences, frozen factors on the outside and contractions between the two. Each ordered position pair $`i<j`$ occurs once. These operations change no position of $P_\perp$.

* A single difference contributes at most $3d_i^2/2+h d_i$ by the three estimates, since on one side there is one projection among powers of $T$.
* Two differences contribute at most $3d_i d_j/2+2h(d_i+d_j)$. With the projection between them the bound is just $d_i d_j$. On an outside arm the bound for the norm at that difference changes from $d_i$ to at most $3d_i/2+2h$, or likewise for $j$, since $`\|E_i\|\le2`$.

The total is bounded by
$$
 h^2+\tfrac34(m+1)\sum_i d_i^2+(2m-1)h\sum_i d_i .
$$
Average in $w$ and over the two independently ordered time simplexes with normalized uniform measures. Sorting independent times preserves sums over their positions. Thus the mean of $\sum d_i^2$ is $2m V$ and that of $h^2$ is at most $D$. Cauchy–Schwarz bounds the mean of $h\sum d_i$ by $`\sqrt2\,mD`$. Consequently the averaged error is at most $5m^2 D$ for $m\ge4$. If $h_v=0$ for all $v$, the better bound $2m^2D$ holds.

Restore the simplex volumes $1/(k!l!)$. Their sum is at most $2^m/m!$. The remaining absolute error is bounded by $\lambda^2 D$ times
$$
 \sum_{m\ge4,\ m\ \mathrm{even}}\frac{c m^2 2^m\lambda^{m-2}}{m!},
$$
where $c=5$ or $2$ respectively. The first term is at most $5/24$ in the general case and $1/3$ in the stronger case. The ratio of successive terms is $4\lambda^2(m+2)/(m^2(m+1))\le 1/100$ for either range. The sum is below $1/2$. This proves (A).

The two-sign average is part of this proof. An experiment with only one sign need not obey the same series estimate. The contact size limit is sufficient and has not been optimized.
