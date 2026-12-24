[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R110/Main/Bounds.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Bounds from the common initial history

[Model](README.md) · [Interval code](../../../../papers/observation-2026-12-24/Inside-R110/Main/check.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R110/Main/results.txt) · [Calibration checks](../../../../papers/observation-2026-12-24/Inside-R110/Main/spin.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R110/Main/spin.txt)

## 1. A proof of passage and a failure

The ODE is nonlinear and the clock itself is pushed by the matter it activates. To prove that the coupling switches off we must prove that the clock traverses the interval. The check does this before assigning any decision error.

On the active part take $r=(\phi-\log4)/d$ as independent coordinate, multiplying the right sides by $d/p$ with $p=\phi_T$. Track $T,p,X,v,w,b,e^{-\phi},e^\phi,\bar B-\bar B(4),\ell,J,e^w$, with $\ell=e^{\bar B-\bar B(4)}$ and $J'=\ell$ in $T$ units. Initially $p=1/4$, $X=\sigma$, $T=4$, $e^\phi=4$, $e^{-\phi}=1/4$, $\ell=e^w=1$, and the other listed velocities, differences and integrals vanish. Advance $r$ from 0 to 1. On exit use $T$ with zero coupling to reach 5. Check positive $p$ on every step of both parts. This verifies the coordinate change and prevents re-entry. The integration also checks $|f e^w g|<0.15$ on every active step. All exponential variables use their differentiated equations. No logarithmic or exponential floating-point evaluation enters the interval proof.

Use outward rounding with integer endpoints in units $2^{-112}$. On a trial step of size $h$, build a box $D$ about the initial enclosure $I$. Test

```math
I+[0,h]\,\mathcal F(D)\subset\mathrm{int}\,D .
```

Here $\mathcal F$ is the appropriate vector field. First exit proves inclusion for the whole step. To compute time series, multiply coefficients by convolution, use $b_0=1/a_0,\ b_j=-b_0\sum_{i=1}^j a_i b_{j-i}$ for reciprocals of series with positive initial coefficient, and divide the degree $j$ coefficient of the vector field by $j+1$ to get the next coefficient of the solution. Evaluate through order $m-1$ at the initial interval and enclose the order $m$ coefficient over $D$. Taylor's theorem and Horner evaluation enclose the endpoint. Each smooth interior equation extends past its boundary for the purpose of the one-sided Taylor calculation. The two regimes meet at a fixed $r$, with no step straddling that join. The interval length for the final stretch is itself an enclosure.

Two resolutions give [the quoted bounds](../../../../papers/observation-2026-12-24/Inside-R110/Main/results.txt), including a check that the first integral is compatible with the enclosures at both exit and inspection. The meshes use one implementation. [The comparison](../../../../papers/observation-2026-12-24/Inside-R110/Main/first.py) separately uses $1+w$ in place of $e^w$. For the stronger $\alpha=1/2$ setting we instead integrate directly in $T$ on the negative branch, staying within $`0<r<1`$ after initialization. At $T=4.575$ the clock velocity is below $-0.05$ despite starting at $+0.25$. Therefore it reverses before completing a monotone pass.

## 2. How long can the interaction hide the label?

For the one-sided onset put $t=T-4$, $c=\alpha/d^3$, and $\delta_\sigma=X_\sigma-\sigma$. Then $f=c t^3+O(t^4)$ and $\delta_\sigma=-ct^5/5+O(t^6)$ since $X''=-4ct^3+O(t^4)$. Use $\Delta Q=Q_+-Q_-$ for each difference. The polynomial gives
$$
g(\sigma+\delta)=2\delta+3\sigma\delta^2+\delta^3,\qquad
g'(\sigma+\delta)=2+6\sigma\delta+3\delta^2 .
$$
The first label-dependent term in $X''$ is from $6\sigma\delta$ and gives $\Delta X''=24c^2t^8/5+O(t^9)$. Integrating twice gives $\delta_+-\delta_- =4c^2t^{10}/75+O(t^{11})$. Hence $\Delta g=(26/75)c^2t^{10}+O(t^{11})$. To check the hierarchy, this order makes the first differences of $v^2$ and $f_\phi g$ order 13 and 12, respectively. It gives $\Delta p=O(t^{13})$, so the change of $f$ from the clock is at least order 16. A difference of $w$ enters the force only multiplied by $f$. Equivalently these orders follow by successively equating powers in the analytic interior equations at the right endpoint of the initial data.
$$
P_+-P_-=-\frac{26}{525}c^3t^{14}+O(t^{15}),\qquad
\bar B_+-\bar B_-=\frac{13}{5250}c^3t^{15}+O(t^{16}).
$$
The second formula uses [the meter identity](Identity.md). [Exact rational recursion](../../../../papers/observation-2026-12-24/Inside-R110/Main/spin.py) also checks every lower difference coefficient through these orders using the full equations. These are onset asymptotics. They are not used for the finite decision bound. A low-order calculation confined to very early samples can miss the distinction entirely.

## 3. An exact calibration boundary

Suppose the only accessible number before phase encoding is one of $`a<b`$ up to additive errors of radius $r$, multiplied by an unknown positive gain in $[1-u,1+u]$, $0\le u<1$. Let $`0<r<a`$ and $`2r<b-a`$. The two sets are disjoint precisely when
$$
(1+u)(a+r)<(1-u)(b-r)
\quad\Longleftrightarrow\quad
u<\frac{b-a-2r}{a+b}.
$$
At equality there is an identical observation with two admissible calibrations. No encoder of that number alone can separate the labels for all calibrations. This is an inverse statement for independent interval uncertainty and a single record, allowing nuisance parameters to differ between explanations. Repeated calibration trials or a known common gain change the question.

| Record | Guaranteed separation before phase encoding | Central values alone can coincide at |
|---|---:|---:|
| Stationary gated duration | below 0.0139168% | about 0.0139215% |
| Direct moving contact | below 14.3486% | about 14.3509% |

The first row uses $r=7\cdot10^{-8}$, including the short gate ramps. The second uses the carrier allowance in [Carrier](Carrier.md). The interval margins are conservative for the physical calculations. The upper thresholds apply to the stipulated central alternatives. A phase is periodic and can lose information sooner. With the nominal equatorial measurement the conservative error bound is
$$
\min\left(1,\left[\frac{\pi(r+u(b+r))}{2(b-a)}\right]^2\right).
$$
The moving contact has much larger relative contrast but directly addresses the pointer. The stationary device has access only to the geometry and requires finer calibration. A [reference phase](../Through/Reference.md) changes the stationary observation itself and removes this particular common-gain obstruction.
