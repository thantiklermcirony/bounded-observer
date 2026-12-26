# A common shape problem for optimal references

**R220 · Further analytical result for scrutiny**

[Guide](README.md) · [Exact finite problem](Reference.md) · [Order bounds](Gap.md)

The fourth power in the reference cost suggests a question. Can one choose the shape of the reference once, even when the hidden chain, the desired confidence and the deadline all change? Under the assumptions of [Gap](Gap.md) the leading optimization separates. The remaining shape problem contains no chain parameters. The [rational certificate](Certificate.md) encloses the optimum. A [separate argument](Endpoint.md) identifies the unique minimizing shape through Painlevé I.

## 1 · Statement

Put $`L=m_*=(N\sigma^4)^{1/5}`$, $e=\sigma/L$, so that $L/N=e^4$, $1/L=o(e^2)$. Write $v=\exp(-\lambda/2)$, $F(z)=\sqrt{1-z^2}$ and $a^2=\eta\lambda$. The two coefficients are

$$
 A=\frac{v^2\lambda}{2F(v)},\qquad B=\frac{v^2a^4}{8F(v)^3}.
$$

On probability laws $\nu$ supported on $[0,\infty)$ define

```math
 I(\nu)=\sup_{\psi\in C_c^\infty(\mathbb R)}
 \left[2\int\psi''\,d\nu-\int\psi^2\,d\nu\right],
 \qquad J_0=\min_{\int x\,d\nu=1} I(\nu) .
```

Tests extend across zero. For smooth densities with suitable endpoint zeros this is $`\int f''(x)^2/f(x)\,dx`$, by integration by parts and density in the weighted square norm. The variational definition includes singular limits and detects boundary terms. Then for $M/L\to b\in(0,\infty]$,

```math
 \lim\frac{D_{\rm cap}-V_N(M)}{e^4}
 =\min_{0<y\le b}\left(Ay+\frac{B J_0}{y^4}\right),
 \qquad y_{\rm opt}=\min\{b,(4BJ_0/A)^{1/5}\}. \tag{8}
```

The reference mean in any preparation with $V_N(M)-D(\pi)=o(e^4)$ divided by $L$ tends to $y_{\rm opt}$. Equation (8) describes a common design problem within this channel class. It does not identify a unique physical reference or a universal law of nature.

## 2 · Necessary cost for arbitrary preparations

Use $H_k,C_k,u=s^N$ as in (5). Along any sequence with bounded rescaled gap, (5) bounds $EJ/L$. Take a subsequence where this mean converges to $y'$ and $J/L$ converges in law to $\nu$ of mean $y\le y'$. On the coordinate $x=(k-Np)/L$ the law $H$ tends weakly to $\nu$, since the conditional width and the extra shift are $O(\sigma)$ and $pJ/L\to0$ in probability.

For any smooth compactly supported test $\psi$, we have the signed limit

```math
 \frac1{e^2}\int\psi\,d(C-uH)\ \longrightarrow\
 -\frac{va^2}2\int\psi''\,d\nu . \tag{9}
```

For clarity condition on $j$ and Taylor expand at $x_j=(1-p)j/L$. For a binomial at $q$ with $N-j$ trials, the scaled extra displacement has mean $(N-j)(q-p)/L$ and variance $(N-j)q(1-q)/L^2$. In $H$ the first moments cancel, in $C/u$ the first moment is $O(1/L)$ and the mass tilt has mean absolute change $O(EJ/N)=O(e^4)$. The difference of variances is $O(N(\delta+|p_c-p|)/L^2)=o(e^2)$. The average squared shift in $H$ is $(1-j/N)^2 N^2\delta^2/L^2$, whose ratio to $e^2$ tends to $a^2$ in probability and is bounded. The squared shift in $C/u$ is negligible. Third absolute moments are uniformly $O(e^3)$ by the binomial fourth central moment bound $3w^4+w^2$ at standard deviation $w=O(\sigma)$. This proves (9), including for preparations with rare large $J$.

For $z=C_k/H_k$ the nonnegative tangent remainder $R_u(z)=F(u)+F'(u)(z-u)-F(z)$ is convex. Its supporting line at $u+e^2 h(x)$ for any smooth compactly supported $h$ gives

```math
 R_u(z)\ge [e^2 h/F(u)^3+O(e^4)]\,(z-u)
 - e^4 h^2/(2F(u)^3)+O(e^6).
```

All expansions are uniform because $u\to v\in(0,1)$. By (5), $E_H|z-u|=O(e^2)$. Integrate and divide by $e^4$. Take $h=-va^2\psi/2$ and use (9), then optimize over $\psi$. This gives a lower limit of $B I(\nu)$. The linear term in the cap deficit is $-F'(u)u E(s^{-J}-1)\ge -F'(u)u(-\log s)EJ$, with rescaled lower limit $Ay'$. Consequently the joint lower limit is at least $Ay'+B I(\nu)$.

