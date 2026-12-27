[Reading edition](../README.md) · [R304 overview](../R304.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R304/Deadline.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R304/index.html)

# Replay of R89 at a shorter deadline

Daniel John Murray · R304 · 27 December 2026 UTC · [Exact-width theorem](Order.md) · [Rational checks](../../../papers/relay-2026-12-28/Inside-R304/extreme.py) · [Output](../../../papers/relay-2026-12-28/Inside-R304/extreme.txt)

**Provenance.** [R89 Early](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/return-2026-12-24/R89/Early) gives the general optimization and the full three-stage formula. This appendix checks a special case independently using rational enclosures and gives an error allowance for a proposed test. It counts as a replay of R89.

At the least width for perfect transfer, the binomial law in [Order](Order.md) is forced. Does running the same motion for less time give the best possible approximation? For two stages yes. **For three stages it can lose.** The optimum at two thirds of the perfect-transfer budget is 46.57510654% against 42.1875% for the binomial chain.

## 1 · The exact general comparison

Let $I=[-a,a]$ be the allowed interval for centered dimensionless energies $X=(H-E_c I_{\rm op})T/\hbar$. Thus the bandwidth budget times duration divided by $\hbar$ is $2a$. Require $QX^jP=0$ for $`0\le j<N`$, with $N\ge1$. Across finite devices of unrestricted dimension the largest possible transfer **amplitude** is exactly

```math
 d_N(a)=\min_{\deg p<N}\ \max_{x\in I}|e^{-ix}-p(x)|,
```

where coefficients may be complex. Probability is its square. This optimum is also available to every label simultaneously by tensoring with identity on the label.

For the upper bound subtract $Qp(X)P=0$ and apply the spectral theorem. If only the occupied spectrum is bounded, restrict to the input-generated space before applying the norm estimate. For the lower bound assume $a>0$. A best polynomial exists by finite dimensionality and the distance is positive. Write $r=e^{-ix}-p$ and consider the compact set where $|r|=d_N$. The real-linear functionals $h\mapsto\mathrm{Re}(\overline r h/d_N)$ on polynomials of degree below $N$ at these points have zero in their convex hull. Otherwise strict separation gives a direction that decreases the modulus uniformly near the maximizing set for a small positive perturbation of $p$. The remaining compact set has slack. This contradicts optimality.

Take a convex combination on at most $2N+1$ points by real finite-dimensional convex reduction. Equivalently eliminate affine dependencies until at most that many terms remain. Evaluating also on $ih$ gives complex weights $q_j=\lambda_j\overline{r(x_j)}/d_N$ annihilating all lower polynomials, with $\sum|q_j|=1$ and $\sum q_j e^{-ix_j}=d_N$. Take a diagonal generator with energies $x_j$. Choose endpoint unit vectors $u,v$ with $\overline v_j u_j=q_j$ and $|v_j|=|u_j|=\sqrt{|q_j|}$. They satisfy all required moments and attain the bound. For $a=0$ the answer is zero using distinct endpoints.

**Robust version.** For approximate moment bounds $`\|QX^jP\|\le\delta_j`$, a polynomial $p(x)=\sum c_jx^j$ gives the amplitude bound $\max_I|e^{-ix}-p(x)|+\sum|c_j|\delta_j$. This version can use measured leakage bounds in place of perfect vanishing.

## 2 · Two stages

For $`0<a<\pi`$ the second finite difference at $-a,0,a$ divided by four gives the lower bound $(1-\cos a)/2$. Set $b=\sin a/a$ and $p(x)=(1+\cos a)/2-ibx$. The inequality $|e^{-ix}-p(x)|\le(1-\cos a)/2$ reduces, for $`0<x\le a`$, to

$$
 2\frac{\sin x}x-a\cot(a/2)\frac{1-\cos x}{x^2}\ge b .
$$

The left equals the integral on $0\le u\le1$ of $(2-a\cot(a/2)(1-u))\cos(xu)$. Its weight is nonnegative, so the minimum on that interval of $x$ occurs at $a$, giving equality. The origin follows by continuity and negative values by symmetry. Thus the best probability is $\sin^4(a/2)$ through $a=\pi$ and one thereafter.

