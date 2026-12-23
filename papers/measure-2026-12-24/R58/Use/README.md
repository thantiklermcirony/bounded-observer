# Can the stored sign do work later?

[First write](../Gate/README.md) · [Retention bounds](../Retention/results.txt) · [Einstein and matter equations](../Gravity/README.md) · [Arithmetic and geodesic simulation](check.py) · [Results](results.txt) · [Lean algebra](Use.lean) · [Lean log](Lean-log.txt)

**At the nominal setting a second field receives a quarter of the clock's stress for one sign and none for the other.** This is an exact solution in the same gravitating model, with an extra field and a chosen coupling. The first record controls a later redistribution. The clock pays for the output. The combined stress and geometry agree exactly with the original solution on each branch. Gravity alone cannot distinguish whether this second operation occurred.

The number one quarter is a design choice. The construction gives a robust second record, including a check in which the first record alone is changed after writing. It establishes neither biological survival nor the necessity of this memory for every possible system.

## 1. The autonomous switch

Use the R58 first write, with target coordinates $U,r,v,w$. Denote its original clock solution by $Y$ in this note. The first gate is off by $t_0=1.27$. The free continuation $Y$ obeys
$$
 Y_{tt}+Y_t/t-Y_{xx}=0.
$$
Use the first-stage estimates $|Y-\log t|\le4\times10^{-7}$ and $|(\partial_t\pm\partial_x)(Y-\log t)|\le10^{-5}$ at $t_0$, and $\sigma v\ge6\times10^{-7}$ **everywhere** for $t\ge1.77$, where $\sigma=\pm1$. The spatial period is one. The monotone clock has not reached the second window at any earlier point of the first write.

Add a real scalar $b$ with a spatially constant blank $b_0$, $|b_0|\le0.0002$, and zero initial velocity. In the action replace $dU^2$ by

```math
 H^2\,dU^2+db^2,\qquad H=1+k(U)S(v)g_b(b).
```

Keep the first interaction unchanged. The following are smooth material functions with no coordinate-time input.

* $0\le S\le1$ is one for $v\ge5\times10^{-7}$ and zero for $v\le-5\times10^{-7}$. Thus $S'=0$ on both recorded ranges. Both thresholds can move inward or outward by up to $10^{-7}$ provided their new plateaus still cover the recorded values.
* $U_i=\log 2-0.005$, $U_f=\log 2+0.005$, $W=U_f-U_i=0.01$. The nonnegative $k$ is supported in this interval, bounded by 110, with area $\Theta\in[0.50,0.55]$ radians. Nominally $\Theta=\pi/6$. One choice is $`k=(2\Theta/W)\,p(2\min(u,1-u))`$ with $u=(U-U_i)/W$. Here $p$ is a smooth step flat at 0 and 1, zero to the left and one to the right, with $p(s)+p(1-s)=1$.
* $g_b(b)=b$ for $|b|\le0.007$, smoothly bounded by $0.008$ in absolute value. For instance integrate a smooth even cutoff that is one through radius 0.007 and zero from 0.008. This gives $0.12\le H\le1.88$ on the whole target.

On the negative branch $S=0$ throughout the turn. The exact solution is $U=Y,\ b=b_0$. On the positive branch $S=1$ throughout the turn. The two extra target coordinates $U,b$ follow a single curve parameterized by $Y$. The time of the turn will be verified below, so the use of the two plateaus is self-consistent.

## 2. A turn with no missing source of energy

In the linear range of $g_b$ on the active branch set $`\theta(U)=\int_{U_i}^{U}k(s)\,ds`$. Before entry let $U=Y,\ b=b_0$. During the turn use the following formulas, extended also past its end with $k=0$,

```math
 \boxed{\quad b\cos\theta=b_0+\int_{U_i}^{U}\sin\theta(s)\,ds,\qquad
 Y-U_i=\int_{U_i}^{U}\cos\theta(s)\,ds+b\sin\theta.\quad}
```

Differentiation gives $db/dU=H\tan\theta$ and $dY/dU=H/\cos\theta>0$. In particular
$$
 U'=\frac{\cos\theta}{H},\qquad b'=\sin\theta,\qquad
 H^2 U'^2+b'^2=1,
