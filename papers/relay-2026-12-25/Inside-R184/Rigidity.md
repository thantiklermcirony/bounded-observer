# The full tradeoff between bandwidth and fluctuations

**Daniel John Murray · Bounded Observer · R184 · Rigidity of near-minimal transfers**  
[Guide](README.md) · [Mean price](Price.md) · [Spread](Spread.md) · [Bandwidth](Band.md) · [Exact polynomial checks](rigidity.py) · [Transcript](rigidity.txt)

The cheapest mean transfer needs a small probability of very high energy. How much freedom is there in hiding that part of the spectrum? At the smallest possible bandwidth, **the answer fixes the leading variance and the locations, weights and phases that carry it**. Allowing a larger bandwidth reduces the variance along an explicit curve.

For four links, for instance, the minimum bandwidth costs **four times** the best unrestricted leading variance. Increasing the bandwidth by a factor of $81/64$ brings that penalty down to $9/4$ times the unrestricted value. No finite factor removes it completely. These are asymptotic statements in the general block class of [Price](Price.md).

## 1. The result

Use dimensionless nonnegative energy $X=(K-\inf\sigma K)T/\hbar$ in the launch state, with law $\mu$, for perfect transfer at time $T$ across a fixed $L\ge3$ links. The moments $`\int x^k\exp(ix)\,d\mu`$ vanish for $`0\le k<L`$. Let $n=L-2$, $U$ be the occupied top, $\Lambda$ the occupied width and $e=\mathbb E X-C$ the excess over the sharp mean infimum. Write $A,V,\theta$ as in [Spread §1](Spread.md). They are fixed positive constants with $0<\theta<\pi$.

Take a sequence with $e\to0$ and finite limit $\mathcal B=\lim e^2\Lambda$. Define $b$ by $\mathcal B=8 A V^2 b^2$, $b\ge0$. Then $b\ge n$. Set

$$
 r=b-n+1,\qquad t=r+\sqrt{r^2-1}.
$$

**Sharp tradeoff.** Every such sequence satisfies

```math
 \boxed{\liminf e\,\mathrm{Var}(X)\ \ge\ 4 A V^2 b/t .}          \tag{1}
```

For every finite $b\ge n$ there is a sequence of exact transfers attaining this limit. The bound decreases strictly as the allowed bandwidth increases, since $b/t=(n-1)/t+(1+t^{-2})/2$. It tends to the [unrestricted value](Spread.md) $2AV^2$ only as $b\to\infty$.

**Rigidity at the smallest bandwidth.** At $b=n$ every sequence, without a second optimization, has

```math
 e\,\mathrm{Var}(X)\ \longrightarrow\ 4n A V^2 .
```

More precisely, form a finite measure $\mathcal M_e$ by weighting each launch energy $x$ by $e x^2$ and recording the pair
$$
 y=x/U,\qquad z=\exp(i(x-\theta)).
$$
Let $y_j=\sin^2(j\pi/(2n))$, $0\le j\le n$, and let $\nu_0=\nu_n=1$, $\nu_j=2$ for $`0<j<n`$. Then

```math
 \boxed{\mathcal M_e\ \Longrightarrow\
       2AV^2\sum_{j=0}^n \nu_j\,\delta_{(y_j,(-1)^j)} .}               \tag{2}
```

Here convergence means against every continuous function on the compact scale and phase domain. This describes an energy-weighted distribution. Ordinary sampling probabilities at the high nodes go to zero. The atom at $y=0$ in (2) comes from energies growing on the scale $1/e$, far below the upper scale $1/e^2$.

## 2. Accounting for both escaping scales

Let $D,G$ be the functions of [Spread §1](Spread.md). In particular

```math
 G(x)=x(1-\mathrm{Re}\,z)-D(x)\ge0,\qquad
 \int G\,d\mu=e,\qquad \liminf_{x\to\infty}G(x)=A>0 ,
```

where $D$ is bounded. Fix $R>2\pi$. By [Spread §2](Spread.md), $\mu(x>R)=O(e)$ and $`\int_{x>R} x\,d\mu\to V`$. Consequently

```math
 \int_{x>R} x(1-\mathrm{Re}\,z)\,d\mu=O(e).
 \tag{3}
```

The difference $U-\Lambda$ lies between zero and the bounded mean, so $e^2U\to\mathcal B$. Since $m_2=0$,

