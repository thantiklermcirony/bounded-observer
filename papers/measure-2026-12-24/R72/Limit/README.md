# What survives a change of the grid?

**R72 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [First arrival](../Cone/README.md) · [R71 inverse](../../R71/Inverse/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Limit.lean) · [Compiler](Lean-log.txt)

**The central result of R72.** Two readings at one station can identify four laws when the timing of their updates is fixed. Vary that timing within a specified family and a flat model can reproduce both readings of a hyperbolic model exactly. Measuring the same disturbance twice along its path gives a quantity whose leading limit is independent of the timing change. Its variation along the path tests the Universal Hyperbolic Law (UHL).

This chapter studies the classical centers of a sharp signal on refining discrete systems. A [separate two-station quantum argument](Two.md) includes measurement disturbance and delivery of the earlier reading for the finite case.

## 1. Change one assumption

Take $N$ sites, $h=1/N$, $z=1$, $u_0=0.15$, and the [one-sided launch](../Cone/README.md) with the first changed site at distance $N/4$ and $\phi=\alpha h$. Assume $N$ divisible by eight. The disturbance travels along the unique shortest path towards the receiver. Compare its first effect after $N/8$ and $N/4$ steps. Both stations are initially quiet. Use passive measurement for the mathematical comparison.

In the radial drift move the fraction $\beta$ before the angular update and the remainder after it, with

$$
\beta=\tfrac12+\kappa h/(t+h/2).
$$

The original experiment used $\kappa=0$. Any fixed finite $\kappa$ gives positive fractions for sufficiently fine grids. For bounded smooth data the midpoint radius changes by $O(h^2)$ and the angular drift and its momentum update by $O(h^3)$ during one time step. The two radial displacements change by compensating amounts up to $O(h^3)$. The leading smooth equations agree. This observation is a local consistency check. The leading edge we will read is a much smaller quantity than a typical field value.

At an incoming transition let $u$ denote the free radius, $d$ the neighbour's radial lag and $y$ its angle. These are the **physical coordinate differences**, including the launch amplitude. Start at $d=0,y=\alpha h$. With $m=c_n t/(t+h/2)$, $s=S(u)$, $c=S'(u)$ put

$$
A=m[d+c S(u-d)(1-\cos y)],\quad B=m s S(u-d)\sin y,\quad
w=u+\beta[hv/(t+h/2)-A].
$$
$$
d_+=A-(1-\beta)B^2 S'(w)/S(w)^3,\quad y_+=B/S(w)^2,\quad u_+=u+hv/(t+h/2).
$$

This follows by subtracting the free update. No bulk solution outside the past of the leading edge is required.

## 2. An exact finite ambiguity

At $N=64$, $v=6$, take $q=-1,\kappa=0,\alpha=1$. The final lag and turn in millionths are approximately **9.433556 and 441.379947**. Now set $q=0$. Allow $4\le\kappa\le5$ and $0.9\le\alpha\le1.05$. The [interval calculation](check.py) establishes the following strict inequalities with the same target.

1. For every such $\kappa$, the two amplitude endpoints bracket the target turn. The derivative of the final turn with respect to amplitude is positive throughout the rectangle. The script propagates degree-one series over 32 split-parameter cells.
2. At $\kappa=4$ the final $d/y^2$ is below the target ratio for every allowed amplitude. At $\kappa=5$ it is above. These checks use 64 amplitude cells.

There is a unique matching amplitude at each $\kappa$, varying continuously by strict monotonicity and continuity on the compact rectangle. Along that curve the ratio must match somewhere. Since the nonzero turn already matches, the lag also matches. Both fronts arrive at the same tick. All earlier free central readings at the final station are identical. A perfect classifier based on this first record alone therefore fails in the enlarged family. This says nothing about distinguishing the models from a later wave or their quantum variances.

## 3. A second station solves this ambiguity

Compare the two leading turns $y_1$ and $y_2$ of that same launch. For $N=64$, $0\le\kappa\le5$, $5.94\le v\le6.06$ and $0.7\le\alpha\le1.3$, allow an absolute reading error of $2\cdot10^{-8}$ at each station. The receiver can use the following bounds on $y_2/y_1$.

| Field label | Finite ratio including errors | Limiting ratio with ideal readings |
|---|---:|---:|
| $+1$ | 0.675–0.715 | 0.715–0.724 |
| $0$ | 0.497–0.546 | 0.545–0.547 |
| $-1$ | 0.383–0.441 | 0.433–0.438 |
| $-2$ | 0.306–0.366 | 0.356–0.362 |

Within each column every interval is disjoint from all the others. The finite test multiplies the eight successive factors $y_+/y$ directly. It encloses $\sin y/y$ between $1-y^2/6$ and 1 and checks both actual readings above $10^{-4}$. The amplitude range is propagated together, with 32 speed and four timing cells. The tolerance factors are applied to the two terminal readings. The limiting calculation below uses 512 speed cells. The first station may send its record to the second for later comparison. That requires matched angular units, reliable identification of the same pulse, and a way to avoid disturbing the transmitted field. The [two-station construction](Two.md) bounds the disturbance under explicit quantum assumptions.