$$
where primes here denote derivatives in $Y$. The bound $|b|\le(0.0002+0.01\cdot0.55)/(1-0.55^2/2)<0.007$ closes the linear-range check throughout the gate. The exit parameter $Y_f=Y(U_f)$ satisfies

```math
 Y_f-U_i=\frac{\int_{U_i}^{U_f}\cos(\Theta-\theta(s))\,ds+b_0\sin\Theta}{\cos\Theta}
 <0.012.
```

The curve is a unit-speed geodesic of $H^2 dU^2+db^2$. Indeed
$$
 U''+(H_U/H)U'^2+2(H_b/H)U'b'=0,\qquad
 b''-HH_b U'^2=0.
$$
Composing with the free wave $Y$ in the matter equation gives the geodesic equation times $Y_t^2-Y_x^2$ plus the tangent times the free equation, both zero. The equation for $v$ receives no new force because $kS'=0$ on the actual trajectories. The earlier interaction stays off. All other original fields follow their original solution.

For any two spacetime directions $\mu,\nu$,
$$
 H^2 U_\mu U_\nu+b_\mu b_\nu=Y_\mu Y_\nu.
$$
This preserves the entire stress tensor, including the flux, at every event. The original metric therefore solves the full coupled equations with these fields. The initial data and the constructed solution match smoothly at entry and exit. The target metric is positive and at least $C^3$, so local uniqueness for the wave system identifies the solution on successive finite intervals.

After the active turn,

```math
 U=U_f+\cos\Theta\,(Y-Y_f),\qquad
 b=b_f+\sin\Theta\,(Y-Y_f),\qquad b_f=b(U_f).
```

The two stress tensors are now separately $\cos^2\Theta$ and $\sin^2\Theta$ times the former clock stress. This includes the local normal energy and all pressure components. The corresponding scalar kinetic action splits in exactly those proportions. For example on $2.1\le t\le2.3$ the output alone contributes

```math
 \frac12\int_{2.1}^{2.3}\!\!\int_0^1 t(b_t^2-b_x^2)\,dx\,dt
 \ \ge\ \frac{0.2}{2}\,2.1(1/2.3-10^{-5})^2(0.5-0.5^3/6)^2>0.009
```

on the active branch and zero on the inactive one. The action uses unit transverse periods. These fractions concern the clock sector only. There is no assumption that the expanding spacetime has a conserved total energy.

## 3. Gate timing and no re-entry

Let $Z=Y-\log t$, $p_\pm=Z_t\pm Z_x$. Then

```math
 (\partial_t\mp\partial_x)(\sqrt t\,p_\pm)=-p_\mp/(2\sqrt t).
```

Along either characteristic the sup norm of the pair multiplied by $\sqrt t$ is bounded by its initial value plus the integral of that norm against $dt/(2t)$. Grönwall gives $|p_\pm|\le10^{-5}$ forever. Hence the spatial variation away from the mean is at most $5\times10^{-6}$ on the circle. The exact zero-mode solution gives
$$
 |Y-\log t|\le 5.4\times10^{-6}+1.27\times10^{-5}\log(t/1.27).
$$
The corresponding upper and lower envelopes of $Y$ are increasing forever. Through $2.4$ the error is below $2\times10^{-5}$. Both null derivatives of $Y$ are positive during that time. The same holds for $U$ since $U'\ge(1-0.55^2/2)/1.88>0.45$.

* At $1.27$ the lower envelope already exceeds $\log(1.25)+0.015$, the end of the first gate. Until the second gate $U=Y$. From then on $U\ge U_i$. Thus the first interaction cannot restart.
* At $1.98$ the upper envelope lies below $U_i$. At $2.02$ the lower envelope exceeds $\log 2+0.0098$, above both possible exits $Y_f<\log 2+0.007$ or $U_f$. Thus all activation is after global retention, and **neither gate can reopen**, even if the local clock eventually loses monotonicity.