```math
 \mathbb E X^2=\int x^2(1-\mathrm{Re}\,z)\,d\mu
          \le 2R^2+U\,O(e).
```

On the other hand Cauchy–Schwarz on the tail gives $`\liminf e\,\mathbb E X^2>0`$. Thus $\mathcal B>0$ and the masses $`e\,\mathbb E X^2`$ are bounded. They differ from $`e\,\mathrm{Var}(X)`$ by $o(1)$.

Take any convergent subsequence of $\mathcal M_e$, with weak limit $\mathcal M$. Such subsequences exist by bounded mass on the compact domain. Its total mass is denoted by $N$. The atom at $y=0$ must have phase $z=1$. Indeed the integral of $`1-\mathrm{Re}\,z`$ over $y<\epsilon$ is at most $2eR^2+O(\epsilon e^2U)$ by (3). Use a continuous cutoff and then send $\epsilon$ to zero. Call the mass there $m$. The exact transfer moments give

```math
 \int y^k z\,d\mathcal M=0,\qquad 0\le k<n ,
 \tag{4}
```

because the corresponding integrals before passage to the limit are $e\exp(-i\theta)U^{-k}$ times the moments of degrees $2$ through $L-1$.

To locate the first scale, also push the tail law $e^{-1}\mathbf1_{x>R}d\mu$ forward by $\xi=e x$. Its mass and second moment are bounded. After a further subsequence it has a weak limit $\gamma$ on $[0,\infty)$. Its first moment is $V$, by uniform integrability from the second moment bound. Let $p=\gamma((0,\infty))$. For bounded $\xi$ we have $y=\xi/(eU)\to0$. Integrating $\xi^2$ with compactly supported cutoffs and then increasing their range gives

```math
 V^2\le p\int\xi^2d\gamma\le p\,m .
 \tag{5}
```

In particular both $p$ and $m$ are positive.

The two scales consume disjoint parts of the same excess. Put

```math
 J=\int_{y>0}\frac{1-\mathrm{Re}\,z}{y}\,d\mathcal M .
```

Then
$$
 1\ \ge\ A p+\frac J{\mathcal B}
 \ \ge\ \frac{AV^2}{m}+\frac J{\mathcal B}.                              \tag{6}
$$
To justify the first step, use $`e^{-1}\int G\,d\mu=1`$. Restrict first to a compact interval of $\xi$ away from zero. Here $G\ge A-o(1)$ uniformly. Separately restrict to $y$ bounded away from zero. Here

```math
 \frac{G(x)}{e^2x^2}
 =\frac{1-\mathrm{Re}\,z}{e^2 U y}-\frac{D(x)}{e^2x^2}
 =\frac{1-\mathrm{Re}\,z}{\mathcal B y}+o(1)
```

uniformly. The two restrictions are disjoint for small $e$. Apply continuous cutoffs between zero and one in each, then exhaust the two positive domains. Nonnegativity allows all omitted terms to be discarded. The second step uses (5).

## 3. A polynomial that charges both costs

Fix a parameter $s\ge1$ and write
$$
 \lambda=s^2-1,\quad a=(s-1)/(s+1),\quad W(y)=1+\lambda y.
$$
With $T_k(\cos u)=\cos(ku)$, including $T_{-1}=T_1$, set
$$
 R_s(y)=\frac{T_n(1-2y)-2aT_{n-1}(1-2y)+a^2 T_{n-2}(1-2y)}{(1-a)^2}.
$$
This degree-at-most-$`n`$ polynomial obeys

```math
 |R_s(y)|\le W(y),\quad R_s(0)=1,\quad
 \lambda-R'_s(0)=2(n-1+s)^2 .                                         \tag{7}
```

For a direct proof, write $y=\sin^2(u/2)$, $w=\exp(iu)$ and take the real part of
$$
 w^{n-1}\frac{w-a}{1-aw}.
$$
Its modulus is one and its real part is $R_s(y)/W(y)$, by multiplying by the conjugate denominator. Its argument increases from zero to $n\pi$ for $0\le u\le\pi$. Indeed the fractional factor maps the upper semicircle to itself, from 1 to $-1$, and the argument derivative of the full expression is
$$
 n-1+\frac{1-a^2}{1-2a\cos u+a^2}>0.
