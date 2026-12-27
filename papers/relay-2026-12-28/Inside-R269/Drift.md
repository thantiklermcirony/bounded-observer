# Three settings can reveal where meetings drift

**R269 · [Guide](README.md) · [Numerical check](drift.py) · [Output](drift.txt)**

A detector reports just two kinds of meeting. Did the carriers coincide, or finish one site apart? It discards the site and tick. An observer can still test whether meetings spread away from the midpoint, bound their mean position and estimate their mean squared arrival time. Three settings suffice. Under more specific launch assumptions there is a second result. In the lifetime limit, these three settings at decreasing strength distinguish two equal speed ceilings from two unequal ones.

## 1 · Three recorded probabilities

Launch from $-L,+L$. Write $X$ for the limiting meeting coordinate in units of $L$ and $\tau$ for the time in units of $L$ ticks. The two durations obey

$$
a^2=\tau^2-(X+1)^2,\qquad b^2=\tau^2-(X-1)^2,\qquad
X=\frac{b^2-a^2}{4},\qquad
\tau^2-1=X^2+\frac{a^2+b^2}{2}.
$$

Assume the [R267 position-clock law](Parity.md) in its limiting form. The detector accepts both gaps and removes the carriers at the first accepted encounter. The control settings are known in common units. The law of $(a,b)$ on hits and the total hit probability $P>0$ stay the same across settings. At strengths $(r,s)$ the conditional mean of the gap sign, positive for coincidence, is $\mathbb E[\cos(ra)\cos(sb)]$. Here $\mathbb E$ always conditions on a hit. A preset collection window is allowed. The detector need not transmit any time or position information besides the gap.

Choose $h>0$. Measure the fraction of **adjacent** meetings among hits at each setting.

| Setting | Fraction | Model expectation |
|---|---|---|
| $(2h,0)$ | $A$ | $\mathbb E\sin^2(ha)$ |
| $(0,2h)$ | $B$ | $\mathbb E\sin^2(hb)$ |
| $(h,h)$ | $C$ | $(1-\mathbb E[\cos(ha)\cos(hb)])/2$ |

Check the hit rates too. A setting-dependent filter can fake a change in the population. Even agreement of the rates cannot by itself certify a common underlying law.

**A falsifier at any strength.** Cauchy–Schwarz applied to the two cosines requires

$$
(1-2C)^2\le(1-A)(1-B).
$$

A violation beyond the error budget excludes every common duration distribution with this cosine response. It leaves open which premise failed.

## 2 · Extent, time and signed drift

Form the three numbers

$$
M_h=\frac{4C-A-B}{4h^4},\qquad
T_h=M_h+\frac{A+B}{2h^2},\qquad
J_h=\frac{B-A}{4h^2}.
$$

Put $\mathrm{sinc}(z)=\sin(z)/z$ with value one at zero. Let $\phi_h$ be the average of $\mathrm{sinc}(h\sqrt w)$ over the interval with endpoints $a^2,b^2$, taking its point value if they agree. Integration gives $\cos(ha)-\cos(hb)=2h^2 X\phi_h$. Consequently

```math
\begin{aligned}
4C-A-B&=\mathbb E[(\cos(ha)-\cos(hb))^2],\\
M_h&=\mathbb E[X^2\phi_h^2],\\
T_h&=M_h+\tfrac12\mathbb E[a^2\mathrm{sinc}^2(ha)+b^2\mathrm{sinc}^2(hb)],\\
J_h&=\mathbb E[X\phi_{2h}].
\end{aligned}
```

The first two estimates are always lower bounds for $\mathbb E X^2$ and $\mathbb E(\tau^2-1)$ respectively. In particular $4C>A+B$ proves that some hits occur away from the midpoint. A symmetric pair of lobes can have zero mean drift and still pass this extent test.

For a known upper bound $\tau\le D$, choose $2hD\le\pi$. Set $r=\mathrm{sinc}(hD)$ and $s=\mathrm{sinc}(2hD)$. The sinc function decreases on $[0,\pi]$. Since $0\le a,b\le D$ and $|X|\le D-1$, this gives

$$
\boxed{
M_h\le\mathbb E X^2\le M_h/r^2,\qquad
T_h\le\mathbb E(\tau^2-1)\le T_h/r^2
}
$$

