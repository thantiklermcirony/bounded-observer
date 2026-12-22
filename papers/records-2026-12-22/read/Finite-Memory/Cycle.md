[All studies](../../ORDER.md) · [Original source](../../collection/Finite-Memory/Cycle.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How much can a pulse write and then clear?

[Guide](README.md) · [Read the loop](Route.md) · [Quantum meter](Meter.md) · [Numerics](../../collection/Finite-Memory/cycle.py) · [Results](../../collection/Finite-Memory/cycle.txt)

A finite train of pulses can have zero total change in the potential and leave a measurable change between pulses. The return pulse also gravitates. Here we optimize the intermediate change **after reserving enough space for the return pulse and a specified waiting time**.

## The physical problem

Use an ordinary Maxwell field with canonical kinetic term, Einstein gravity, light speed one, and a unit coordinate two-torus. Take

```math
 ds^2=-du\,dv+r^2(u)(dx_1^2+dx_2^2),\qquad
 A=X(u)\,dx_1,\qquad \Gamma=4\pi G_{\rm N}.
```

This is the one-way bare beam of the [optical calculation](../Live-Relay/Area.md). The position and clock backgrounds of the [collision experiment](../Live-Relay/Equations.md) are absent. Maxwell's divergence vanishes since the only contravariant field components involve $v,x_1$ and the fields depend only on $u$. The field is null. Its only stress component is $T_{uu}=(\partial_u X)^2/r^2$. The only Ricci component is $R_{uu}=-2\partial_u^2 r/r$. Hence
$$
 -\partial_u^2 r=\Gamma(\partial_u X)^2/r .
$$
The two signs of a pulse give identical geometry.

Use $R=r(0)$, $s=u/L$ and $y=r/R$. Define $f=\sqrt\Gamma L|\partial_u X|/R$, with derivatives below in $s$. The comparison problem is
$$
 -y''=f^2/y+F,\qquad y(0)=1,\quad y'(0)=0,\quad
 y(T)\ge\eta,\quad 0<\eta<1,\quad F\ge0 .
$$
Require a regular positive solution throughout. $F$ allows extra integrable focusing and is zero in the bare beam. Concavity gives $1\ge y\ge\eta$. The null energy integrated over the transverse cell and affine interval is $R^2\int f^2 ds/(\Gamma L)$ for the beam.

Write in $I_1=[0,1]$, wait $d>0$, reset in $I_2=[1+d,1+d+w]$, then leave a safety interval $g>0$ up to $T=1+d+w+g$. Beam strength is zero outside the two intervals. For a monotone write and its opposite reset,
$$
 Q=\sqrt\Gamma|\Delta X|/R=\int_{I_1} f=\int_{I_2} f.
$$
A sign change inside an interval can only decrease its net change at fixed $f$. Reset restores $X$, leaving the gravitational convergence and a propagating radiation train. There is no assertion about thermodynamic deletion.

## A sharp theorem for multiple intervals

Take finitely many disjoint positive-length intervals $I_i$ in $[0,T-g]$ (shared endpoints allowed), $f\ge0$ square integrable and supported on their union. Prescribe positive demands $d_i$. The largest common scale $q$ with all $\int_{I_i}f\ge qd_i$ is attained by one profile up to null sets. All the inequalities become equalities. This solves the exact ratios problem.

For simplex weights $\lambda_i\ge0$ with sum one let $a=\sum_i(\lambda_i/d_i)1_{I_i}$. Choose a positive $b$ and integrate backwards
$$
 z(T)=0,\qquad z'(T)=-b,\qquad z''=a^2/z .
$$
Use the affine solution after the last active interval and define the quotient as zero where $a=0$. Thus $z\ge b(T-s)$ and the denominator stays positive on the active set. For any admissible control put $x_i=\int_{I_i}f/d_i$. Completing the square and integrating the derivative of $z'y-zy'$ gives

```math
 \boxed{\displaystyle
 2\lambda\cdot x=-z'(0)-b\,y(T)-
 \int_0^T\left[\frac{z}{y}(f-a y/z)^2+zF\right]ds .} \tag{1}
```

Products with $a/z$ are zero on the idle tail. The identity uses only absolutely continuous first derivatives. Every $\lambda,b$ gives a global upper bound on twice the minimum of the $x_i$, namely $-z'(0)-b\eta$.

**First make the square zero.** For fixed $\lambda$ solve
$$
 y''=-(a/z)^2 y,\qquad y(0)=1,\qquad y'(0)=0 .
$$
There is exactly one $b$ for which $\min y=\eta$. The minimum depends continuously on $b>0$ and tends to one as $b\to\infty$. For small $b$, suppose $y\ge\eta$ throughout. Let $E$ be the right end of the last positive interval of $a$, $a_0$ its value, $D=T-E$, $`C=\max(1,\|a\|_\infty)`$. For $0\le t\le bD/C$ and $b$ small enough this lies within that interval and
$$
 z(E-t)\le bD+bt+a_0^2 t^2/(2bD)\le 2bD.
$$
But $`1-y(T)=\int (T-s)(a/z)^2y\,ds\ge\eta a_0^2/(4Cb)`$ contradicts $1-y(T)\le1-\eta$. Continuity supplies a root. At the root $y$ is positive and concave, so $y(T)=\eta$. Taking $f=a y/z$ and $F=0$ attains (1). It maximizes $\lambda\cdot x$ over the entire feasible set. Every maximizer saturates the same identity and therefore solves the same linear initial value problem. This proves uniqueness of the control. Two possible roots would give that same control, hence identical $z$ on the final active interval, fixing $b$ too.

**Then match all demands.** This unique root varies continuously with $\lambda$, including at the faces. Bracket the root by arbitrarily close values with minimum below and above $\eta$. Continuity at those two positive values preserves the bracket for all nearby weights. Thus the maximizing $x(\lambda)$ is continuous. Minimize
$$
 H(\lambda)=\lambda\cdot x(\lambda)=(-z'(0)-b\eta)/2
$$
on the compact simplex. In any allowed direction $\delta$ for positive $t$, optimality squeezes the difference quotient of $H$ between $\delta\cdot x(\lambda)$ and $\delta\cdot x(\lambda+t\delta)$. At a minimum take $\delta=e_i-\lambda$. It follows that $x_i\ge H>0$ for each $i$. A zero weight would give $f=0$ on its interval and $x_i=0$. All weights are therefore positive and all $x_i=H$. This proves

```math
 \boxed{q_*=\min_\lambda H(\lambda).}
```

Uniqueness for the maximizing profile follows from (1) with the minimizing weights. Distinct minimizing weights would give the same control. Their two $z$ functions are proportional on each interval. Matching value and derivative across each gap propagates a common ratio, and simplex normalization fixes it to one.

The optimum is also the supremum over smooth compactly supported pulses in the interval interiors. First reduce the optimum by a common factor less than one. The smaller strength gives a larger radius after the first nonzero segment, by the integral equation for $y$ and the monotonicity of $-f^2/y$ in $y$. This gives strict slack at $T$. Approximate the reduced profile on each interval by smooth nonnegative compact profiles, rescaling each to its exact reduced area. Convergence in $L^2$ gives convergence of the squared controls in $L^1$, hence uniform continuous dependence away from $y=0$. Finally take the reduction to zero.

## Near equality forces the shape

Let the optimal profiles be $`y_*,f_*`$ and take the optimal certificate $a,b,z$. Write $k=a/z$, $h=f-ky$, $`\delta=2(q_*-\lambda\cdot x)`$, $A=(1-\eta)/\eta$. By (1),

```math
 \int(T-s)(h^2/y+F)\,ds\le\delta/b,\qquad
 \int(T-s)k^2\,ds\le A .
```

The second bound follows by integrating the optimal focusing equation. The difference $`v=y-y_*`$ has zero initial data and $v''+k^2v=-2kh-h^2/y-F$. The retarded kernel

```math
 G(t,s)=y_*(t)y_*(s)\int_s^t y_*(u)^{-2}du
```

is positive for $t>s$ and bounded by $t-s$ by concavity in $t$ with initial derivative one. Cauchy–Schwarz and the safety interval now give

```math
 \|v\|_\infty\le2\sqrt{A\delta/b}+\delta/b,\qquad
 \|f-f_*\|_2\le\sqrt{\delta/(bg)}+\sqrt{A/g}\,\|v\|_\infty .
```

So a sequence approaching maximum strength must converge in shape, even when other positive sources are allowed.

## Two equal demands

For $d=w=g=1$ and $\eta=1/2$, [cycle.py](../../collection/Finite-Memory/cycle.py) gives $`Q_*\simeq0.3056682`$ against $0.3035890$ for the best pair of constant pulses. At $d=5$ the optimum falls to $0.2271442$. The optimal write grows from $0.25909$ to $0.35363$ at $d=1$. Each early increment focuses the rays for longer. The reported difference between the optimum and a constant profile is small. The global ceiling and its dependence on waiting time are the main results.

The [nine numerical trials](../../collection/Finite-Memory/cycle.txt) match the two areas and the endpoint. The solver guards trial radii below 0.001 during searches. The accepted trajectories stay at or above 0.1 to numerical accuracy. The dual and achieved values differ by about $4\times10^{-14}$ in the unit case. These are floating-point checks of the written theorem.
