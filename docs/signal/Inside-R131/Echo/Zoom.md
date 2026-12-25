[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R131/Echo/Zoom.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Eight refinements reduce the trial budget

[Echo proof](README.md) · [Calculation](../../../../papers/signal-2026-12-25/Inside-R131/Echo/bounds.py) · [Simulated search](../../../../papers/signal-2026-12-25/Inside-R131/Law/check.txt) · [Lean](../../../../papers/signal-2026-12-25/Inside-R131/Echo/Echo.lean)

A broad return is easy to find. A narrow return changes sharply with delay. Use the first to decide where to look for the second. In the [six-trip model](../Law/Cell.md), this lowers the conservative sufficient budget from 306 trillion binary trials to **88,320,000** while tightening the time tolerance. The comparison is between two analytic upper bounds, not measured speed or a lower bound on other procedures.

## One new observation per refinement

Use the same center, carrier and clock unit. Write $a=w/W$ for packet width in room units in this note. The magnitude prediction at $z=\sqrt2T/W$ is $K((\ell-z)/a)$ on the rising side of the echo, with $K$ from the [proof](README.md). Allow error at most 0.02 on every queried magnitude.

Start with $a=1/2$. Query from 8 to 17 in steps of $1/4$ until the observed magnitude reaches $1/6-0.02$. The true threshold lies at $\ell-1/4$. The first grid point at or above that threshold is no later than $\ell$. If the measured value lies within 0.02 of $1/6$, the true magnitude is within 0.04. Since the slope magnitude in the argument is at least 0.9 from 0.45 to 0.55, the argument differs from 0.5 by at most $0.04/0.9$. Take $z+1/4$ as center. Otherwise bisect the strict bracket once. Use the same rule for a near hit, or use the middle of the remaining bracket plus $1/4$. The time center $m$ is now within $a/8$ of $\ell$.

Given such a center, query only at $z=m-a/2$. The unknown argument $u=(\ell-z)/a$ lies between $3/8$ and $5/8$. On this whole interval $-K'(u)>1/2$. Indeed $1-\cos(2\pi u)\ge1+\sqrt{1/2}$. On the right half, the adverse term is at most $2\pi^2(1-u)(u-1/2)\le2\pi^2(3/8)(1/8)$. The left half has a favourable sign.

Clip the observed magnitude to the attainable interval on this segment. This cannot increase the error. Invert $K$ by twelve numerical bisections, costing no further observations. The argument error is at most
$$
 2(0.02)+\frac{1/4}{8192}<1/24 .
$$
With estimated argument $\widehat u$, the new time center $z+a\widehat u$ has error below $a/24$. Divide $a$ by three and the starting condition holds again. After eight updates the time radius is $1/(16\cdot3^8)<10^{-5}$. Every query remains on the rising side. Width changes are changes of preparation, requiring reproducible background and clock units across attempts. For a given width all runs use the same incoming packet and outgoing reference regardless of bias or added profile.

## Accounting for the cost

The narrowest width is $W/4374$. Use $2\pi\cdot4374/W$ in place of the long-packet frequency bound. The [residual argument](README.md) now gives an ideal continuous-clock error below $3\cdot10^{-9}$. For the [finite clock](Clock.md) use **one shared grid** with $\delta=W/2^{24}$ and $M=2^{44}$. Then $`\|H\Psi\|<39000/W`$, so $b_g\le39000/2^{24}$. The finite complex signal error including propagation is below 0.00015, while the raw additive-constraint residual is bounded by $162000/W$. This last bound is about 0.155 at the smallest $W$. It can be reduced by increasing $W$. The bound on the signal is much stronger because a small out-of-band weight affects bounded tests only a little. At $W=2^{20}$ the finite grid lies within the original $|q|<1024$ interval.

There are at most 37 initial delay queries, one midpoint and eight refinements per setting. At 160,000 independent binary outcomes per axis at each query, the probability that any empirical component misses its mean by more than 0.0135 is below
$$
 2\cdot 6\cdot46\cdot2\exp(-160000\cdot0.0135^2/2)<0.001.
$$
This follows by conditional concentration using fresh trials, followed by a union bound. Combining both components, the finite signal error and another 0.0005 of complex systematic error still costs less than 0.02. The calculation presumes stable preparations and an independent sampling mechanism. The number of ways such copies can arise in the cell has not been derived.

A narrower packet uses more energy spread and tighter spatial control. A smaller state register can still demand long delay evolution. The reduction concerns the number of repeated binary comparisons alone.