## 4. Why the first score retains a dependence on the split

Keep the physical travel interval fixed as $h\to0$. Use $x=\log t$ and scaled differences $D=d/(\alpha^2h^2)$ and $Y=y/(\alpha h)$. The first half kick gives, to errors $O(h)$,

$$
D(0)=S(u_0)S'(u_0)/8,\qquad Y(0)=1/2 .
$$

For each subsequent full kick $m=1-h/(2t)+O(h^2)$, $w=u+hv/(2t)+O(h^2)$ and $\Delta x=h/t+O(h^2)$. At bounded scaled variables, expand $S(u-d)=s+O(h^2)$ and

$$
s^4\frac{S'(w)}{S(w)^3}=sc+\frac{hv}{2t}(-qs^2-3c^2)+O(h^2).
$$

The order-one angular contributions to the $D$ update cancel. The next terms give the following limiting system, with a local residual $O(h^2)$ per full step after scaling.

$$
u'=v,\quad Y'=-(1/2+vc/s)Y,\quad
D'=-D/2+Y^2[(1+4\kappa)sc+v(qs^2+3c^2)]/4.
$$

Primes on dynamic variables denote derivatives in $x$. The limiting path lies in a compact positive chart with $u\in[0.15,1.51]$. The triangular equations have bounded solutions on $0\le x\le\log(5/4)$ for bounded parameters. On a closed tube about these solutions, the divided recurrences extend smoothly to $h=0$ by the sine and cosine series, have derivative in the scaled state bounded by $1+Ch$ in maximum norm, and have bounded second Taylor remainders. Iterating $e_{n+1}\le(1+Ch)e_n+C'h^2$ from $e_1=O(h)$ gives $O(h)$ total error and keeps the recurrence in the tube for sufficiently small $h$. This is convergence along the leading path. No convergence theorem for every field value or for the quantum circuit follows.

Write $f=c/s$ and $R=D/Y^2=d/y^2$. At $u=u_0+vx$ the solutions are

```math
Y(x)=\frac{S(u_0)e^{-x/2}}{2S(u)},\qquad
R(x)=e^{x/2}S(u)^2\left[
\frac{f(0)}{2}+\frac14\int_0^x e^{-a/2}\{(1+4\kappa)f(a)+v[q+3f(a)^2]\}\,da
\right].
```

Here $f(a)=S'(u_0+va)/S(u_0+va)$. The timing change has survived in $R$ because the radial lag is second order in the small angular step. In the replay, at $v=6$ and $\kappa=0$ the flat final score moves from 23.716 at $N=64$ to about 19.424 at $N=16384$, inside the outward-rounded limiting enclosure 19.415–19.429. The interval integrals use 8192 equal cells.

More strongly, at $v=6$ a flat law with $23<\kappa<24$ matches the limiting hyperbolic score for $q=-1,\kappa=0$ by continuity. Take the flat amplitude to be the ratio of the two $Y$ values, approximately 0.710558, relative to hyperbolic amplitude one. The leading coefficients of the **two raw readings** now agree. This is an asymptotic example, separate from the exact finite collision above. It lies outside the finite comparison's timing range.

## 5. Return to the bounded composition law

In the same limit, for $t_1=9/8$ and $t_2=5/4$,

```math
\frac{y_2}{y_1}\longrightarrow\sqrt{\frac{t_1}{t_2}}\,
\frac{S(u_0+v\log t_1)}{S(u_0+v\log t_2)} .
```

Neither the common amplitude nor any fixed $\kappa$ appears. The angular equation used only a smooth positive $S$ along the path. With an ideal profile of stations, known speed and common calibration, ratios thus recover the shape of $S$ along the visited interval up to an overall scale. Its logarithmic derivative gives

$$
B=\frac{S}{S'}=\frac{-v}{1/2+d\log Y/dx}
$$

where the denominator is nonzero. One may take the logarithmic derivative of any common positive multiple of $Y$. The [R71 test](../../R71/Inverse/README.md) predicts $dB/du=1-B^2$ in normalized hyperbolic units. Since $dB/du=1-SS''/(S')^2$, passing the test forces $S''=S$ on the regular interval. This is a way to test the extra UHL geometry assumption. An observer with a finite record cannot infer that differential identity on an entire interval without further restrictions.

The turn shrinks like $h$ and the lag like $h^2$. A fixed absolute measurement error eventually overwhelms them. A mathematical limiting ratio alone supplies no infinitely precise instrument. The question of whether a finite wave packet and finite clocks retain a comparable invariant is open.

[Lean](Limit.lean) verifies the split algebra, coefficient cancellations, invariant derivative, normalization, reconstruction and final differential implication. Asymptotic estimates, the continuity argument and interval evaluation remain written or computational steps.
