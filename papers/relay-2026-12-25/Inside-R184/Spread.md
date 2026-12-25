# What the cheapest clock hides in its fluctuations

**Daniel John Murray · Bounded Observer · R184 · Variance and gravity**

[Guide](README.md) · [Mean-energy theorem](Price.md) · [Expansion](Scale.md) · [Illustration](spread.py) · [Transcript](spread.txt)

The unrestricted mean-energy price in [Price](Price.md) is independent of the number of stages once there are at least two links. Does the apparent saving persist if the energy distribution must also act as a well-controlled source for geometry?

**Every sequence approaching that cheapest mean has unbounded relative energy fluctuations. The leading penalty doubles at the third link.** This is a result about static transfer and a constraint on any use of its mean as a source. A gravitational law coupling to fluctuations is not derived here.

## 1. Statement

Use the general block class of Price. Let $X=(K-\inf\sigma K)T/\hbar$ have probability law $\mu$ in the launch state. Perfect transfer at time $T$ across $L\ge2$ links gives vanishing moments $`m_k=\int x^k e^{ix}\,d\mu`$ for $`0\le k<L`$. Use the minimizing three-point law $`\mu_*`$ of Price §4, and write

```math
 v=\int xe^{ix}\,d\mu_*,\quad V=|v|,\quad e^{i\theta}=-v/V,\quad
 C=\int x\,d\mu_*+V .
```

In the same notation set
$$
 D(x)=C(1-\cos x)+B\sin x,\qquad
 G(x)=x(1-\cos(x-\theta))-D(x),\qquad A=-D(\theta).
$$
The global inequality in Price gives $G\ge0$, with equality exactly at the three finite contacts $0,a,b$. The phase $\theta$ is distinct from those contacts and $A=G(\theta)>0$. For orientation, the approximate optimizer in Price gives $V\approx0.768$, $A\approx0.640$. Only $C$ has a certified numerical interval in Price.

Put $`e=\int x\,d\mu-C>0`$. For fixed finite $L$ the sharp lower limit over perfect transfers is

```math
 \boxed{\lim_{\epsilon\downarrow0}
   \inf_{0<e<\epsilon}e\,\mathrm{Var}_\mu X
   =\kappa_L A V^2,\qquad
   \kappa_2=1,\quad\kappa_L=2\ (L\ge3).}                      \tag{1}
```

The same statement holds with $\mathbb E X^2$ because the means stay bounded. The leading constants are about 0.378 and 0.755 in these dimensionless units. Infima include arbitrarily large finite spectra.

## 2. What every nearly minimizing sequence must do

By $m_0=m_1=0$ the mean of the nonnegative slack $G$ is exactly $e$. Also
$$
 \liminf_{x\to\infty} G(x)=A .
$$
Along any sequence going to infinity on which $G$ stays bounded, the phase must approach $\theta$ modulo $2\pi$, since $D$ is bounded. Thus the lower limit is at least $-D(\theta)$. The points $2\pi N+\theta$ attain that value.

Take any sequence of transfers with $e\to0$. The means are bounded, so the laws are tight. Every weak limit is supported on the three contacts by nonnegativity of $G$ and vanishing slack. The bounded continuous phase moment $m_0=0$ fixes their weights uniquely. Hence the laws converge weakly to $`\mu_*`$. This also proves uniqueness of the minimizing triangle, since the approximating transfers of Price §5 for any minimizing triangle must have this same weak limit.

Fix a cutoff $R>2\pi$ and write $A_R=\inf_{x>R}G(x)$. It is positive and increases to $A$. On the tail $x>R$,

```math
 \mu(x>R)\le e/A_R,\qquad
 \int_{x>R}x\,d\mu\longrightarrow V,\qquad
 \int_{x>R}xe^{ix}\,d\mu\longrightarrow -v .
```

The last two limits follow by subtracting bounded integrals on $[0,R]$, whose boundary at $R$ has zero limiting mass. Thus a finite amount of the mean energy must escape in a vanishing probability.

For $L=2$, Cauchy–Schwarz on that tail gives $`\liminf e\,\mathbb E X^2\ge A_R V^2`$. If $L\ge3$, put $w(x)=1+\cos(x-\theta)\in[0,2]$. The new constraint $m_2=0$ gives $`\int x^2 w\,d\mu=\mathbb E X^2`$. The first weighted moment in the tail tends to $2V$. Consequently