Dilation by $y>0$ multiplies $I$ by $y^{-4}$ by rescaling tests. A point at zero has infinite $I$ by testing curvature at zero with zero value. Thus any bounded-cost limit has $y>0$, and $I(\nu)\ge J_0/y^4$. This proves the lower bound in (8) and gives a strict excess $A(y'-y)$ if mean escapes in rare tails.

## 3 · The shape problem has a finite positive minimum

The functional is lower semicontinuous under weak convergence as a supremum of continuous tests. The set with mean at most one is weakly compact. Tests proportional to $\exp(-t x)$ on the positive axis, cut off smoothly and then extended to infinity by a limit, give

$$
 I(\nu)\ge t^4\frac{(E e^{-tX})^2}{E e^{-2tX}}
 \ge t^4 e^{-t},\quad t>0 ,
$$

on that set, by $X\ge0$ and Jensen. A compactly supported fourth-order polynomial bump as in [Gap](Gap.md), rescaled to mean one, gives a finite upper bound. Dilation strictly improves any finite minimum with mean below one. Thus the minimum exists with mean exactly one.

For the upper construction it suffices to approximate this infimum by compact densities positive on a single interval strictly above zero, smooth in its interior and vanishing to order four at the endpoints. Here are details covering even a nonsmooth minimizer.

1. Convolve with a smooth probability density supported strictly inside $(0,\epsilon)$, chosen with finite $\int g'^2/g$ (a normalized square of a compact smooth bump suffices). Averaging translated tests shows $I$ does not increase. The resulting smooth density $f$ has finite $\int f'^2/f$ by Cauchy–Schwarz under convolution. For this density finite $I$ implies $f''=w f$ with $\int w^2 f=I$ by the bounded linear functional on $L^2(f)$ obtained by optimizing the scalar multiplier of each test and applying the Hilbert space representation theorem.
2. Cut off the tail with $\chi(x/R)$ equal to one below 1 in the scaled argument, zero above 2, with bounded $\chi'^2/\chi$ and $\chi''^2/\chi$ (use a fourth power of a smooth cutoff). In $(\chi f)''/\sqrt{\chi f}$ the three terms have square norms bounded respectively by $I$, $O(R^{-2})\int f'^2/f$ and $O(R^{-4})$, interpreting the cutoff derivatives with the indicated scaling. The triangle inequality gives a limiting upper bound $I$ on the squared norm. Renormalization has vanishing effect as $R\to\infty$, and means converge by integrability.
3. Mix in arbitrarily little of a normalized polynomial bump on a slightly larger interval still above zero. Convexity of $I$ bounds the increase. Restore unit mean by dilation. Taking the small convolution width to zero as well proves the approximation claim.

## 4 · Attaining the coefficient

Fix such a density $f$ rescaled to mean $`y<b`$, and form the [coherent weight construction](Gap.md) with $\theta=(L/N)x=e^4 x$ and density $f(x)$. Then $EJ=yL$ and $EJ^2=O(L^2)$. Taylor expansion of the tilt $s^{-J}$, whose exponent remains bounded, shows that the linear cost divided by $e^4$ tends to $Ay$.

Before the common binomial kernel, let $g,h$ denote the latent densities for $H,C/u$ respectively in the common coordinate of Gap section 3 with $\tau=e^4$. On every compact interior subinterval,

$$
 \frac{g-f}{e^2}\to\frac{a^2}{2}f'',\qquad
 \frac{h-f}{e^2}\to0 .
$$

Indeed the symmetric shifts have size $\delta/[\tau(1-p)]\sim ae$ with slopes tending to zero after removing the identity and dividing by $e$. The other displacement and Jacobian change are $O(1/L)$ with tilt $1+O(e^4)$. The endpoint estimates in Gap section 3 give $(\sqrt g-\sqrt f)^2/e^4$ bounded away from strips of width $O(e)$, with total integral over the strips $O(e)$ after rescaling. Also $\int(\sqrt h-\sqrt f)^2=o(e^4)$. Interior convergence, the endpoint estimates and contraction therefore give

$$
 \limsup e^{-4}\sum_k(\sqrt{C_k/u}-\sqrt{H_k})^2
 \le \frac{a^4}{16}I(f).
$$

To pass from this norm bound to the exact tangent coefficient, write $Z_k=(\sqrt{C_k/(u H_k)}-1)/e^2$ on positive blocks. Its $H$-weighted square norm has this same upper bound in the limit. Equation (9) and the identity $C/u-H=H(2e^2 Z+e^4 Z^2)$ give

```math
 \int Z\psi\,dH\to-\frac{a^2}{4}\int f''\psi .
```

In this construction $H\Rightarrow f(x)dx$ since conditional binomial fluctuations of $J/L$ have vanishing variance. Approximate $`Z_*=-a^2 f''/(4f)`$ by bounded smooth compact tests in $L^2(f)$. Expanding $\int(Z-\psi)^2dH$ gives upper limit at most $`\int(Z_*-\psi)^2 f`$. Thus the norms converge and $Z^2$ is asymptotically uniformly integrable under $H$ (use the bounded approximants on the tails). This step prevents a boundary layer from altering the constant.

Finally $C/H=u(1+e^2Z)^2\to v$ in probability. The quotient $R_u(z)/(\sqrt{z/u}-1)^2$ is bounded on $0\le z\le1$ uniformly for $u$ near $v$ by the exact tangent identity. It extends at $z=u$ with value $2u^2/F(u)^3$. Uniform integrability now gives rescaled tangent cost $B I(f)$. Approximate the shape minimum and approach the desired $y$ from below to respect the budget. This proves (8). Strict convexity of $Ay+BJ_0/y^4$ and the no-escape lower bound give the claimed convergence of the mean.

The reduction is analytical. The [Lean file](Evidence.lean) checks a finite penalty inequality. The limit arguments and the shape optimization remain outside the Lean formalization.
