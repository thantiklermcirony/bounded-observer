[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R132/Mixture/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# When can a mixture hide the law of a clock?

**Daniel John Murray · Bounded Observer R132 · 25 December 2026 · Conditional mathematical results**

[Lean](../../../../papers/signal-2026-12-25/Inside-R132/Mixture/Mixture.lean) · [Dependencies](../../../../papers/signal-2026-12-25/Inside-R132/Mixture/Mixture-log.txt) · [Checks](../../../../papers/signal-2026-12-25/Inside-R132/Mixture/check.py) · [Transcript](../../../../papers/signal-2026-12-25/Inside-R132/Mixture/check.txt)

An instrument sees the time along a whole route. Its parts may respond with different strengths. Can adding more controls reveal the local law?

**One calibration can be worth more than an unlimited number of controls.** With free, jointly varying gains there is an exact way to trade a low power for any higher one. The trade is unique in distribution. A genuinely uniform additive input to a variable background changes the answer. An entire scan of this input identifies the power. Any finite list of levels can still fail, even with every load curve at those levels. For the square-root and logarithmic phase laws we can calculate exactly how much hidden material a rival would need.

## 1. What the observation means

Write the time and the amount of material in fixed units as

```math
 G_r(q,z)=\int (a+q+z\cdot v)^{-r}\,d\mu,\qquad M=\int d\mu.
```

Here $r>0$, the local base $a$ is finite and bounded away from zero, the gains $v$ and controls $z$ have finitely many nonnegative components, and $`0<M<\infty`$. Use bounded $v/a$ for the distribution results. A rival may use another positive measure, base and gains, fixed through all settings. Amount means the total **response weight**. It is a physical length or volume only if independently calibrated that way.

Three operations must be separated.

* A uniform **relative** bias changes $a$ to $a(1+b)$. This is the uniformity on the active region in the R131 savings test.
* A uniform **additive input** $q$ changes $a$ to $a+q$ everywhere. Its relative strength is $q/a$, generally variable.
* A time origin added **after** integration supplies no such calibration. An unknown additive readout constant at each $q$ cancels in the savings $D_q(t)=G_r(q,0)-G_r(q,t e)$ along a chosen ray $e$. When the full ray is available, $\lim_{u\to\infty}D_q(u)-D_q(t)$ restores $G_r(q,t e)$ restricted to $e\cdot v>0$, by dominated convergence. This removes inactive material as well. Finite savings alone need not give the absolute times used below.

A common multiplier on times can be absorbed into $\mu$. Any claimed upper bound on $M$ must use the same normalization as the measurements.

## 2. Exact classification for multiple free gains

At $q=0$, divide by the unloaded time. Put $X=v/a$ under the probability law $a^{-r}d\mu/G_r(0,0)$. Then $F_r(z)=E(1+z\cdot X)^{-r}$. Both candidate gain laws in this section have bounded support. For $`0<r<s`$,
$$
 \boxed{F_r(z)=F_s(z)\text{ for all }z\ge0
 \quad\Longleftrightarrow\quad
 X_s\ \overset{d}{=}\ B X_r,\qquad
 B\sim\mathrm{Beta}(r,s-r),\quad B\perp X_r.}
$$
The equality is of distributions. It does not identify the actual pairing of points on two routes.

**Proof.** For $A,C>0$ and $U\sim\mathrm{Beta}(p,s-p)$ with $`0<p<s`$,
$$
 E[UA+(1-U)C]^{-s}=A^{-p} C^{-(s-p)} .
$$
In the integral with density proportional to $u^{p-1}(1-u)^{s-p-1}$ substitute $y=uA/(uA+(1-u)C)$. The remaining integral is the normalized beta integral. Apply this with $A=1+z\cdot X_r$, $C=1$ and $p=r$ to construct the rival. Conversely at fixed exponent $s$, differentiation at zero gives the mixed derivatives $`(-1)^k(s)_k E X^\nu`$, $k=|\nu|$, with rising factorial $`(s)_k`$. Bounded support justifies the derivatives. Equal transforms give equal integrals of polynomials, hence of continuous functions by uniform approximation on a common compact box. This determines the law. Equality on any open set of settings also suffices by real analyticity.

Adding controls preserves the ambiguity if the same hidden scale affects them all. The scale preserves all ratios of nonzero coordinates. A lower power is possible for a proposed higher-power gain law exactly when that law admits this independent beta factor. A nonzero coordinate fixed at a single positive value in the higher law cannot have such a factor. Indeed for a coordinate $X$ in the lower law,
$$
 \mathrm{Var}(BX)=E[B^2]\mathrm{Var}(X)+
 \frac{r(s-r)}{s^2(s+1)}(E X)^2 .
$$
Thus even one positive, spatially constant relative input in both models rules out equal complete transforms. This extends the mechanism behind the arcsine example of R131. The scalar inclusion belongs to generalized Stieltjes transform theory. [Karp and Prilepkina, *Generalized Stieltjes transforms*](https://arxiv.org/abs/1111.4271)

## 3. A uniform additive input and the difference between finite and infinite scans

For any fixed load, $q^rG_r(q,z)\to M$ as $q\to\infty$ by dominated convergence. Consequently an exact scan on any open interval of $q$ fixes $r$ by real analyticity and the large-$`q`$ limit. Analytic continuation need not be numerically stable. The underlying obstruction can also be seen in section 2. Adding the coordinate $1/a$ would demand a higher-power base $a/B$ under the tilted probability law. Undoing the tilt costs a factor $B^{-s}$ with infinite mean.

**Every finite table can be copied** if the lower base is bounded above, higher bases can have an arbitrarily large finite cap, and higher response weight is unrestricted apart from finiteness. Replace $a$ by $a/B$, retain $v$ and multiply $d\mu$ by $a^{s-r}B^{-s}$. For fixed $B=b$ the transformed integrand including this weight is

```math
 a^{-r}\left(1+b\,\frac{q+z\cdot v}{a}\right)^{-s}.
```

Its beta average recovers the lower law. For $m$ specified settings, the vector of these integrated responses varies continuously on $0\le b\le1$. Its mean can be matched by a probability on at most $m+1$ points **strictly inside** $(0,1)$. Each point gives a finite copy of the original route with a rescaled base $a/b$ and unchanged absolute input coefficient. The copies together constitute one fixed rival.

To see the finite support claim, the mean lies in the relative interior of the closed convex hull. Any supporting linear functional tight at the mean is tight on the entire curve by positivity of the density and continuity. In positive affine dimension take a small simplex surrounding the mean in this hull. Approximate its vertices by finite convex combinations of interior curve points. A sufficiently close approximation still contains the mean. Affine dependence eliminates surplus points until at most $m+1$ remain. The constant case needs just one point. This is a finite cubature argument. [Bayer and Teichmann, *The proof of Tchakaloff's Theorem*](https://arxiv.org/abs/math/0502473)

### Even whole load curves at finitely many offsets can agree

Fix $`0<k<r<s`$ and a bounded nonnegative vector $g$. Write $t=z\cdot g$. Take lower base one and gains $Ug$ with $U\sim\mathrm{Beta}(k,r-k)$ under probability weight. For any finite list of $q$ choose an independent, finitely supported $0<\alpha<1$ satisfying
$$
 E(1+\alpha q)^{-(s-k)}=(1+q)^{-(r-k)}
$$
at the listed levels. The preceding finite support argument applies to $\mathrm{Beta}(r-k,s-r)$. Take $V\sim\mathrm{Beta}(k,s-k)$ independent of $\alpha$ and set

```math
 D=V+\alpha(1-V),\qquad a'=1/D,\qquad v'=Vg/D,
 \qquad d\mu'=D^{-s}\,dP(V,\alpha).
```

The higher base is at most $1/\min\alpha$, and the total weight is $E\alpha^{-(s-k)}<\infty$. Multiplying the higher denominator by $D$ gives $V(1+q+t)+(1-V)(1+\alpha q)$. The beta identity twice gives
$$
 G_s(q,z)=(1+q+t)^{-k} E(1+\alpha q)^{-(s-k)}
          =(1+q+t)^{-k}(1+q)^{-(r-k)}=G_r(q,z)
$$
for **every** load at the listed levels. The coefficient of $q$ in each physical denominator is exactly one. One may also average over any independent bounded distribution of $g$, including noncollinear directions. The lower gains can approach zero on a loaded ray.

For $r=1/2,\ s=1,\ k=1/3$ choose $q=0,15$ and $\alpha=1/15$. The sixth powers of the times are
$$
 G_{1/2}^6=\frac{1}{(1+q)(1+q+t)^2},\qquad
 G_1^6=\frac{1}{(1+q/15)^4(1+q+t)^2}.
$$
They agree at both levels. At $q=3$ the displayed rival gives a strictly greater time for every $t$. A redesigned rival can include that level too.

### Two offsets recover a test under an additional gain condition

Let $P=G_s(q,t e)$ and $Q=G_s(q+d,t e)$ with $d>0$. Under the probability measure $\mu/M$, the integrand of $Q$ is the function $f(w)=w/(1+d w^{1/s})^s$ of the integrand $w$ of $P$. Since $f'(w)=(1+d w^{1/s})^{-s-1}$ is decreasing, Jensen gives the sharp bound
$$
 \boxed{M\ \ge\ \left(\frac{d}{Q^{-1/s}-P^{-1/s}}\right)^s.}
$$
Equality holds for a constant starting denominator. A finite cap lets one reject a proposed power with just two times whenever this required amount exceeds the cap.

Now suppose a lower law generates the data, with $h=e\cdot v>0$ almost everywhere and $\int h^{-(r+1)}d\mu_r<\infty$. Then $P\sim t^{-r}\int h^{-r}d\mu_r$ by dominated convergence and $`P-Q\le rd\,t^{-r-1}\int h^{-r-1}d\mu_r`$ by the mean value theorem. Hence $Q^{-1/s}-P^{-1/s}=O(t^{r/s-1})$. For $s>r$ the required higher amount grows at least as a positive constant times $t^{s-r}$. No fixed finite rival can match these two whole curves. The beta example above violates the inverse moment hypothesis. With $r=1/2$, unit base and unit gain, the two times at $q=0,3$ demand at least $\sqrt{1+t}+\sqrt{4+t}$ units from an $s=1$ rival.

## 4. Exact cost for a finite square-root clock table

Take $N\ge1$ distinct additive settings $q_i\ge0$, write $z_i=\sqrt{1+q_i}$, and ask a logarithmic phase law to copy these unit-weight, unloaded square-root phase times
$$
 \int\frac{d\mu(x)}{x+q_i}=\frac{1}{z_i}.
$$
Here $x$ denotes the rival base. Assume $x\ge L$ for a specified $`0<L\le1`$. There is no assumed upper bound. Define $u=\sqrt{1-L}$ and

```math
 b=\prod_i\frac{z_i-u}{z_i+u},\qquad
 c=\begin{cases}0&N\text{ even},\\
 u(1-b)/(1+b)&N\text{ odd}.\end{cases}
```

**Sharp price.** The least possible amount is

```math
 \boxed{M_*=\sum_i z_i-c.}
```

One unique minimizing distribution uses $\lceil N/2\rceil$ bases. No matching distribution can use fewer. This same distribution minimizes the essential upper bound of the base. For even $N$ the result works for **all positive bases**, with no specified floor. For odd $N$ with unspecified positive floor, taking $L\downarrow0$ gives the infimum as explained below.

For $N=2$ the single base is $1+z_1z_2$. For $N=4$ at $q=0,3,8,15$, the minimum amount is **10**, on the two bases $(37\pm\sqrt{1129})/2$. A rival with base everywhere below $35.30$ is excluded regardless of how much weight is available. The exact certificate is
$$
 1-\left(-\frac{10}{x}+\frac{180}{x+3}-\frac{630}{x+8}
 +\frac{560}{x+15}\right)
 =\frac{(x^2-37x+60)^2}{x(x+3)(x+8)(x+15)}\ge0 .
$$
If all four actual times are within $\epsilon$ of target in absolute units, $M\ge10-1380\epsilon$. This cost bound survives small errors. The exact support threshold above uses exact readings.

### Construction and proof of attainability

Set $j=N\bmod 2$ and introduce polynomials in $z$,
$$
 A(z)=(z-c)^j\prod_i(z+z_i),\qquad
 B(z)=(z+c)^j\prod_i(z-z_i),\qquad H=(A+B)/2.
$$
Since $N+j$ is even, $B(z)=A(-z)$. For $z^2=1+q$ the rational function
$$
 R(q)=\frac{A(z)-B(z)}{z(A(z)+B(z))}
$$
is independent of the sign of $z$. It interpolates the given times and $qR(q)\to\sum_i z_i-c$. We show that it is a sum of positive terms $m/(q+x)$.

Put $m_0=\lfloor N/2\rfloor$. For $k=1,\ldots,m_0$ take the positive root $w_k$ of
$$
 \theta(w)=\sum_i\arctan(z_i/w)-\arctan(c/w)=(k-\tfrac12)\pi.
$$
Indeed $B(iw)/A(iw)=\exp(2i\theta(w))$. The angle starts at least at $m_0\pi$ as $w\downarrow0$ and ends at zero. Thus each level has a root. Each pair $\pm iw_k$ gives two zeros of $H$. For odd $N$ there are two further zeros at $\pm u$ by the formula for $c$, counted as a double zero at zero if $u=0$. These exhaust degree $N+j$. Each positive level therefore has exactly one root, a simple downward crossing. The corresponding bases and residues are
$$
 x_k=1+w_k^2,\qquad
 m_k=\frac{2}{\sum_i z_i/(w_k^2+z_i^2)-c/(w_k^2+c^2)}>0.
$$
For example the residue follows by writing $J=B/A$ and using $4/J'(iw_k)$ at $J=-1$. The denominator displayed for $m_k$ is $-\theta'(w_k)$.

For odd $N$ add the base $L$. At $u>0$ its residue is
$$
 m_L=\frac{2}{\sum_i z_i/(z_i^2-u^2)+c/(u^2-c^2)}>0,
$$
again by $4/J'(u)$. At $u=0$ expansion at $z=0$ gives $m_L=1/\sum_i(1/z_i)$. Thus all poles in $q$ are simple with positive residues. The rational function vanishes at infinity, so its partial fractions give the desired finite distribution with total amount $`M_*`$. Its largest base is $x_1$ for $N\ge2$ and $L$ for $N=1$.

### Lower certificate, uniqueness and the support cost

Write $T(x)=\prod_i(x+q_i)$ and
$$
 W(x)=\frac{(x-L)^j\prod_{k=1}^{m_0}(x-x_k)^2}{T(x)}
 =1-\sum_i\frac{\lambda_i}{x+q_i},
$$
$$
 \lambda_i=z_i^2\prod_{\ell\ne i}\frac{z_i+z_\ell}{z_i-z_\ell}
 \left(\frac{(z_i-c)^2}{z_i^2-u^2}\right)^j.
$$
For the partial fractions, the numerator equals $H(\sqrt{1-x})^2/(x-L)^j$ as a polynomial, by its zeros and leading coefficient. Evaluate at $x=-q_i$ to obtain the residues. On allowed bases $W\ge0$ and its zeros are exactly the constructed bases. Integrating against any match gives the lower bound $\sum_i\lambda_i/z_i$, with equality for our construction. This proves the cost formula and for absolute errors $\epsilon_i$ gives

```math
 M\ge M_*-\sum_i|\lambda_i|\epsilon_i .
```

Close settings can make the error multiplier very large. The estimate does not turn small separations into precise data.

Any minimizer must live on the same zeros. The weights there are unique because a difference of two rational sums on those bases has numerator of degree at most $\lceil N/2\rceil-1$ with $N$ distinct zeros. Moreover every match integrates any $p(x)/T(x)$ of numerator degree at most $N-1$ identically by partial fractions. Fewer than $\lceil N/2\rceil$ bases would allow $p$ equal to the squared product of the linear factors on those bases, with zero integral there and positive integral on the constructed distribution. This proves the support count.

For $N\ge2$, take
$$
 p(x)=(x-x_1)(x-L)^j\prod_{k=2}^{m_0}(x-x_k)^2 .
$$
This has degree $N-1$ and zero integral after division by $T$ on the constructed distribution. If all the mass were below $x_1$, the sign would force it onto the remaining zeros, contradicting the support count. Thus the construction simultaneously minimizes the required amount and maximum base. For even $N$ or $L=1$, $c=0$ and the first angle equation implies
$$
 x_1\ge1+(\min_i z_i)^2\cot^2(\pi/(2N)).
$$
At fixed finite precision this exact growth must be interpreted with the error warning above.

For odd $N$ with only $x>0$, the infimum follows by taking $L\downarrow0$ in the construction and certificate. To check the lower bound without a uniform floor, if all $q_i>0$ use the limiting coefficients directly at each $x>0$. If one $q_i=0$ then $u,c\to1$ with $1-c=O(1-u)$, so the coefficient at that level tends to zero and the others converge. In either case the limiting inequality is pointwise on all positive bases, and integration gives the limiting cost. This argument claims an infimum only.

### Practical separation with bounded errors

Suppose there is independent evidence that the rival has $`0<x\le30`$. In the four absolute readings above use coefficients $(-28,385,-1140,867)$. Their weighted sum of reciprocal kernels is
$$
 \frac{84(x-30)(x-2)^2}{x(x+3)(x+8)(x+15)}\le0.
$$
The target score is $5/4$. Even with absolute errors at most $1/2000$ per reading the score is at least $1/25$, excluding any rival with that cap, regardless of its total amount.

**What if the clock origin is unknown?** Suppose a single arbitrary constant is added to every reading. For $v\ge1$ choose three settings $v^2-1,4v^2-1,9v^2-1$. The ratio of the first drop in time to the second is three for the target. For a single logarithmic phase component the ratio is
$$
 \frac35\frac{x+9v^2-1}{x+v^2-1},
$$
strictly decreasing in $x$. Mixtures average this ratio with positive weights proportional to the second drop. Hence the least possible upper cap for an exact match is $1+v^2$. At that cap a single base $1+v^2$ and weight $5v/3$ match after adding $1/(6v)$ to the rival readout. The differences also tolerate an arbitrary unknown common positive time multiplier.

Take $v=10$ and call the three readings $A,B,C$. The score $-215A+1144B-929C$ cancels the common origin. Its kernel is
$$
 \frac{400000(x-30)}{(x+99)(x+399)(x+899)} .
$$
Every mixture with $x\le30$ scores at most zero. In the target's unit normalization the score is $71/15$. Absolute errors of $1/500$ per reading still leave at least $59/375>0$. These are design values in the mathematical model. Implementing such a range of uniform inputs and independently bounding the base are experimental requirements.

## 5. What this buys an experiment

A finite set of exact clock readings can reject the larger power if one independently bounds the available response weight or the local base. Without such information, the same observations can give exact agreement with the wrong power. For the table in section 4 the two sharp thresholds are jointly sufficient as well as necessary when the restrictions are upper caps. If the aim is to separate laws using savings alone, verify the relative uniformity in R131 or record enough of the load tail to bound the missing baseline. An unknown additive readout offset cannot be used as a local input.

These results concern a specified family of positive inverse-power responses. They do not select a physical exponent, demonstrate that a given instrument implements the family, or establish a universal dynamics. The gain distribution, finite interpolation and residue arguments above are mathematical proofs in prose. No priority claim is made.

## Reproduction and formal scope

Run **python check.py** with Python 3.10 or newer and **lean -j4 -DwarningAsError=true Mixture.lean** in the project's Lean 4.37.0-rc2 mathlib environment.

* The Python checks use exact rational arithmetic for mixed moments, the two-level imitation and the polynomial certificates on 72 families of settings. The independent root and residue reconstructions use floating point. Their test tolerance is separate from any error budget for observations.
* Lean verifies the denominator conversion, the sixth-power match and failure, the variance coefficient, the finite weighted $s=1$ tangent bound, the exact two-reading cost and its witness, the four-point certificate and its integrated consequence, generic finite integration and error bounds, the bounded-base tests and the explicit three-time imitation with a free origin. Every declaration has an axiom report. The continuum and general rational interpolation theorems are outside that formalization.
