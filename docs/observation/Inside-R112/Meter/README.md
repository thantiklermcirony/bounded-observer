[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R112/Meter/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Two readings of one ruler identify a law and a launch rate

[R112](../README.md) · [Try the ambiguity](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R112/Meter/index.html) · [Field equations](../Equations/README.md) · [Sensitivity calculation](../../../../papers/observation-2026-12-24/Inside-R112/Meter/inverse.py) · [Enclosures](../../../../papers/observation-2026-12-24/Inside-R112/Meter/inverse.txt) · [Independent replay](../../../../papers/observation-2026-12-24/Inside-R112/Meter/replay.py)

A late measurement can agree **exactly** in two universes whose coupling constants are at opposite ends of the range. An earlier measurement of the same quantity destroys the ambiguity throughout a two-dimensional family. We prove this for the specified nonlinear, gravitating wave train.

## 1. The observable and the two unknowns

Take the paired waves, dust, windings and units of [Equations](../Equations/README.md). Hold the comoving material labels fixed. Two such marks separated in the $z$ direction have simultaneous proper separation proportional to $c(t)$ on the homogeneous rest slices. A constant rescaling of $z$ cancels in

```math
L(t)=\log(c(t)/c(0))=\int_0^t H_c(u)\,du .
```

A local version uses the stretch of an infinitesimal separation of neighboring geodesics. We assume access to this relative stretch on known proper-time slices. Treat all timing, calibration and read errors as a bound on $L$ at those specified times. A rigid laboratory rod need not stretch with these freely moving marks.

Vary $\eta\in[0,12]$ and the initial expansion offset $\xi\in[-0.00005,0.00005]$. Put
$$
H_c(0)=1/12+\xi,\qquad
P(0)^2=217/9000+\tfrac43(607/1920+1/12)\xi .
$$
Use the positive root. This is the exact adjustment of the Hamiltonian constraint, since the change on the left is $(H_a+H_b)\xi$ and the changed source is $\kappa\Delta(P^2)/2$. The update changes both expansion and shear. The other initial data are fixed. The analytic bounds in Equations were stated at zero offset. On this rectangle the same inequalities hold with $\rho_0<0.03978$ and $\theta_0<0.48287$, giving $60\rho_0\theta_0^2/\kappa<0.372$ and both sufficient spatial tests below one. The directed integration also verifies existence on the required interval.

Write $L_1=L(0.10)$ and $L_2=L(0.24)$. The first two rows of this table differ by changing the law. The last changes the initial expansion instead. Entries below are rounded, with [outward intervals](../../../../papers/observation-2026-12-24/Inside-R112/Meter/inverse.txt) available separately.

| $\eta$ | $\xi$ | $L_1$ | $L_2$ |
|---:|---:|---:|---:|
| 0 | 0 | 0.00813802325 | 0.01891445197 |
| 12 | 0 | 0.00813862048 | 0.01892215985 |
| 0 | 0.00005 | 0.00814288613 | 0.01892569511 |

**One reading can fail even without noise.** In the last column the middle value lies strictly between the other two. Continuous dependence gives an exact match at $\eta=0$ for the $\eta=12$ reading. The [floating-point cross-check](../../../../papers/observation-2026-12-24/Inside-R112/Meter/replay.txt) finds $\xi\simeq0.00003427810$ and a first reading differing by about $0.00000273658$. Existence of the match uses the bracket, independent of floating-point root finding.

## 2. Two readings suffice

The [sensitivity calculation](../../../../papers/observation-2026-12-24/Inside-R112/Meter/inverse.py) encloses these partial derivatives **on the whole rectangle**. The bounds are relaxed outwards.

| Mark | $\partial_\eta L_i$ | $\partial_\xi L_i$ |
|---|---:|---:|
| 1 | $[4.6,5.3]\cdot10^{-8}$ | $[0.097,0.098]$ |
| 2 | $[5.1,8.2]\cdot10^{-7}$ | $[0.224,0.226]$ |

**Theorem.** The ordered pair of exact stretches determines both unknowns. For reports within $10^{-8}$ of each true log stretch, the set of compatible couplings has diameter less than 0.174. If $\xi$ is independently known, the second mark alone has compatibility diameter at most 0.04.

*Proof.* Order any two candidate points so their coupling difference $d$ is nonnegative. Write $s$ for their signed rate difference and $X,Y$ for their differences in $L_1,L_2$. Change the coupling first at fixed rate, then change the rate at fixed coupling. The one-variable mean value theorem on each segment gives
$$
X=Ad+Bs,\qquad Y=Cd+Ds,
$$
with the four coefficients in the two rows above. They need not come from the same intermediate point. Put $e=\max(|X|,|Y|)$. For $s\ge0$ we have $Y\ge5.1\cdot10^{-7}d$. For $s\le0$, use $D\le2.34B$ to obtain
$$
3.85\cdot10^{-7}d\le Y-2.34 X\le3.34e .
$$
Thus the outer inequality holds in both cases. At $e=0$ we get $d=0$ and then $s=0$ since $B>0$. For two candidates giving the same noisy report, $e\le2\cdot10^{-8}$. This gives the stated diameter and, from row one, $|s|<3.02\cdot10^{-7}$. At known rate, $Y\ge5\cdot10^{-7}d$ suffices. $\square$

The result is global on the rectangle. A nonsingular derivative at the nominal solution would give only a local conclusion. The inference assumes calibrated initial wave spectrum, matter laws, dust and timing. Additional unknowns require new tests.

**A finite estimator for the calibrated case.** With zero offset the code bisects $[0,12]$ fourteen times against the late reading. Each forward call must certify a center within $10^{-12}$ or abort. A decisive sign brackets the inverse of the report clipped to the attainable range. The midpoint adds at most $6/2^{14}$ in coupling to the 0.02 observational error. An uncertain sign stops immediately with a true forward discrepancy at most $10^{-8}+2\cdot10^{-12}$ from the noiseless value, also giving total error below 0.021. The example uses a synthetic observation $0.01891809539$ generated within tolerance at 6 and returns $49281/8192$. Width tests guard each evaluation. The program does not prove termination with a sufficiently narrow enclosure for every possible input.

## 3. Why geometry contains this information

The Einstein equations imply
$$
(VH_c)'=\kappa\mu/2+\kappa V\eta WP^2/a^2,\qquad
(VH_b)'=\kappa\mu/2+\kappa VFW .
$$
The correction points along $z$ even though the wave varies in $y$. In a purely planar experiment with zero transverse gradient, $W=0$ and this mechanism disappears. When $W>0$, observations of geometry alone permit a second, exact reconstruction in the ideal smooth limit. Define
$$
R_i=(\dot H_i+\theta H_i)/\kappa-\mu/(2V).
$$
With the calibrated windings and dust one has
$$
F=(a^2R_a-1/5)/q^2,\quad P=-\dot F/F,\quad
\eta=\frac{a^2F}{P^2}\frac{R_c}{R_b}.
$$
This identity does not use the mode amplitudes. It requires $P\ne0$, $R_b>0$ and the specified matter content. On an interval with $P$ of fixed nonzero sign and $R_b>0$, an equivalent expression removes the need to differentiate the inferred $F$,

```math
\sqrt{\eta}=
\frac{\int_{t_1}^{t_2} a\sqrt{F R_c/R_b}\,dt}
{|\log F(t_2)-\log F(t_1)|} .
```

Here the numerator equals $\sqrt{\eta}\int |P|dt$. Neither identity provides a noise bound for taking derivatives of raw measurements.

**An independent null test.** With $\xi=0$ integrate $R=\int dt/V$, $`J=\int t\,dt/V`$ and $`L=\int H_c\,dt`$ from launch. On six consecutive panels of width 0.1, numbered 0 through 5, let $S_i=\Delta L_i/\Delta R_i$ and $t_i=\Delta J_i/\Delta R_i$. For $\eta=0$, $`S_i=(VH_c)_0+\kappa\mu t_i/2`$ exactly, for any initial rate and dust coefficient obeying these equations. Hence the contrast
$$
\frac{S_2-S_1}{t_2-t_1}-\frac{S_5-S_4}{t_5-t_4}
$$
vanishes without fitting either constant. For the nominal launch at 12 the contrast is about 0.0014559895. With absolute error $10^{-8}$ on each cumulative mark of all three accumulators the enclosures are $(-0.00009,0.00009)$ and $(0.00137,0.00155)$. A threshold of 0.00073 works. At $10^{-7}$ the interval calculation becomes inconclusive. It discards correlations between neighboring panels. Overlap of enclosures alone cannot prove an exact mimic.

## 4. A field measurement with a finite quantum reader

With $\xi=0$ the local projection $\mathcal X=\sum d_n x_n\cos(10ny)$ starts at zero with velocity $0.1\cos^{12}(5y)$. The fixed unit projection in the original field space has coefficients $\sqrt{d_n}$ on the cosine components. Reflection in its orthogonal hyperplane flips the projection and leaves every perpendicular component unchanged. The matter action and stress are invariant under that global orthogonal transformation. Comparing this sign change is a different experiment from varying $\eta$.

At every position $|y-\pi/10|\le0.003$ and proper time $0.555\le t\le0.565$, [cert.py](../../../../papers/observation-2026-12-24/Inside-R112/Meter/cert.py) proves the following enclosures in this paired family.

| Law | Directed enclosure from the first mesh | Relaxed input to the reader |
|---|---:|---:|
| $\eta=0$ | $[0.0114261842,0.0123163089]$ | $[0.0112,0.0126]$ |
| $\eta=12$ | $[0.0082795939,0.0091370161]$ | $[0.0080,0.0094]$ |

At the stated position use $\cos(10ny)=(-1)^n\cos(10n(y-\pi/10))$ with $1-s^2/2\le\cos s\le1$. Even with a further absolute offset 0.0004 the threshold 0.0103 has margin at least 0.0005. See the [finite internal clock](../Receiver/README.md) for conversion to a record and its resource costs. The clock senses this field. It has **not** been shown to measure the two ruler readings above. The profile is peaked with tails, so the contrast is not a time-of-first-arrival test.

## 5. How the directed calculations work

The arithmetic comes from [the included interval code](../../../../papers/observation-2026-12-24/Inside-R112/Source/Inside-R111/Meter/intervals.py). The state stores $a^{-2},b^{-2},V^{-1},H_a,H_b,H_c,F,m=(1+D)P$, the seven positions and velocities, and accumulators. In particular
$$
\dot m=-\theta m-F(\dot Y^2+K-q^2/a^2-W)/2 .
$$
This avoids numerical differentiation of $D$. Integer endpoints scaled by $2^{112}$ enclose each operation. Products and positive reciprocals round outwards. Integer square roots enclose the initial positive root. In a step of width $h$ the code expands a box $B$ until the starting interval plus $[0,h]f(B)$ is strictly inside $B$. Smooth denominators and the first-exit argument enclose the whole step. Formal series propagate normalized derivatives recursively, using coefficients through order $p-1$ at the start and order $p$ on the enclosing box for the Taylor remainder. Horner evaluation encloses the endpoint. This is a mathematical argument for the algorithm with ordinary software trusted.

* [Field and contrast](../../../../papers/observation-2026-12-24/Inside-R112/Meter/cert.txt) use $p=12$ with steps 0.005, refined to 0.0005 in the observation window. A second run halves both steps with $p=11$. The Hamiltonian residual encloses zero at all endpoints. The sufficient scalar cone expressions stay below 0.25 in every time box. The field enclosure covers the whole window including its endpoints.
* [Sensitivity](../../../../papers/observation-2026-12-24/Inside-R112/Meter/inverse.txt) uses the same rule on the ODE and its exact tangent system via the product and reciprocal rules. For a parameter $\lambda$, $\dot y_\lambda=f_y y_\lambda+f_\lambda$. At launch $\partial_\xi H_c=1$ and $\partial_\xi P=2(H_a+H_b)/(3P)$, with all other initial tangents zero. For $\eta$ all initial tangents vanish. The two derivatives use separate integrations. Each of the three closed coupling intervals of width four is combined with the **full** expansion offset interval. Both boundaries and interiors are covered. The steps are 0.005 at order 10 and 0.004 at order 9. The log stretch is integrated directly. No subtraction of close trajectories is used for the certificate.
* [Independent replay](../../../../papers/observation-2026-12-24/Inside-R112/Meter/replay.txt) uses the scale factors directly with adaptive DOP853, adaptive quadrature, scalar root finding and finite differences. Agreement is a cross-check. The [Lean file](../../../../papers/observation-2026-12-24/Inside-R112/Bridge.lean) covers the indicated calculus and inference steps. It does not certify the interval implementation or derive the field equations.