## 3 · A sharp three-stage example

Take $a=\pi$. Let $\alpha$ be the unique root of $\tan\alpha=\pi+\alpha$ in $(0,\pi/2)$, and set

$$
 b=\cos\alpha,\qquad c=\frac{1+b}{\pi^2-\alpha^2},\qquad B=c\pi^2-1.
$$

**Achievability.** On the four energies $\pm\alpha,\pm\pi$ use odd signed weights. At $+\alpha,+\pi$ they are respectively $\pi/[2(\pi+\alpha)]$ and $-\alpha/[2(\pi+\alpha)]$. Take the opposite signs at the negative energies. Their absolute sum is one and moments through degree two vanish. The exponential average has magnitude $\pi\sin\alpha/(\pi+\alpha)=\pi b$. The endpoint construction in section 1 therefore realizes this amplitude in four dimensions.

**Upper bound.** Use $p(x)=B-cx^2-ibx$. In $y=x^2$ the squared error is the entire function

$$
 R(y)=1+(B-cy)^2+b^2y-2(B-cy)\cos\sqrt y-2b\sqrt y\sin\sqrt y.
$$

At $y=\alpha^2$ and $y=\pi^2$ this equals $(\pi b)^2$, and the derivative vanishes at the first point. It suffices that $R'''(y)>0$ on this interval and back to zero. Indeed quadratic Hermite interpolation at the double node $\alpha^2$ and the simple node $\pi^2$ gives the constant $(\pi b)^2$. The error has sign that of $(y-\alpha^2)^2(y-\pi^2)$ by three applications of Rolle's theorem to the error minus a multiple of this cubic.

For a reproducible sign check, the terms of $R'''$ from $k=3$ onward are

$$
 (-1)^{k+1}\frac{2 k(k-1)(k-2)}{(2k)!}A_k y^{k-3},\qquad
 A_k=B+2k(2k-1)c-2kb.
$$

The [rational calculation](../../../papers/relay-2026-12-28/Inside-R304/extreme.py) brackets $\alpha$ by the sign of $\sin x-(\pi+x)\cos x$ using alternating series and the identity $\pi=16\arctan(1/5)-4\arctan(1/239)$. It gives $`0.49<B<0.50`$, $`0.1513<c<0.1514`$, $`0.2172<b<0.2173`$. For $k\ge5$, $`0<A_{k+1}<2A_k`$, since $2A_k-A_{k+1}=B+c(4k^2-10k-2)-2b(k-1)$ is positive at five and increasing. The absolute term ratio is at most $20(k+1)/[(k-2)(2k+2)(2k+1)]<1$ on $0\le y\le\pi^2<10$. The tail starting at seven is nonnegative. Outward bounds on the first four terms give

$$
 R'''(y)\ge0.062-0.0087y+0.00039y^2-0.000009y^3\ge0.005.
$$

The last polynomial has nonnegative coefficients in $10-y$. This proves the upper bound. Hence

$$
 0.4657510653683< d_3(\pi)^2=(\pi\cos\alpha)^2<0.4657510653686.
$$

## What could be measured

In the four-level comparison use an initially prepared source vector and a separate detector vector. The squared endpoint components are the absolute weights above. Their relative phases are the signs. At duration $T$, dimensionless energies are $\pm\alpha,\pm\pi$. The equally spaced control uses $-\pi,-\pi/3,\pi/3,\pi$ and binomial weights with alternating signs. It gives $\sin^6(\pi/3)=27/64$. Both meet the same bandwidth budget and the first three moment conditions. The predicted difference is about 4.39 percentage points.

For an example of tolerances, keep the band within $[-\pi,\pi]$ and certify each of the three dimensionless moment norms at most 0.001. The amplitude allowance is below $0.001(0.50+0.2173+0.1514)$, so a true transfer probability over 0.467 contradicts those premises in the stated model. Detector errors and sampling uncertainty must also be controlled. This is a test of a finite quantum bound, shared by ordinary unitary mechanics. The paper reports no experimental outcomes.
