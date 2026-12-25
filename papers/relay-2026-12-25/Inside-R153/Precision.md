# How small a record can hide an infinite-rank recoil law?

**R153 · Written derivation and synthetic test**

[Exact arithmetic](precision.py) · [Replay](precision.txt)

One strictly convex branch outside the relativistic square-root family has infinite exact reverse rank. Yet on two fixed ranges, **five classical labels or a three-dimensional quantum record suffice at one part per million, and neither record can shrink**. The optimal ordinary rank is four. The gap comes from a physical constraint on every trial. The probabilities must sum to one, or the quantum state must have trace one.

This concerns the uniform relative error of an **unconditional mean**. The sender knows the initial setting only. The receiver knows the final setting and receives one record. Include all shared resources in that cut. No rejected trials, retries, timing channels or auxiliary information are available. Local probabilities and scores can depend on exact continuous settings. This counts record capacity, leaving the cost of preparation, calibration and estimation open. No laboratory data enter.

## 1. A test using twenty gain values

Use signal slopes $-1,1$ and write $X=E+p$, $Y=E-p$ for the body's energy and momentum. Set

$$
D(a)=1-a^2/200,\qquad X=11-a,\qquad Y=a^2/D(a),\qquad 1/5\le a\le10.
$$

Here $Y'=-2a/D(a)^2$ and $Y''=2(1+3a^2/200)/D(a)^3$ as functions of $X$. Thus $p=(X-Y)/2$ increases with $X$, and $dE/dp=(1+Y')/(1-Y')$ increases strictly between the signal slopes. The graph is a genuine cubic. The polynomial $D(a)Y-a^2$ is irreducible because it is linear in $Y$ with coprime coefficients. A quadratic relation holding on an interval would give a polynomial identity after substitution and have to contain this cubic factor.

Take earlier $a\in[26/5,10]$ and later $b\in[1/5,5]$. Conservation on the same branch, assuming both reflections exist, gives forward gain $S$ and reverse gain $T$,

$$
S(a,b)=\frac{a+b}{D(a)D(b)},\qquad T(b,a)=\frac{D(a)D(b)}{a+b}.
$$

The forward score is exact with three labels. Send the first two with probabilities $a/(22D(a))$ and $1/(22D(a))$, then the third with the remainder. Pay $22/D(b),22b/D(b),0$ respectively. The reverse table has unbounded exact rank. After removing the positive factors, distinct rows have distinct simple poles. Any dependence on an interval would vanish identically after clearing the denominators, and evaluating at the poles forces all coefficients to vanish.

**Lower bound with absolute calibration.** Score the reverse table at these settings.

| Sender $b$ | Receiver $a$ |
|---|---|
| $1/5,\ 5/7,\ 2,\ 19/5,\ 5$ | $26/5,\ 6,\ 58/7,\ 10$ |

Append a fifth column of ones to the five-by-four table, forming $M=[T,\mathbf1]$. For $d$ possible messages the mean equals a sum of $d$ probabilities times local payoffs. The same probabilities reproduce the appended ones exactly. The augmented rank is therefore at most $d$. For quantum dimension $d$, trace against the identity gives the appended column in the same real Hermitian space of dimension $d^2$.

Suppose a perturbation of at most $\epsilon T$ entrywise in absolute value on the first four columns makes $M$ singular. For a right null vector $z$, the largest magnitude $u$ among its first four entries is positive. Multiplying by the exact inverse gives

```math
u\le\epsilon L u,\qquad
L=\max_{i\le4}\sum_{j=1}^5 |(M^{-1})_{ij}|\sum_{\ell=1}^4 T_{j\ell}.
```

The [rational inverse check](precision.py) gives $1/L=180035398708400/101441207071964704157$, exceeding $1.77$ parts per million. Thus even at one part per million the augmented rank is five. This bound requires calibrated gains. An unknown multiplicative sender factor can destroy the meaning of the appended column. Ordinary rank below is invariant under arbitrary positive row and column factors.

## 2. A constructive precision threshold

Put $s=(a-7)/(a+2)$, $t=(b-2)/(b+7)$. Both span $[-k,k]$ with $k=1/4$. Then

```math
T(b,a)=\frac{9D(a)D(b)}{(a+2)(b+7)}\,C(s,t),\qquad C(s,t)=\frac1{1-st}.
```

Let $e_m$ be the best uniform relative error $|F/C-1|$ for a sum $F$ of at most $m$ products of arbitrary real functions of separate settings. The same error is attainable for $T$ by restoring the positive factors. For $`0<k<1`$ and $m\ge1$,

$$
4(k/2)^{2m}\le e_m\le
\min\left(k^{2m},\frac{4(k/2)^{2m}}{(1-k^4)^{2\lfloor m/2\rfloor}}\right).
$$

Consequently the ordinary rank grows on the order of $\log(1/\epsilon)$ at fixed $k$. On this branch the following ranks are exact by the two bounds.

| Relative tolerance | $10^{-3}$ | $10^{-6}$ | $10^{-9}$ | $10^{-12}$ | $10^{-15}$ |
|---|---:|---:|---:|---:|---:|
| Minimum rank | 2 | 4 | 6 | 7 | 9 |

The minimax principle for separated Cauchy kernels is established work. Moussa's Theorem 1 identifies the optimal pointwise relative error with a Zolotarev number. Here one may take the separated variables $a$ and $-b$. [Jonathan E. Moussa, *Minimax separation of the Cauchy kernel*, Theorem 1 and Section 3](https://arxiv.org/pdf/1909.06911). We give a self-contained proof for this geometry to specify the witness and the resource count.

**Construction.** For $m$ real roots $\alpha_j$ in $[-k,k]$, define

```math
B_j(u)=\frac{u-\alpha_j}{1-\alpha_j u},\quad
P(u)=\prod_{j=1}^m B_j(u),\quad
Q_j(u)=\frac{\prod_{\ell<j} B_\ell(u)}{1-\alpha_j u},\quad w_j=1-\alpha_j^2 .
```

Telescoping $1-P(s)P(t)$ gives

$$
C_m(s,t)=C(s,t)(1-P(s)P(t))
          =\sum_{j=1}^m w_j Q_j(s)Q_j(t).
$$

Thus $e_m\le\max |P|^2$. Setting every root to zero gives the first upper bound.

**Finite witness.** If $P$ alternates in sign at $m+1$ increasing sites $u_i$ with $|P(u_i)|\ge\mu>0$, then $e_m\ge\mu^2$ already on these sites in each variable.

To see this let $A_{ij}=C(u_i,u_j)$, $d_i=\prod_{\ell\ne i}(u_i-u_\ell)$, $h_i=\prod_\ell(1-u_i u_\ell)$. Then

```math
(A^{-1})_{ij}=\frac{h_i h_j}{d_i d_j(1-u_i u_j)}.
```

Indeed interpolate the $`j`$th unit column by $h_j\prod_{\ell\ne j}(u-u_\ell)/(d_j\prod_\ell(1-u u_\ell))$. Multiplying by $1-u u_i$ and evaluating at $1/u_i$ gives the coefficient of $1/(1-u u_i)$ in its partial fractions. A zero site follows by continuity of the matrix product. The inverse signs alternate in each direction.

The sampled $C_m$ annihilates the vector $z_i=\prod_j(1-\alpha_j u_i)/d_i$. Multiplying $Q_j$ by the common denominator gives a polynomial of degree at most $m-1$, whose weighted sum with weights $1/d_i$ vanishes by the leading coefficient in Lagrange interpolation. Put $v=|z|$ and $H=\mathrm{diag}(|P(u_i)|)$. Since $z$ and $P(u_i)$ alternate together up to an overall sign, the null equation and inverse signs give exactly

$$
v=|A^{-1}| H A H v\ \ge\ \mu^2 |A^{-1}| A v .
$$

Any other sampled rank-at-most-$`m`$ approximation has a nonzero null vector $y$. Relative error $\epsilon$ implies $|y|\le\epsilon |A^{-1}|A|y|$. Compare at an index maximizing $|y_i|/v_i$ to obtain $\epsilon\ge\mu^2$.

**Explicit bounds.** Choose the roots of the monic Chebyshev polynomial $2(k/2)^m\cos(m\arccos(u/k))$. Its $m+1$ extrema alternate with magnitude $2(k/2)^m$. Opposite roots pair in the denominator of $P$, giving factors $1-\alpha^2u^2$ between $1-k^4$ and one. The finite witness and construction give the claimed bounds. In particular the four sites $-1/4,-1/8,1/8,1/4$ in each variable already require more than rank three below $15.2587$ parts per million.

**Exact minimax version.** Minimize $\max|P|$ on the compact root box. In coordinates $u=\tanh x,\ \alpha_j=\tanh q_j$ each factor is $\tanh(x-q_j)$. A root at an endpoint can be moved slightly inward to lower every active maximum. Repeated interior roots can be split about their common location by $\pm h$ with the same effect. Indeed outside the split pair their absolute product changes from $z^2$ to $(z^2-\tanh^2 h)/(1-z^2\tanh^2 h)$ for $z=\tanh(x-q_j)$. In both cases a neighborhood of the old root stays strictly below the previous maximum by continuity.

So the minimizing roots are distinct and interior. Between roots and on the two end intervals there is one absolute maximum each, by strict concavity of $\log|\tanh(x-q_j)|$ away from the roots. If at most $m$ maxima attain the global height, we can strictly lower all of those heights at once. At active points $x_i$ the derivative matrix of $\log |P|$ in the root coordinates has entries

$$
-\frac{2}{\sinh(2(x_i-q_j))}
=\frac{-4e^{2x_i} e^{2q_j}}{e^{4x_i}-e^{4q_j}} .
$$

It has full row rank. On a square choice of columns, clearing the distinct poles of a dependence gives a polynomial of degree below the number of evaluation points, hence zero. Choose a direction giving all active derivatives $-1$. The derivatives stay negative near each active point and the compact remainder has a strict gap. This contradicts minimality. All $m+1$ maxima thus alternate at the same height. The witness proves $e_m=\min_{\alpha}\max |P|^2$ exactly.

## 3. Realizing the upper bound with bounded scores

Take $k=1/4$. The approximation to $T$ from any $C_m$ above equals

$$
U(b)V(a)(1+x(t)\cdot y(s)),\qquad
U=\frac{D(b)Q_1(t)}{b+7},\qquad
V=\frac{9D(a)w_1Q_1(s)}{a+2},
$$

where $x_j=Q_j(t)/Q_1(t)$ and $y_j=w_jQ_j(s)/(w_1 Q_1(s))$ for $2\le j\le m$. We have $`0<U\le1`$, $`0<V\le4/3`$. Since $|B_j|\le r=2k/(1+k^2)=8/17$, we get

$$
|x_j|\le c_j=\frac{1+k^2}{1-k^2} r^{j-1},\qquad
|y_j|\le c_j/(1-k^2).
$$

**Classical.** For $m\ge2$ put $H=\sum c_j$ and use the $m$ vertices $v^0=-c,\ v^j=-c+2H e_j$. The sender draws vertex $j\ge2$ with conditional probability $(x_j+c_j)/(2H)$ and vertex zero with the remainder. These nonnegative weights sum to one and give mean $x$. Use that draw with probability $U$ and otherwise send a separate blank. Pay zero on blank and $V(1+v\cdot y)$ on a vertex. For $m=1$ use only blank or a payment of $V$.

All scores lie in $[0,8/3]$. Indeed for any vertex,

$$
|v\cdot y|\le\frac{\sum c_j^2+H^2/2}{1-k^2}
\le \frac{(1+k^2)^2}{(1-k^2)^3}
\left(\frac{r^2}{1-r^2}+\frac{r^2}{2(1-r)^2}\right)<0.931 .
$$

The first inequality uses $2Hc_j-2c_j^2\le H^2/2$. Thus $m+1$ labels suffice. The rank lower bound is $m$ labels when the target tolerance first becomes attainable at rank $m$.

**Quantum at one part per million.** Use $m=4$. Both three-vectors have norm at most one since $\sum c_j^2/(1-k^2)^2<1$. Write $\sigma$ for the three Pauli matrices. Send the block diagonal state and measure the Hermitian payoff

$$
\rho_b=\frac{U}{2}(I_2+x\cdot\sigma)\oplus[1-U],\qquad
H_a=V(I_2+y\cdot\sigma)\oplus[0].
$$

The two-by-two factors $I_2+z\cdot\sigma$ have eigenvalues $`1\pm\|z\|`$. The state is positive with trace one. The measurement has scores in $[0,8/3]$. The Pauli trace products give $\mathrm{Tr}(\rho_b H_a)=UV(1+x\cdot y)$. This proves attainability in dimension three for a suitable root choice. The [replay](precision.txt) uses rational roots $\pm0.23097,\pm0.09567$ and certifies error below $0.241$ parts per million by bounding the quartic numerator as a quadratic in $u^2$. Together with Section 1 this proves the record counts at one part per million.

## 4. What precision permits

A factor tolerance $f\ge1$ means ratios in $[1/f,f]$. For ordinary rank this is equivalent, by rescaling the approximation by $2/(f+1/f)$, to relative error $(f^2-1)/(f^2+1)$. If reading errors have factor $w$ and a fit has factor $r_0$ relative to those readings, compose them as $wr_0$. Normalizing a raw table by dividing out the first row and column and restoring the corner uses four factors. If both tolerances were specified before that normalization, the combined factor is at most $(wr_0)^4$. A residual measured after normalization incurs no second fourth power.

For example $w=r_0=1+10^{-6}$ gives a conservative allowance just below eight parts per million after normalization. That still falls below the four-site rank-three obstruction. It exceeds the separate $1.77$ parts per million threshold for the augmented test, which requires absolute calibration and a smaller total error. The latter is a sufficient rejection threshold, with no claim of sharpness.

This example separates an exact mathematical law from what a finite reader can resolve. Adding settings at fixed tolerance cannot raise the required rank above the uniform construction. Reaching finer tolerances may require more trials and more accurate local operations. The calculations give no guarantee that a physical scattering apparatus implements the assumed information cut or that nature uses this synthetic energy curve.
