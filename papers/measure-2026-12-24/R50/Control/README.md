# The first record cannot predict the second

**R50 · Four input controls on a prescribed expanding metric**  
[Exact arithmetic](check.py) · [Transcript](results.txt) · [Finite receiver](../Counts/README.md)

A receiver asked only to recognize a reversal could hardwire the negative of its first answer. Here the same early field history permits **either** late sign. Both preparations have identical initial energy density everywhere, zero net charge and zero initial momentum flux. They differ in the velocity of the field outside the early region. Choose the two signs independently and fairly, keep the preparation labels private and compare all four histories. An early-only predictor then succeeds on the second sign with probability at most one half.

## Gates and free field

Use conformal time $s$, periodic $x=x_1\in[-\pi,\pi]$ and no dependence on the other two coordinates. The scale factor $b$ increases from 1 and stays at most $1.26$. In the ball of radius $R$ centered at zero use gates on $[0,0.6R]$ and $[2.6-0.6R,2.6]$. For the signal mean put
$$
 \phi(0,x)=0,\qquad v=\partial_s\phi,\qquad
 \partial_s v+2(b'/b)v=\partial_x^2\phi .
$$
This uses the first cosine field with a general even profile, hence several spatial harmonics. Work at the same prescribed $b(s)$ for all preparations. Account for other fields by fixing them equally and subtracting any known baseline.

## Explicit profiles for $`0<R\le1/2`$

Take $V=1200/R^2$, $`d,e\in\{-1,1\}`$ and $v(0,x)=V[dD(x)+eE(x)]$. Define these even periodic shapes by smoothing the following bands in $r=|x|$. Entries outside the bands vanish.

| Shape | Band in $r$ | Height |
|---|---|---:|
| $D$ | $0$ to $0.8005$ | $0.295$ |
| $D$ | $0.8005$ to $1.0366475$ | $-1$ |
| $E$ | $1.038$ to $1.7995$ | $-1$ |
| $E$ | $1.7995$ to $3.1005$ | $0.615$ |
| $E$ | $3.1005$ to $3.139115$ | $-1$ |

Convolve each shape on the circle with $`35(1-(x/\epsilon)^2)_+^3/(32\epsilon)`$ of half-width $\epsilon=0.00025$. The kernel is nonnegative and has integral one in $dx$. Each shape separately has zero integral by its band lengths. Their supports stay disjoint. Hence $|v(0,x)|\le V$ and $v(0,x)^2=V^2(D^2+E^2)$ independently of both signs. The normalized spatial mean of the squared velocity is at most $1.5979967375 V^2/\pi$ by convexity under smoothing. The spatial gradient initially vanishes. Integrating the equation shows that $`b^2\int v\,dx`$ remains zero.

## A uniform bound throughout both gates

Let $H=b'/b$ in this paragraph and $r_\pm=v\pm\phi_x$. Then
$$
 (\partial_s\mp\partial_x)r_\pm=-H(r_\pm+r_\mp).
$$
Along either ray the integrating factor $b$ gives the direct term $v(0,x\pm s)/b(s)$ plus an integral of the opposite component with coefficient $-b'(u)/b(s)$. The direct absolute weight is $1/b(s)$ and the integral's absolute weights sum to $1-1/b(s)$. In particular $|r_\pm|\le V$ by iteration, or by applying Grönwall to $`b(s)\max_\pm\|r_\pm(s)\|_\infty\le V+\int_0^s b'(u)\max_\pm\|r_\pm(u)\|_\infty du`$. Therefore $|v|\le V$ for every slot and position.

Throughout the first gate the entire backward interval lies in $|x|\le1.6R\le0.8$, so all fields there agree for fixed $d$. The velocity is exactly the spatially constant solution $0.295d V/b(s)^2$. For this full radius range use the early expansion bound $b(s)\le1/0.97$ for $s\le0.3$. It follows on the reference background
$$
 b'=b^2(1+b^{-3})/w,\qquad
 w=\pi\left/\int_{2^{-1/3}}^1\frac{dt}{1+t^3}\right. >20,
$$
since the integral is below $0.21/1.5$ and $(1/b)'\ge-2/w$. Thus $R^2 d v\ge333.0786$.

Throughout the late gate both direct rays have $1.8\le|x\pm s|\le3.1<\pi$. Both start on the positive $E$ plateau. Even if every indirect contribution opposes them,
$$
 R^2 e v \ \ge\ 1200\left(\frac{1+0.615}{1.26}-1\right)>338 .
$$
The bounds hold after any nonnegative normalized temporal and spatial averaging within the gates. In particular the polynomial gate $16u^2(1-u)^2$ on the rescaled unit interval has physical area $0.32R$. The means obey both size requirements of the [record collection calculation](../Counts/README.md). Its variance and amplifier assumptions are still needed. For same-sign controls replace its requested opposite signs by the actual two labels. The two one-sided Gaussian bounds are unchanged.

**Without the early expansion bound.** For $R\le0.4$ use $D=0.65$ on $[0,0.65)$ and $-1$ on $[0.65,1.0725)$. Use $E=-1$ on $[1.261,1.95)$ and $0.65$ on $[1.95,3.01)$. Smooth as above with $\epsilon=0.005$. Both means and disjointness are preserved. The early interval reaches $0.64$ at most and the late rays lie in $[1.96,3.0]$. Monotonicity and $1\le b\le1.26$ alone give $R^2 d v>491$ early and $R^2 e v>371$ late.

## What the control tests

The independence claim covers any decision from the early ball through its first gate with no side channel from the source. For coherent displacements of the same Gaussian background, identical local means and unchanged covariance give identical early joint distributions for these linear records. A terminal receiving additional remote inputs or waiting into the late domain has more information. The construction tests access to later information. It cannot by itself establish the internal workings of the terminal.

This is a free mean-field control on a fixed background. The initial stresses match across the four choices, but their later stresses can differ. It does not prove that the wave and a gravitating detector evolve self-consistently on a common geometry. The alternative profiles encode their later signs in initial data outside the first causal region.
