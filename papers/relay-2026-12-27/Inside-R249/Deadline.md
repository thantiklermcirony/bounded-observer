# The deadline for a message read at one site

**R249 · Main analytical result · Daniel John Murray · 27 December 2026 UTC**

[Guide](README.md) · [Construction](Apparatus.md) · [Clock estimate](Clock.md) · [Numerical comparison](limit.txt) · [Formal scope](Checks.md)

How much time must a finite observer pay to shape a signal and recover the answer locally? In the model below the leading cost beyond the propagation time is proportional to the square root of trip length. Its exact asymptotic coefficient is determined by a one-dimensional integral operator. A change in calibration along the route sets a further ceiling, even with very large instruments.

## 1 · The experiment being optimized

Use the [layered apparatus](Apparatus.md) with $n$ even flight steps. Begin at one position, spread for $r$ layers, travel, collect into one position over $s$ layers, then write on one additional edge. The total write depth is $L=n+r+s+1$. The longitudinal separation is $2n$. The clock has adjacent scalar hoppings bounded by one and can have layer-dependent scalar potentials. The write memory begins blank. Every layer exactly implements an isometry on the preceding one, and the single-port channel factors as in the construction. The receiver can accept only the fast port. During flight slow outputs do not feed back into any later forward layer. No decoding in transit, separate signal, or relay is allowed. The preparation and collecting vectors can be chosen freely within their centered intervals of sizes $2r+1,2s+1$. This is an optimum over this specified family.

We test at a time

$$
 T_n=n/2+\tau\sqrt n,\qquad \tau\ge0
$$

in bulk hopping units. Let $`p_n^*(\tau)`$ be the supremum of the intact probability, optimizing the two integer depths, preparation, collection and the admissible clock. Denote by $G$ convolution on the real line with

$$
 g(x)=\sqrt{2/\pi}\exp(-2x^2).
$$

For $w>0$ write $Q_w$ for restriction to the centered interval of length $w$, viewed as a projection by zero extension. Define $`\Lambda(w)=\|Q_wGQ_w\|`$ and $\Lambda(0)=0$.

**Theorem.** With shared static phases or zero phases,

```math
 \boxed{\lim_{n\to\infty}p_n^*(\tau)=\Lambda(2\tau)^2 .}
```

An equal split $r,s\sim\tau\sqrt n$ attains the limit for $\tau>0$, with a subleading allowance for launch. The construction attains the same limit for the worst of all single inspection times from $T_n$ through $n$ for sufficiently large $n$. The upper bound already holds at the first inspection time. If the deadline exceeds $n/2$ by only $o(\sqrt n)$, reliable arrival has vanishing probability. If the excess grows faster than $\sqrt n$ but is $o(n)$, probability tending to one is attainable.

The square-root cost is for one localized input and one localized output under these constraints. A predetermined distributed launch would change the experiment. The baseline is $2n$ and the leading time is $n/2$, so the limiting speed is four longitudinal index units per time unit. Both units belong to the constructed network.

## 2 · The clock enforces the available width

Take any sequence of machines. If on a subsequence $r+s\ge(2\tau+\epsilon)\sqrt n$ for some fixed $\epsilon>0$, then $L-2T_n\ge\epsilon\sqrt n$. The exponential estimate in [Clock, section 2](Clock.md) bounds the write probability there by a quantity tending to zero. Therefore on any subsequence with positive limiting success, a further subsequence has

$$
 r/\sqrt n\to u,\qquad s/\sqrt n\to v,\qquad u,v\ge0,\quad u+v\le2\tau.
$$

This argument imposes no particular shape on the arriving clock packet. Conversely for $\tau>0$ take $r=s=\lfloor\tau\sqrt n-n^{5/12}\rfloor$ once this is positive. The available margin $2T_n-L$ grows faster than $L^{1/3}$, while the width removed from each instrument is $o(\sqrt n)$. The clock with two tuned entrance edges has probability $1-o(1)$ of having written, uniformly through time $n$ by [Clock, section 4](Clock.md). This is why a bound on the first two entrance sites matters.

## 3 · The limiting operator and the best division of time

After the phases are removed, the screen-to-screen amplitude is $C_n(i,j)=2^{-n}\binom n{n/2+i-j}$. Its optimal scalar amplitude between the two permitted intervals is the largest singular value of the rectangular submatrix. Stirling's formula gives, uniformly for $|i-j|\le B\sqrt n$ with fixed $B$,

```math
 \sqrt n\,C_n(i,j)=g((i-j)/\sqrt n)+o(1).
```

One can also obtain this estimate by the Fourier argument in section 5 with zero offsets. Identify each site with the normalized indicator of a cell of width $1/\sqrt n$. The rescaled piecewise constant kernels converge in squared integral on the two bounded intervals, including the negligible strips swept by the moving endpoints. The operator norms therefore converge to $`\|Q_{2v}GQ_{2u}\|`$. A vanishing interval gives zero by the same estimate.

The Fourier multiplier of $G$ is $e^{-k^2/8}$, so $G$ is a positive contraction. Applying Cauchy–Schwarz to its square root gives

```math
 \|Q_{2v}GQ_{2u}\|^2\le\Lambda(2v)\Lambda(2u).
```

**Why balancing is optimal.** The positive function $\Lambda(w)$ is log-concave on $w>0$. To prove this, for each integer $m\ge2$ take the trace of $(Q_wGQ_w)^m$. It is

