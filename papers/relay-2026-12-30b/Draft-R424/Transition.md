# Where the reliable record disappears

**Daniel John Murray · Bounded Observer R424 · 30 December 2026 · Asymptotic prediction for review**

[Machine](Supply.md) · [Transport](../Draft-R423/Current.md) · [Checks](transition.py) · [Output](transition.txt)

When the occupancies of the two reservoirs nearly agree, the waiting time law gives an order of growth. We can go further. For a single visit there is an explicit probability curve for the loss of reliability and a sharp exponential rate on its reliable side. Both select the same optimal place to put the mark.

## 1. A limit with no fitted decision threshold

Use the finite line of [Supply](Supply.md), with $U\to\infty$, $\tau=sU$ and $3/4\le s\le1$. Start the left and right occupations at probabilities $p,q$ with $p,q\to r\in(0,1)$, $\Delta=p-q\ge0$. Let $L=1-x$ for a tag at $x\le0$, $D\ge1$ the cut and $b=L+D-1=D-x$. There are no adversarial edits in this calculation. Write $w=r(1-r)$ and
$$
 v=s\nu(d),\qquad A=\tfrac34\nu(\delta),\qquad B=\nu(1-\delta)
$$
using the [transport integral](../Draft-R423/Current.md) for $h=1/8$. The low band has $v\ge A$ and the high band has $v\le B$. Both extrema are attained, since the integrand decreases with $|d|$. We have $A>B>0$. In both bands $v$ is bounded away from zero, as can also be seen by restricting the integral to $[\pi/4,3\pi/4]$.

Suppose
$$
 \Delta\sqrt U\to\kappa\ge0,\qquad b/\sqrt U\to\beta\ge0.
$$
Then, uniformly in the promised signals and times, the crossing probability differs by a vanishing amount from
$$
 \boxed{\quad\Phi\left(\frac{\kappa v-r\beta}{\sqrt{2wv}}\right)\quad}
$$
where $\Phi$ is the standard normal cumulative distribution. On the low band this is the success probability. On the high band it is the error.

**Proof.** Work with unforced occupations as in Supply. The net transfer $Q$ has independent summands bounded by one, mean $\Delta\mu$ and variance
$$
 V\mu-\Delta^2\sum_j\lambda_j^2,\qquad
 V=p(1-q)+q(1-p),\quad \mu=vU+O(\sqrt U).
$$
Thus the variance divided by $U$ equals $2wv+o(1)$. The centered characteristic function at argument $t/\sqrt U$ has log equal to minus $t^2$ times half this scaled variance plus $O_t(U^{-1/2})$. This follows by Taylor expansion of each factor, since each centered increment has absolute third moment at most twice its variance. This proves normal convergence along any sequence for which $v$ converges.

Write $H$ for the initial count on $[x,0]$ and $N$ for the final count on $[1,D-1]$. The former is binomial. The latter is a sum in law of Bernoulli variables with parameters in $[q,p]$. Indeed its generating function is $\det(I+(z-1)C)$, where $C$ is the compression of the evolved one-particle occupation matrix. This follows by expanding in principal minors or averaging the Slater formula over the launch weights. The full matrix is $qI+\Delta\Pi$ with $\Pi$ a projection. Hence the means add to $rb+o(\sqrt U)$ and each variance is $O(b)$. The sum divided by $\sqrt U$ converges in probability to $r\beta$ without independence.

The marked excess lies between $Q-H-N-1$ and $Q-H-N$ under the insertion coupling. As the limiting normal variable has no atom at zero, this unit shift disappears. Compactness of the allowed $(s,d)$ makes the subsequence argument uniform.

## 2. The best mark

The normal argument is nondecreasing in $v$. If $D/\sqrt U\to\eta$ with finite $\eta$, the attainable scaled thresholds satisfy $r\beta\ge r\eta$. Up to rounding the best is

```math
 z_* = r\beta_*=\max(r\eta,\ \kappa\sqrt{AB}).
```

Indeed the two worst standardized margins, before the common factor $\sqrt{2w}$, are
$$
 \kappa\sqrt A - z/\sqrt A,\qquad z/\sqrt B-\kappa\sqrt B .
$$
The first decreases and the second increases. Equalizing them and enforcing the distance constraint gives the stated answer. Choose $b$ as the larger of $D$ and the nearest integer to $`z_*\sqrt U/r`$, and set $x=D-b$. If the distance constraint is inactive the optimal worst error tends to

```math
 \Phi\!\left(-\frac{\kappa(\sqrt A-\sqrt B)}{\sqrt{2w}}\right).
```