and
$$
\boxed{\left|J_h-\frac{1+s}{2}\mathbb E X\right|
\le\frac{1-s}{2}(D-1).}
$$

In this range zero extent is equivalent to every meeting being at the midpoint. The signed test alone uses just the first two settings. Reversing which species starts on which side reverses the predicted drift for independent uniform directions. It exchanges $A,B$ and preserves $C$ by the substitution $(u,v)\mapsto(-v,-u)$ in the [contact law](Meet.md).

## 3 · How accurate must the counts be?

With $n$ independent accepted hits at each of the three settings, take $\epsilon=\sqrt{\log(6/\alpha)/(2n)}$. All three fractions are within $\epsilon$ of their population values with probability at least $1-\alpha$. Indeed a centered Bernoulli variable has log moment generating function bounded above by $t^2/8$, since its second derivative is a tilted Bernoulli variance at most $1/4$. Exponential Markov bounds in both tails and a union bound give the claim. A validated absolute systematic error per fraction can be added to $\epsilon$.

The sampling errors of $J_h,M_h,T_h$ on this event are at most

$$
\frac{\epsilon}{2h^2},\qquad
\frac{3\epsilon}{2h^4},\qquad
\frac{3\epsilon}{2h^4}+\frac{\epsilon}{h^2}.
$$

Insert these margins before using the boxes. To test the falsifier, minimize the left side and maximize the right side over the three probability intervals clipped to $[0,1]$. Smaller strengths reduce phase bias and amplify sampling errors, especially in the extent estimate.

**Example.** In the limiting uniform-direction model with speed ceilings $0.90,0.35$, $D=3$ and $h=0.25$, [angular quadrature](drift.py) gives $P=0.24826$ and $(A,B,C)=(0.09274,0.24726,0.08728)$. Thus $J_h=0.61807$ against true mean $0.71079$. With $9{,}000$ accepted hits per setting and $\alpha=0.05$, the simultaneous fraction margin is $0.01631$. Even if the measured drift moves down by its full margin, subtracting that margin again in the lower confidence bound leaves a positive mean above $0.026$. Thus the ideal experiment certifies the correct sign with probability at least 95%. This is a sufficient budget. It requires about $109{,}000$ launches in expectation for all three settings at this hit rate. The same budget need not resolve the extent accurately.

These are bounds for the ideal law. Finite separation errors, uncertain exposures and acceptance losses require their own controls. The [position-clock theorem](Parity.md) does not supply a finite-distance rate.

## 4 · With no deadline, which way is the drift?

Now specialize to point launches with independent uniform directions, interior speed ceilings $c_1,c_2$ and lifetime collection on the line. Write $f_c$ for the density

```math
f_c(u)=\frac{\sqrt{1-c^2}}{\pi(1-u^2)\sqrt{c^2-u^2}},\qquad |u|<c.
```

Draw $u,v$ independently from the two densities. Keep weight $K=2(u-v)/[(1+u)(1-v)]$ on $u>v$ only. Its integral is $P$. There $\tau=2/(u-v)$ and $X=(u+v)/(u-v)$. These are the [R263 first-contact weights](Meet.md). In particular $K|X|$ stays bounded. Dominated convergence gives $J_h\to\mathbb E X$ as $h\downarrow0$.

**Sign law.** The sign of $\mathbb E X$ equals the sign of $c_1-c_2$.

To prove it, put $U=|u|$, $V=|v|$, $r=U^2/(1-U^2)$ and $s=V^2/(1-V^2)$. Averaging the incoming weight times $X$ over the four equally probable signs gives $(U+V^2)/[(1+U)(1-V^2)]$ when $U>V$, and the negative expression with the arguments reversed otherwise. Equivalently, away from ties it is

```math
\mathrm{sgn}(r-s)\,[\min(r,s)+g(\max(r,s))],
\qquad g(x)=\sqrt{x(1+x)}-x.
```

The two variables have independent arcsine densities $p_i(x)=1/[\pi\sqrt{x(\gamma_i^2-x)}]$ on $(0,\gamma_i^2)$, with $\gamma_i=c_i/\sqrt{1-c_i^2}$, by changing variables. Suppose $c_1>c_2$. The first variable is stochastically larger since the two laws are scalings of the same unit arcsine law. The signed $g$ term is nondecreasing in its first argument at fixed second argument, and has mean zero for two draws from the second law. Hence its present mean is nonnegative.