```math
 \left(\int_{x>R}xw\,d\mu\right)^2
 \le \int_{x>R}w\,d\mu\ \int x^2w\,d\mu
 \le (2e/A_R)\,\mathbb E X^2 .
```

Let $R$ tend to infinity after the sequence limit. This proves the lower bounds in (1).

## 3. Meeting the bound

Use the exact moment construction in Price §5. At the first step set $Y=2\pi N$ large. The implicit-function solution moves the three low weights smoothly and adds one node at $Y+\theta+O(Y^{-1})$ of weight $V/Y+O(Y^{-2})$. The low nodes stay at zeros of $G$. At the new node $G=A+O(Y^{-1})$ because the phase error in $1-\cos(x-\theta)$ enters quadratically. Thus
$$
 e=AV/Y+O(Y^{-2}),\qquad \mathbb E X^2=VY+O(1).
$$
This already realizes the limit for $L=2$.

For $L\ge3$ the magnitude of $m_2$ at this stage is $VY+O(1)$. At fixed $Y$, adding a much higher node to cancel $m_2$ as in Price changes the mean by arbitrarily little and adds a second moment arbitrarily close to $|m_2|$. The previous parameters tend back to their original values in this step. Every subsequent step, starting with cancellation of $m_3$, changes the first and second moments by arbitrarily little. For each $Y$ choose these later scales in order so the accumulated changes in mean are at most $Y^{-2}$ and the accumulated errors in second moment are at most one. This gives $e=AV/Y+O(Y^{-2})$ and $\mathbb E X^2=2VY+O(1)$. It also makes clear why the limit only needs finitely many levels for fixed $L$.

## 4. What if fluctuations are limited?

Let $C_L(R_0)$ be the infimum of the static cost $\mathbb E X$ in this class under a relative standard deviation cap $\mathrm{sd}(X)\le R_0\mathbb E X$. For any fixed finite cap, $C_L(R_0)>C$ with empty feasible set interpreted as $+\infty$. As $R_0\to\infty$,
$$
 C_L(R_0)=C+\frac{\kappa_L A V^2}{C^2 R_0^2}+o(R_0^{-2}).
$$
The lower bound follows from (1). For the upper bound choose $Y=2\pi N$ near $(1-\delta)C^2R_0^2/(\kappa_L V)$ in §3 for any fixed $0<\delta<1$. The relative cap is eventually satisfied. Take $\delta$ down to zero after the large-cap limit. This is a weak-restriction asymptotic, not a numerical prediction at small $R_0$.

In the [expanding example](Scale.md) let $E$ be sharp bare energy and $J>0$ the mean marker energy, using a zero marker floor. The relative spread of the total laboratory energy at launch is

```math
 \frac{\mathrm{sd}(H_0+K)}{E+J}=
 \frac{J}{E+J}\frac{\mathrm{sd}\,X}{\mathbb E X}.
```

Fix $E$ and the expansion parameters. The condition for finite certain arrival is $`\mathbb E X<\sqrt J\,\mathrm{asinh}\,\sqrt{J/E}/(\hbar\sqrt\alpha)`$ when $T$ denotes the first static transfer. Approaching the infimum in $J$ obtained using $C$ forces $e\to0$, while the marker share stays strictly positive. Thus the relative spread of the source diverges. Any fixed finite relative cap on the source would raise the infimum. For a cap on the marker alone one can substitute $C_L(R_0)$ for $C$ directly because rescaling energies preserves this ratio.

This is a test of the assumptions behind coupling the device to geometry. The prescribed mean-source equations still have solutions. Whether nature enforces a variance cap or a different source law is a separate question. The scalar-path infimum is $\pi$ and does not have this same divergence proof. For instance for the scalar nodes $0,1,2,M$ in units of $\pi$ with odd $M\to\infty$, the mean approaches $\pi$ and the second moment approaches $2\pi^2$ by the inverse-product weights in Price.

The [illustration](spread.py) solves the two- and three-link moment equations numerically at increasing scales. Exact existence uses the argument above. High-frequency sensitivity makes a floating-point example unsuitable as a certificate of exact cancellation.