This verifies the construction by substitution in the coupled system. There is no need to send the status of one point to another when the second gate opens.

## 4. A delayed, local decision

Read when the **actual** clock shows $U_f+0.10$ with error at most $0.01$. At $t=2.02$ both branches have $U-U_f<0.09$. By $2.4$ even the lower bound is greater than $0.11$ and stays so thereafter. To check the latter, use $\log(2.4/2)\ge0.4/2.4$ and the bound for $Y_f$. A fixed-location read in the window therefore exists and occurs during timelike clock operation. A local value of $b$ suffices.

| Recorded sign | Output in the read window | After absolute read error at most 0.020 |
|---|---:|---:|
| Negative | $|b|\le0.0002$ | at most $0.0202$ |
| Positive | $`b=b_f+\tan\Theta\,(U-U_f)>0.0447`$ | above $0.0247$ |

Indeed $b_f\ge-0.0002/\cos\Theta>-0.00025$ and $\tan\Theta\ge0.5$. The threshold **0.022** has a strict margin. All later times $t\ge2.4$ also give the same sign decision using just $b$. After exit its conserved free charge $`\int_0^1 t b_t\,dx`$ is zero or $`\sin\Theta(1+1.27\,\overline{Z_t}(1.27))>0.479`$. This global check is not needed to read the local value.

**Does the original record change the outcome?** Hold a single original solution fixed up to $t=1.80$. On that Cauchy slice compare preparations differing only by a constant shift $v\mapsto v+c$, leaving its velocity unchanged. Both gates are off. All momenta, spatial gradients, gravitational constraints, stress and the instantaneous shift charge agree. Choose $c$ by the maximum or minimum of the free $v$ on the compact slab $[1.80,2.02]$ so the shifted trajectory lies entirely in the desired plateau there. The same exact construction then gives either output with the same original $w$, original free clock, blank and metric. No later recrossing is possible. This is an alternative initial-data test, not a protocol for physically imposing a global shift at zero cost. Replacing a nonuniform $v$ by a spatially constant field would generally change its stress.

## 5. Is this just a change of coordinates?

On each individual plateau the metric $(1+k(U)b)^2dU^2+db^2$ in the linear region is locally flat. A single turn can be straightened by changing field coordinates. Declaring a new coordinate to be a detector would be weak evidence by itself.

There is an invariant comparison across the two plateaus. In the target, take the active geodesic from $U_i$ to $U_f$ at fixed positive plateau $v$ and fixed other fields. Return along the inactive geodesic at a fixed negative plateau $v$, joining their endpoints by straight paths in $v,b$ at $U_i$ and $U_f$. These connectors have zero connection in the displayed coordinates because the smooth gates and first derivatives vanish there. The inactive path has the same property. Parallel transport therefore sends the initial unit $U$ direction around this closed loop to $`\cos\Theta\,e_U+\sin\Theta\,e_b`$. The outgoing tangent gives this vector on the active segment because the tangent to a geodesic is parallel. The angle is independent of coordinates. No single Euclidean change of variables removes the turn on the whole comparison.

The loop compares possible target paths. It is not a laboratory transport experiment. Assigning a physical output to $b$ still requires a designated axis, for example calibration in the downstream frame of the bypass path. A detector coupled only to the metric is blind to this additional operation. Letting the selector graze the transition would introduce a $v$ force. Allowing initial spatial noise or velocity in $b$ breaks the single-geodesic construction. Neither case is covered by the error margins.

The nominal $6\times10^{-7}$ floor leaves room for threshold error. If a contaminated first write supplies only $5.412\times10^{-7}$, the fixed $5\times10^{-7}$ plateau still works, provided the clock bounds and free continuation also hold. The smaller margin cannot cover the full nominal threshold uncertainty at the same time.

## Replay

Run `python check.py` for rational bounds and an independent numerical integration of the geodesic equations. The latter is a check, not the proof of the transfer. Run `lean -DwarningAsError=true Use.lean` with Mathlib for the quadrature derivatives, geodesic algebra, stress identity, nominal split and read inequalities. The spacetime construction, clock bounds and holonomy argument above are analytic.
