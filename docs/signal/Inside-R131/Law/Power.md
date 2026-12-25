[All studies](../../README.md) · [Original source](../../../../papers/signal-2026-12-25/Inside-R131/Law/Power.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# Finding the exponent without knowing the profile or the bias strength

[Six times](README.md) · [Generating cell](Cell.md) · [Finite proof by intervals](../../../../papers/signal-2026-12-25/Inside-R131/Law/power.py) · [Replay](../../../../papers/signal-2026-12-25/Inside-R131/Law/power.txt)

The three time savings give a one-sided test of any positive inverse power. A sweep that includes the unknown matching ratio gives the exponent itself in the ideal model. A finite version gives a quantitative interval and retains cases where the available precision fails.

## Observation contract

Let the travel density respond to local input as $x^{-r}$ with a fixed unknown $r>0$. Keep the common positive measure and nonzero profile $v\ge0$ from the [sign test](README.md). On its support the normalized additive bias per press is a common $b\ge0$. Now let $h\ge0$ control how much extra profile is used on successive presses. For $n=0,1,2$ read the savings

```math
 D_n(h)=\int H_r(1+nb,(1+nh)v)\,d\mu,
 \qquad H_r(x,y)=x^{-r}-(x+y)^{-r}.
```

Write these as $A,B(h),C(h)$. Require finite positive savings and a fixed preparation and time unit. In particular the same $h$ multiplies every part of the unknown profile. The original test was $h=1$. Bias and profile controls have separate jobs.

## The inequality and the equality that identifies the law

For any $x>0,y\ge0$,
$$
 x^{r+1}H_r(x,y)=x-(x+y)\left(\frac{x}{x+y}\right)^{r+1}.
$$
This is concave in $(x,y)$. Indeed, the fraction for a convex combination is the weighted mean of the original fractions with weights proportional to their corresponding sums $x+y$. Apply convexity of $t^{r+1}$ to that mean. The inequality is strict for two different fractions.

Put $d=1+b,\ e=1+2b$. Midpoint concavity along the three settings and integration give
$$
 2d^{r+1} B\ge A+e^{r+1}C .
$$
Consequently
$$
 B\ \ge\ 2^r\frac{A+e^{r+1}C}{(1+e)^{r+1}}
 \ \ge\ \left(\frac{2}{A^{-1/r}+C^{-1/r}}\right)^r .
$$
The last minimum over positive $e$ is at $e=(A/C)^{1/r}$, since the derivative has the sign of $Ce^r-A$. Equivalently
$$
 F_h(p)=(B(h)/A)^p+(B(h)/C(h))^p,\qquad
 F_h(1/r)\ge2.
$$
Equality occurs **exactly at $h=b$**. For every positive part of the profile the fractions in the first step differ unless $h=b$. At that match the three savings are $A$, $A/d^r$, $A/e^r$ by homogeneity. Both inequalities become equalities.

Suppose $b>0$ lies in a compact scanned interval. Define

```math
 p_*=\inf\{p>0 : F_h(p)\ge2\text{ for every scanned }h\}.
```

Each $F_h$ is convex in $p$ with $F_h(0)=2$. At $h=b$ it is strictly convex, since $b>0$. It therefore lies strictly below two between zero and $1/r$. All the other settings satisfy the inequality at $1/r$. This proves

```math
 \boxed{r=1/p_*,\qquad b=\text{the unique }h\text{ with }F_h(p_*)=2.}
```

A rival may choose a different unknown profile, measure, bias and exponent. If its positive bias is also covered, identical data force the same exponent and bias. The shape need not be recoverable. The argument includes the case of a match at a scan endpoint. A zero bias can give three equal readings at the match and invalidates the strict identification step.

In particular, for the six ideal matched square-root readings, $F_1(2)=2$ and $F_1(p)<2$ for $`0<p<2`$. **Every exponent above one half is excluded by that single comparison** in the common uniform-bias model. An unknown bias below or above the scanned range can evade the reverse bound. Independent nonuniformity of the two controls or common hidden gain modulation can destroy the result. The [exact logarithmic imitation](README.md) works across the entire sweep if the bias is allowed to vary with position.

## Finite test with no assumption of an exactly sampled match

Use a separate synthetic design with $h$ from 0 to 2 and a declared range $`0<b\le2`$ for all candidates. The generating square-root cell uses $b=1$ and the profile $K_{W/8}/5$ in place of $K_{W/8}/3$. The largest profile multiple is five, keeping total loading at most three. The common broad bias is still $K_W$. In the [cell integral](Cell.md) substitute $s=(1+nh)/(5(1+n))$. Then $s\le1/3$. The unit ramp integrand has second derivative bounded by 3 using the smaller amplitude. The replay encloses it by 8192-panel rational trapezoids. It pads every saving by $4\cdot10^{-5}$, including the measurement error and a further inference allowance on each of two times.

1. **Upper limit on the exponent.** At $h=1$ the largest interval value of $F_h(1.9)$ is below 1.99772. Convexity from zero excludes $`0<p\le1.9`$. Thus $r<10/19$.
2. **Lower limit on the exponent.** Suppose $r\le10/21$, so $p\ge2.1$. The replay bounds $F_h(2.1)>2.00128$ throughout the continuous range, using the candidate's required dependence on $h$ given next. Convexity then forces $F_h(p)>2$ everywhere. This misses the required equality at $h=b$. Thus $r>10/21$.

For the second step, each saving is increasing and concave in $h$. For $C$ and $`0<r\le1`$ we also have
$$
 |C''(h)|\le\frac{8C(h)}{(1+2h)^2}.
$$
Indeed, $H_r(x,y)\ge r y(x+y)^{-r-1}$ by integrating its derivative. Differentiate twice with $y=(1+2h)v$, divide the absolute second derivative by this lower bound and use $y/(x+y)\le1$. The bound can be applied pointwise before integrating the interpolation error, so no smoothness of $v$ is needed.

On a grid interval $[l,u]$, the chord through the lower endpoints bounds $B$ from below. The chord through the upper endpoints bounds $C$ from above after adding
$$
 C_+(u)(u-l)^2/(1+2l)^2,
$$
by the second derivative bound and the interpolation factor $1/8$. Subdivide each gap arithmetically into 128 parts and use the left end of the lower chord and right end of the padded upper chord. Positive powers are enclosed by integer tenth-root comparisons. These subdivisions need no new data.

| Number of profile settings | Certified lower bound on $F_h(2.1)$ | Does this test force the lower limit? |
|---|---:|---|
| 5 | 1.46336 | No |
| 9 | 1.96714 | No |
| 17 | 1.99385 | No |
| 33 | 1.99978 | No |
| 65 | 2.00128 | Yes |

The final interval is **$0.47619\ldots < r < 0.52632\ldots$**. This is a sufficient enclosure for compatible models, with no claim of sharp endpoints. It uses the three common off times, the first common on time, and two on times per profile setting, giving 134 configurations. The [narrowing protocol](../Echo/Zoom.md) with 200,000 independent binary trials per axis per query would use at most 2,465,600,000 trials. The union bound $2\cdot134\cdot46\cdot2\exp(-200000\cdot0.0135^2/2)$ is below 0.001. The program checks error boxes, without generating these trials.

The [eight power-law statements](../../../../papers/signal-2026-12-25/Inside-R131/Law/Power.lean) and [dependency reports](../../../../papers/signal-2026-12-25/Inside-R131/Law/Power-log.txt) check strict convexity in the weighted form, midpoint comparison, elimination of the unknown bias, strict exclusion below the matched power and the least feasible reciprocal exponent from the integrated inequality and a nontrivial matching reading. The Lean function $P(r,a,x)$ is $a(x/a)^{r+1}$ and $D(r,x,y)$ is $x-P(r,x+y,x)=x^{r+1}H_r(x,y)$. The passage to integrals, strict equality characterization by the control setting and finite interpolation bound are written arguments. The [sign proof](../../../../papers/signal-2026-12-25/Inside-R131/Law/Sign.lean) separately checks the logarithmic identity and matched square-root test.
