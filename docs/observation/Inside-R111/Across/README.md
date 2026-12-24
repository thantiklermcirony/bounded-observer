[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R111/Across/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# One transverse pulse distinguishes two laws that agree on an entire plane

[R111](../README.md) · [Ambiguity and local speed](../Inverse/README.md) · [Background](../../Inside-R110/Through/README.md) · [Rational checks](../../../../papers/observation-2026-12-24/Inside-R111/Across/check.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R111/Across/results.txt)

**Result within a linearized model.** One compact source and one stationary receiver suffice. At a prescribed proper time the signal is larger than a third of a calibrated unit under one law and exactly absent under the other. There is a timing gap exceeding 0.048 model units between their ideal wave fronts. Even a threshold crossing at finite amplitude gives a quantitative parameter estimate.

## 1. The apparatus and the region

Compare the kinetic action of R110 and its extension by
$$
-\frac{\eta}{2\cdot3!}C_{abc}C^{abc},\qquad
C=d\phi\wedge dZ\wedge dX,\qquad 0\le\eta\le12 .
$$
This term and its first variation vanish on all fields depending only on $T,x$. On the written plateau of the stationary clock, before the later interaction, $\phi=\log T$, $Z=x$, $X=\pm1$ is constant and the clock load is $\lambda=1/64$. Choose the common normalization $L(3)=2$. Then

```math
ds^2=L^2(-dT^2+dx^2)+T(dy^2+dz^2),\quad
L=2\sqrt{T/3}\,e^{b(T)},\qquad
b=\frac3{40}(T^2-9)+\frac{T-3}{64}.
```

For $u=\delta X$ the linearized equation is
$$
u_{TT}-u_{xx}-c_\eta^2(u_{yy}+u_{zz})=0,\qquad
c_\eta=\frac{L}{\sqrt T}\sqrt{1-\frac{\eta}{T L^4}} .
$$
Indeed the kinetic time coefficient is $T e^{-\phi}=1$. The added quadratic Lagrangian in coordinate volume is $\eta(u_y^2+u_z^2)/(2T^2 L^2)$. The initial $X$ gradient vanishes on the plateau and $H$ is constant there, so the perturbation has zero linear stress. In material orthonormal units the longitudinal speed stays one and the transverse speed is $c_\eta\sqrt T/L$. At launch its square ranges from one to $3/4$. The background light cone is common to the family.

Use $3\le T\le3.27$, where both $L$ and $c_\eta$ increase, $2\le L<2.4$ and $1\le c_\eta<4/3$. Define

```math
\tau(T)=\int_3^T L(t)\,dt,\qquad
r_\eta(T)=\int_3^T c_\eta(t)\,dt .
```

Start the local proper clock at the common area mark $T=3$. Place the receiver at $(x,y,z)=(1.5,D,0)$, with $|D-0.2900|\le0.0005$. The initial proper distance to the front edge of the source is $\sqrt3 D$. Take both transverse periods at least 2.

Prepare one pulse at the area mark with $u=0$ and

```math
u_T=\varepsilon\,\chi_x(x)\chi_z(z) f(y),\qquad
f(y)=\frac{140}{w}s^3(1-s)^3,\quad s=-y/w,\qquad w=0.006 .
```

Here $\varepsilon>0$ sets the calibrated signal unit. The profile is zero off $[-w,0]$ and integrates to one. The normal derivative is $u_T/2$ at launch. The smooth cutoffs are one for $|x-1.5|\le0.28$ and $|z|\le0.37$ respectively and zero beyond 0.32 and 0.41 respectively. The receiver measures the local change in $X$ relative to its initial value.

The pulse remains inside the plateau. Its longitudinal extent obeys $|x-1.5|\le0.32+T-3$, so $`|x|<T-1`$ and $T<4$. At the receiver the past box has longitudinal radius at most 0.27 and each transverse radius at most $r_\eta\le0.36$. No periodic copy enters. The cutoffs therefore give exactly the same response as data independent of $x,z$.

For the box argument, the local energy is $(u_T^2+u_x^2+c_\eta^2|\nabla_\perp u|^2)/2$. The absolute flux through an axis face is bounded by this energy times the corresponding coordinate speed, by the product inequality. In a box shrinking toward the receiver at these speeds, the boundary contributes no increase. The interior contribution $c_\eta c_\eta'|\nabla_\perp u|^2$ is bounded by a constant times the energy. Zero initial difference thus gives zero difference throughout by integration of the energy inequality. This also proves the support estimate.

## 2. The front actually carries a signal

Use $r=r_\eta$, $c=c_\eta$ and $`U=\sqrt c\,u`$ in the one-dimensional response. With primes denoting $T$ derivatives and $\ell=\log c$,
$$
U_{rr}-U_{yy}=V U,\qquad
V=\frac{\ell''/2-(\ell')^2/4}{c^2},\qquad
U(0,y)=0,\quad U_r(0,y)=\varepsilon f(y)/\sqrt{c(3)} .
$$
To bound the tail set $a=\eta/(T L^4)\le1/4$, $g=3/T+4b'$. Then $a'=-ga$ and
$$
\ell'=b'+\frac{ga}{2(1-a)},\qquad
\ell''=b''+\frac{g'a}{2(1-a)}-\frac{g^2a}{2(1-a)^2}.
$$
Using $b'<0.51$, $g<3.1$, $0\le g'\le0.6$ gives $|V|<1.5$.

Define $s_r$ to be $(r-D)/w$ clipped to $[0,1]$ and let
$$
F(s)=35s^4-84s^5+70s^6-20s^7 .
$$
The free one-dimensional wave at the receiver is $M=\varepsilon F(s_r)/(2\sqrt{c(3)})$ because its initial interval contains exactly this fraction of $f$. At any earlier point in the backward cone, the free response is between zero and $M$ by interval inclusion. The integral correction to $U$ is one half the integral of $V U$ over the backward cone. Its supremum norm there is bounded by $k\sup |U|$, with $k=1.5(0.36)^2/2<0.1$. Thus $\sup|U|\le M/(1-k)$ and at the receiver $|U-M|\le kM/(1-k)$. Dividing by $\sqrt c$ gives
$$
\boxed{\frac13 F(s_r)\le u/\varepsilon\le\frac59 F(s_r).}
$$
The lower inequality is strict when $F>0$. The signal is zero through $r=D$ and positive immediately after. The front time below means the infimum of positive-signal times. No sharp discontinuity is required.

## 3. A robust one-time read

Aim at elapsed proper time $0.541$ with total timing error at most $0.009$. The [enclosures](../../../../papers/observation-2026-12-24/Inside-R111/Across/results.txt) imply $`3.245<T<3.254`$ and

```math
r_1(3.245)>0.29785> D+w,\qquad
r_{10}(3.254)<0.28811<D .
```

Since $r_\eta$ decreases with $\eta$, **all** $0\le\eta\le1$ give $u/\varepsilon>1/3$ and **all** $10\le\eta\le12$ give zero. With additive error at most $0.15$ in the normalized reading, an outcome above $1/6$ excludes $\eta\ge10$ within this family. An outcome at or below $1/6$ excludes $\eta\le1$. In particular the original law and the example $\eta=12$ separate.

For ideal fronts, $r_0(3.238)>0.2905$ with $\tau(3.238)<0.515$. Meanwhile $r_{12}(3.259)<0.2895$ with $\tau(3.259)>0.563$. The proper-time gap exceeds 0.048 over the full placement tolerance.

## 4. Estimating the coupling from a finite reading

Define $P(\eta,d)$ as the proper time when $r_\eta=d$. For $0.2895\le d\le0.2965$ this occurs after $T=3.235$ and before $3.27$ by the calibrated bounds on $r_0$ and $r_{12}$. Differentiating the arrival equation gives

```math
P_d=\frac{L(T)}{c_\eta(T)},\qquad
P_\eta=P_d\int_3^T\frac{c_0(t)}{2tL(t)^4\sqrt{1-\eta/(tL(t)^4)}}\,dt .
```

Here $\sqrt3\le P_d<2.1$. Dropping the reciprocal square-root factor and stopping at 3.235 gives a lower integral bound of 0.00215 by a decreasing right sum. Thus $P_\eta>1/270$ throughout. With exact front identification, a reported onset time within 0.001 and the stated placement tolerance give parameter error below $270(0.001+2.1\cdot0.0005)<0.56$.

A finite threshold also works. Assume a continuous reading with error at most $0.01$ in $u/\varepsilon$ and record any crossing of $1/6$. Such a crossing exists since even $r_{12}(3.27)>D+w$. At that instant the amplitude bounds imply $0.282\le F(s_r)\le0.53$, hence $`0.39<s_r<0.52`$. The crossed distance satisfies
$$
|r_\eta-0.29273|\le0.0005+0.065w=0.00089 .
$$
Invert $P(\eta,0.29273)$ using the reported proper time clipped to the allowed range, with timing error at most 0.001. The mean-value bound gives
$$
\boxed{|\widehat\eta-\eta|\le270(0.001+2.1\cdot0.00089)<0.78 .}
$$
This version does not require detecting the first infinitesimal motion.

## 5. Scope and replay

These are prospective separations in specified model units. The source is supplied initial data. The background, distance, pulse normalization, area trigger, local clock and field detector calibrations are supplied. Only the perturbation equation is linearized. A [separate nonlinear argument](../Nonlinear/README.md) retains the decision in a modified preparation at sufficiently small amplitudes. Finite-amplitude effects, stress of a new detector, and production of the pulse by an autonomous device have no bound here. The extended law is tested on the stated hyperbolic interval. No earlier hyperbolicity or global stability is assumed. No real observation of $\eta$ has been made.

Run **python -B check.py**. The standard-library script encloses the exponential by a positive Taylor sum and a geometric tail bound, encloses square roots by integer arithmetic, and takes left and right rectangle sums with step $1/2000$. It checks the signal and timing inequalities using rational arithmetic. The wave equation and the cone estimate are derived above.