$$
At zero the derivative is $n-1+s$. Expanding the cosine there and using $y\sim u^2/4$ proves the last identity in (7). There are precisely $n$ positive contacts $y_j(s)$ in increasing order with $R_s/W=(-1)^j$, ending at 1.

Use the polynomial $P=(1-R_s)/y$ of degree at most $n-1$. For $y>0$,

```math
 \lambda+\frac{1-\mathrm{Re}\,z}{y}+P(y)\mathrm{Re}\,z
 =\frac{W(y)-R_s(y)\mathrm{Re}\,z}{y}\ge0 .
```

By (4), the integral of $`P\mathrm{Re}\,z`$ off zero is $-mP(0)$. Thus
$$
 \boxed{J+\lambda N\ \ge\ 2m(n-1+s)^2.}                                \tag{8}
$$
Equality requires all positive-$`y`$ mass to be at $y_j(s)$ with phase $(-1)^j$.

Combining (6), (8) and the arithmetic–geometric mean inequality gives
$$
 \mathcal B+\lambda N
 \ge \frac{\mathcal B AV^2}{m}+2m(n-1+s)^2
 \ge 2\sqrt{2\mathcal B AV^2}(n-1+s).
 \tag{9}
$$
Choosing $s=1$ proves $\mathcal B\ge8n^2 AV^2$, independently recovering the lower bound of [Band](Band.md). At the minimum all inequalities are equalities and $m=2AV^2$. For $b>n$ set $s=t$ as in §1. Then $b=n-1+(t+1/t)/2$, and rearrangement of (9) gives $N\ge4AV^2 b/t$. This holds for every subsequential limit, proving the interior lower bound. At equality we must have $m=2AV^2 b/(n-1+t)$.

## 4. What attaining the bound forces

At $b=n$ put $t=1$. At any finite $b>n$ suppose the variance reaches the bound in (1) along the sequence under consideration. Equality in (9) for $s=t$ and then in (8) fixes the support of the limiting measure. Let $\lambda_j$ be the weights evaluating any polynomial of degree below $n$ at zero from its values at the positive contacts $y_j(t)$. In increasing order their signs are $(-1)^{j-1}$ by the Lagrange formula. Write $\nu_j=|\lambda_j|$. The unique solution to (4) on the allowed support is

```math
 \mathcal M=m\,\delta_{(0,1)}
       +m\sum_{j=1}^n \nu_j\delta_{(y_j(t),(-1)^j)},\qquad
 m=\frac{2AV^2 b}{n-1+t}.
 \tag{10}
```

Indeed the signed weights at positive nodes must evaluate a polynomial at zero times $-m$, and interpolation at distinct nodes is unique. Every subsequential limit is the same. This gives convergence of the whole sequence.

At $b=n$, the contacts are the Chebyshev points of [Band §5](Band.md). On that grid the positive-node weights have magnitude 2 in the interior and 1 at the far endpoint. This proves (2) and the total mass is $4n AV^2$. In particular every sequence at minimum bandwidth pays **$2n$ times** the unrestricted variance penalty.

Equality in (5) and (6) also fixes the positive part of $\gamma$. It has mass $p=V^2/m$ at $\xi=m/V$ by equality in Cauchy–Schwarz. This accounts for all $m$ units of the second-moment measure at $y=0$. At minimum bandwidth the escaping first moment $V$ therefore comes from probability asymptotic to $e/(2A)$ near $x=2AV/e$ in relative scale. This statement concerns a neighborhood of positive scaled energy. Low energies are outside it.

**Where a finite sample can miss the cost.** Take fixed $`0<\eta<y_1(t)`$. On $y>\eta$ the inverse weight $1/y^2$ is bounded. Undoing the change of measure in (10) gives
$$
 \frac{\mu(X>\eta U)}{e^3}
 \ \longrightarrow\ \frac{m}{\mathcal B^2}
     \sum_{j=1}^n \frac{\nu_j}{y_j(t)^2}.                               \tag{11}
$$
Thus even at minimum bandwidth the highest scale carries probability of order $e^3$, although it carries a fixed share of the leading variance. For independent direct energy readings of fresh launches, seeing one such event with a fixed probability strictly between zero and one requires order $e^{-3}$ readings. This follows from the exact miss probability $(1-\mu(X>\eta U))^k$ in $k$ trials. It does not bound other inference protocols.

## 5. Attainment of every point on the curve