Write $S_i$ for the survival functions of these arcsine laws. The signed minimum has mean

```math
\int_0^{\gamma_2^2} x[p_2(x)S_1(x)-p_1(x)S_2(x)]\,dx>0
```

because $p_2>p_1$ and $S_1>S_2$ throughout this interval. This proves the strict positive sign. Interchanging carriers handles the other cases. The conclusion is for lifetime collection. Selecting a subset of velocity pairs can change the answer.

## 5 · The long tail separates equal and unequal ceilings

The second moments over all time need not be finite. The same three bounded gap measurements still probe them. Let $H=\log(1/h)$ and take the large-separation limit **first** at each strength. For equal ceilings $c_1=c_2=c$,

$$
P T_h\sim\frac{4H^2}{\pi^2 c(1-c^2)^2},
\qquad
P M_h\sim\frac{4c H^2}{\pi^2(1-c^2)^2}.
$$

Thus the speed ceiling in this specific family can be recovered without a site record, a time stamp or a measured value of $P$.

$$
\boxed{\frac{M_h}{T_h}
=\frac{4C-A-B}{4C-A-B+2h^2(A+B)}\longrightarrow c^2 .}
$$

For fixed unequal ceilings both quantities instead grow only linearly in $H$. Precisely, with $`c_*=\min(c_1,c_2)`$,

```math
\frac{P}{H}(T_h,M_h)\longrightarrow
8\int_{-c_*}^{c_*}(1,y^2)
\frac{f_{c_1}(y) f_{c_2}(y)}{1-y^2}\,dy .
```

Their limiting ratio is then strictly below $`c_*^2`$. The transition is not uniform as the ceilings approach one another.

**Proof.** Use gap $d=u-v>0$ and mean velocity $y=(u+v)/2$, with unit Jacobian. Now $X=2y/d$ and both durations lie between positive constants times $1/d$. The unfiltered integrals of $\tau^2$ and $X^2$ over $d>h$ are integrals with measure $dd/d$ and respective coefficients

```math
I_g(d)=8\int
\frac{g(y)f_{c_1}(y+d/2) f_{c_2}(y-d/2)}
{(1+y+d/2)(1-y+d/2)}\,dy,\qquad g(y)=1,\ y^2,
```

extending densities by zero. For unequal ceilings $I_g(d)$ tends to the finite displayed coefficient. Use the variable of the smaller support as integration variable. The other density is uniformly bounded there for sufficiently small $d$.

For equal ceilings the two square-root singularities approach each other at both ends. At the upper end put $u=c-x$, $v=c-x-d$. The integrand including the factor eight is

$$
\frac{4g(c)}{\pi^2 c(1-c^2)^2}
\frac{1+O_c(x+d)}{\sqrt{x(x+d)}} .
$$

Its leading integral over $`0<x<\delta`$ contributes the coefficient times $\log(1/d)+O_\delta(1)$ by the substitution $x=d\sinh^2 z$. The error is bounded. The lower end contributes equally and the interior stays bounded. Integrating with $dd/d$ from $h$ to a fixed small constant supplies the factor $H^2/2$.

To justify replacing the filters by this cutoff, for $d\ge h$ every squared sinc or squared average in §2 differs from one by $O((h/d)^2)$. For $`d<h`$ each is $O_{c_1,c_2}((d/h)^2)$ since both durations are bounded below by a positive constant times $1/d$. Integrating these errors against $`I_1(d)\,dd/d`$ costs $O(1)$ for unequal ceilings and $O(1+H)$ for equal ones. Contributions away from $d=0$ are bounded by finite mass and bounded durations there. The subtraction of one in $T_h$ also costs at most constant mass. All these errors are below leading order.

For $c=0.6$ the [numerical check](drift.py) gives $M_h/T_h=0.30951,0.33455,0.34723,0.35360$ at $H=12,24,48,96$ against the limit $0.36$. It evaluates the integrals with stable trigonometric differences. Recovering that ratio from three nearly cancelling measured frequencies at such tiny strengths would be extremely expensive. The asymptotic distinction uses a sequence of three-setting experiments. One finite triple cannot establish a growth law.