An unbounded $b/\sqrt U$ gives vanishing crossing probability on the low band. Indeed $Q/\sqrt U$ is tight while the two nonnegative counts together have mean at least $(r/2)b$ eventually and variance at most $b$ by Cauchy–Schwarz. Thus a sequence of more distant marks cannot improve the limit. The horizon does not fix the physical strength $J$. As throughout this study, $U=JT/2$.

## 3. Many more particles than the crossover needs

Now let $\Delta\downarrow0$ with $X=\Delta^2 U\to\infty$ and $D/(\Delta U)\to\eta<\infty$. In this section $X$ uses $U$ rather than $R=hU/\pi$. Let $e_U$ be the minimum over fixed marks of the maximum single-read error in both bands and the full allowed time interval. Put $`z_*=\max(r\eta,\sqrt{AB})`$. Then

```math
 \boxed{\lim\frac{-\log e_U}{\Delta^2 U}
    =\frac{\big[\max(0,\sqrt A-z_*/\sqrt A)\big]^2}{4w}.}
```

In particular the asymptotic rate for $r\eta\le\sqrt{AB}$ is $(\sqrt A-\sqrt B)^2/(4w)$. This limit concerns vanishing contrast. It is not a fixed-contrast large-deviation formula.

**Proof.** Along a sequence of settings with $v\to v_0>0$, let $Y=Q/(\Delta U)$. For each fixed real $t$,
$$
 \Lambda_U(t)=X^{-1}\log\mathbb E e^{tXY}
   \longrightarrow v_0 t+w v_0t^2.
$$
Use $tXY=t\Delta Q$. Expand the log of the independent-increment product to second order as above. The remainder before division by $X$ is $O_t(U\Delta^3)$. This expansion and its first two derivatives in $t$ hold on bounded intervals, by Taylor expansion of the finite three-point moment functions with bounded derivatives of their logarithms near zero.

For clarity, an upper bound on either rare tail follows by minimizing the exponential moment bound. For the matching lower bound choose a point $y$ strictly inside that tail, and tilt the law by $\exp(tXY-X\Lambda_U(t))$ with $t=(y-v_0)/(2wv_0)$. Under this law the mean tends to $y$ and the variance $\Lambda_U''(t)/X$ tends to zero. Hence a fixed neighborhood of $y$ has tilted probability tending to one. Removing the tilt on a neighborhood of radius $a$ costs at most the exponent $X(ty-\Lambda_U(t)+|t|a)$. Send $a$ to zero then approach the tail boundary. The rate for a tail beginning at a rare threshold $y$ is $(y-v_0)^2/(4wv_0)$. A tail containing the mean or touching it has zero rate by the same interior argument.

For $rb/(\Delta U)\to z$ finite, the scaled sum $(H+N)/(\Delta U)$ can be replaced by $z$ at this speed. Indeed, for every fixed tolerance $a>0$, separate bounded Bernoulli sums give a combined tail at most $4\exp(-c_a\Delta U)$ around $z$ for all large $U$ by Hoeffding's inequality, since $b=O(\Delta U)$ and both mean densities converge to $r$. This decays faster than $e^{-CX}$ for every fixed $C$. Sandwich each failure event between the corresponding tails of $Y$ at $z\pm a$, allowing also the unit insertion shift and then sending $a\to0$. No independence of the three counts is needed.

The low-band error has rate $[\max(0,\sqrt{v_0}-z/\sqrt{v_0})]^2/(4w)$ and the high-band error has rate $[\max(0,z/\sqrt{v_0}-\sqrt{v_0})]^2/(4w)$. The worst choices are $A,B$ by monotonicity. Compactness justifies optimizing over settings because the preceding limits hold on every converging subsequence. Equalize margins as in Section 2 with $\kappa$ replaced by one. Choose $b$ nearest to $`z_*\Delta U/r`$ subject to $b\ge D$. Conversely unbounded scaled distances along a subsequence again give low-band failure tending to one by concentration of $H+N$ and tightness of $Q/(\Delta U)$. These observations prove the optimal rate.

## Scope

The [finite matrix formula](Finite.md) evaluates the count law without enumerating every configuration. The [numerical example](transition.py) compares the normal prediction with deterministic counts and gives the two limiting margins. It does not prove the limits. The number of repetitions, precision in density preparation and calibration in an actual experiment would need a separate analysis. [Repeated ideal copies](Visitors.md) have a matching order bound under the interior assumptions of Supply. The sharp constants above are for a single inspection.