For each $t\ge1$ take the positive contacts from §3 at $s=t$ and their interpolation weights from §4. Define
$$
 N_t=1+\sum_j\nu_j,\qquad J_t=2\sum_{j\ {\rm odd}}\frac{\nu_j}{y_j(t)}.
$$
The discrete measure on the right of (10) with unit mass at zero obeys all of (4), and $N_t,J_t$ are its two costs. Applying (8) at any $s\ge1$ gives
$$
 J_t+(s^2-1)N_t\ge 2(n-1+s)^2,
$$
with equality at $s=t$. For $t>1$ differentiate at this point of tangency, **holding the nodes and weights fixed**. Substitution gives
$$
 N_t=\frac{2(n-1+t)}{t},\qquad
 J_t=2(n-1+t)(n-1+1/t).                                                 \tag{12}
$$
The identities extend to $t=1$ by continuity of the distinct contact positions and Lagrange weights, or by the explicit grid in Band.

Now apply the arbitrary-node construction of [Band §4, equation (7)](Band.md) with these nodes and $h=2(n-1+t)^2/A$. It supplies exact vanishing moments at every sufficiently large allowed $Y$ and
$$
 eY\to V(A+J_t/h),\qquad
 \Lambda/Y^2\to h,\qquad \mathbb E X^2/Y\to V N_t .
$$
By (12), $V(A+J_t/h)=2AVb/(n-1+t)$. Consequently $e^2\Lambda\to8AV^2 b^2$ and $`e\,\mathrm{Var}(X)\to4AV^2 b/t`$ as claimed. The construction uses finite spectra at each step and allows the final layer to have two dimensions. No assumption about robustness of transfer under perturbations of the high energies enters this argument.

## 6. If both resources are capped

Let $e_{\min}(D,F)$ be the infimum excess with dimensionless occupied width at most $D$ and variance at most $F$. Put $`a_*=AV^2`$ and $`t_*=\max\{1,\sqrt{2a_*D}/F\}`$. As both caps tend to infinity, with $L$ fixed,

```math
 e_{\min}(D,F)\ \sim\
 \sqrt{8a_*/D}\left[n-1+\tfrac12(t_*+1/t_*)\right].                     \tag{13}
```

For example, if $`F\ge\sqrt{2a_*D}`$ the bandwidth constraint alone sets the leading price. If $F/\sqrt D\to0$, the leading price is $`2a_*/F`$.

To see the intermediate case, take any subsequence with $`\sqrt{2a_*D}/F\to u`$ finite. In units of $`\sqrt{8a_*/D}`$ a bounded candidate price forces bounded $e^2\Lambda$. Pass to a further subsequence where it converges. The two bounds in §1 require the limiting price in those units to be at least
$$
 b(t)\max(1,u/t),\qquad b(t)=n-1+(t+1/t)/2 .
$$
The minimum occurs at $t=\max(1,u)$ since $b$ increases and $b/t$ decreases. For the reverse inequality use §5 at this fixed $t$ and choose $Y=2\pi N$ just below $(1-\epsilon)\sqrt{D/h}$ for any fixed $0<\epsilon<1$. The limiting coefficients then satisfy both caps with room to spare. Take $\epsilon$ down to zero.

If the ratio tends to infinity, Spread gives the lower bound $`2a_*/F`$ to leading order. For any fixed $t$ choose $Y$ just below $(1-\epsilon)F/(V N_t)$ in §5. The variance fits and the width is $O(F^2)=o(D)$. The limiting upper coefficient of $1/F$ is at most $`4a_*b(t)/(t(1-\epsilon))`$. Let $t$ grow after the cap limit and then $\epsilon$ decrease to zero. This proves (13) along every subsequence with a limiting ratio, hence in general.

## Replay

The [standard-library script](rigidity.py) checks (7), the contact interpolation sums in (12) and the two limiting coefficients for 60 choices of degree and rational deformation. It uses $R_s(y)^2+4y(1-y)Z_s(y)^2=W(y)^2$, where $Z_s$ comes from the imaginary part of the same numerator after dividing by $\sin u$. The positive contacts are the roots of $(y-1)Z_s(y)$. Reducing a rational function modulo this polynomial gives its exact interpolation polynomial, including when the individual nodes are irrational. The [transcript](rigidity.txt) reports selected values. The asymptotic proof and the general contact identities are analytical.