```math
 \int_{\mathbb R^m}\prod_{i=1}^m
 \left[{\bf1}_{|x_i|\le w/2}\,g(x_i-x_{i+1})\right]\,d^mx,
 \qquad x_{m+1}=x_1 .
```

The cyclic trace formula follows by composing square-integrable kernels. The integrand is jointly log-concave in the coordinates and $w$, since the interval constraints form a convex set and the other factors are exponentials of negative quadratics. By [Prékopa's marginal theorem](https://rutcor.rutgers.edu/Prekopa/pdf/SCIENT2.pdf), integration preserves log-concavity. For a version requiring a globally integrable function, first restrict $w$ to any compact positive interval. Take the $`m`$th root and then the pointwise limit. The limit is the top eigenvalue by compactness, positivity and summability of the squared eigenvalues. This proves log-concavity.

It follows that $\Lambda(2v)\Lambda(2u)\le\Lambda(u+v)^2\le\Lambda(2\tau)^2$. Equal intervals attain this last bound with the same positive eigenprofile at both ends, by the clock construction and finite-kernel convergence. This proves the theorem. For a smaller or larger order of excess time, repeat the upper bound with arbitrarily small positive $\tau$ or choose $r=s\gg\sqrt n$ leaving enough clock margin and apply the sine bound. The scalar combination of the two inequalities is recorded in [Lean](Record.lean). The spectral and log-concavity arguments are on paper.

## 4 · What the coefficient means

The function $\Lambda$ is continuous by kernel convergence, tends to zero at zero and to one at infinity by testing long nearly constant profiles. It is strictly increasing. A top eigenfunction can be chosen nonnegative, and its zero extension to a larger interval cannot be a top eigenfunction there because convolution is strictly positive on the added strip. This gives a unique delay coefficient for each target in $(0,1)$.

| Limiting intact probability | Additional time divided by the square root of the flight steps | Width per instrument divided by that same square root |
|---:|---:|---:|
| 50% | 0.64723 | 1.29447 |
| 90% | 2.12761 | 4.25523 |
| 95% | 3.17619 | 6.35238 |
| 99% | 7.54292 | 15.08584 |

These are numerical approximations from [two quadrature orders](limit.py). They are asymptotic targets. The separate [finite guarantee](Finite.md) includes clock overhead and uses a simple sine profile. Substituting a small $n$ into this table does not certify its arrival.

## 5 · A reference that changes along the path

Give the signed transverse shift at flight step $j$ the extra phase $e^{i d_j\theta_j}$, $d_j=(-1)^j$. These are fixed edge coefficients along the path. No time-varying external control is applied. A common phase can be removed by matching the preparation and collection links. More generally choose the origin of transverse frequency so $\sum e^{i\theta_j}$ is real nonnegative. Call the resulting wrapped offsets $\eta_j$. Matching this common direction is an explicit resource. Define

$$
 \Delta_n=n-\left|\sum_{j=0}^{n-1}e^{i\theta_j}\right|=\sum_j(1-\cos\eta_j).
$$

Suppose $\max_j|\eta_j|\to0$ and $\Delta_n\to D<\infty$. Then the exact limiting optimum in section 1 becomes

$$
 \boxed{e^{-D/2}\Lambda(2\tau)^2.}
$$

In particular for a linear change $\theta_j=j\beta_n$ with $n^{3/2}\beta_n\to b$, it is $e^{-b^2/48}\Lambda(2\tau)^2$.

**Proof.** Up to a global scalar phase the centered amplitude multiplier is $\prod_j\cos((k+\eta_j)/2)$ since $\sum d_j=0$. We have $\sum\eta_j^2\to2D$ and $\sum\eta_j=o(1)$, using $\sum\sin\eta_j=0$ and the small maximum offset. At $k=q/\sqrt n$ a Taylor expansion of the logarithm gives

$$
 \prod_j\cos((q/\sqrt n+\eta_j)/2)\longrightarrow e^{-q^2/8-D/4}.
$$

The sum of fourth powers tends to zero by the maximum-times-second-moment bound. For every $k\in[-\pi,\pi]$ the squared modulus is at most

$$
 \exp[-\Delta_n/2-(n-\Delta_n)\sin^2(k/2)] .
$$

This follows by bounding each squared cosine by the exponential of minus its squared sine. After rescaling and zero extension the amplitude is dominated by an integrable Gaussian in $q$ since $\sin(|k|/2)\ge |k|/\pi$. Fourier inversion and dominated convergence give uniform entry convergence of the scaled kernels with factor $e^{-D/4}$. The preceding proof applies unchanged, squaring the factor for probability. If $\Delta_n\to\infty$ the bound alone gives vanishing probability regardless of width. For the linear ramp, centering gives $\sum \eta_j^2=\beta_n^2n(n^2-1)/12$ for large $n$, proving the exponent.

The phase ceiling is distinct from an uncalibrated but static common offset. For $b=5$, even unlimited width in this limit cannot exceed approximately $59.4$ percent. A change of phase origin leaves the deficit invariant.

## 6 · Where the physics stops

This calculation accounts for the spread and collection stages under a prescribed local propagation rule. It does not infer a universal metric from the device. A different number of transverse dimensions, another flight kernel, multiple carriers, distributed receivers or a mechanism to correct calibration along the journey can change the law. Its relevance to the Bounded Observer question is specific. Autonomous formation and local readout can coexist with a signal whose reliable speed depends on the size and calibration of the observer.