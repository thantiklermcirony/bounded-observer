# What can a finite record weigh reliably?

[Guide](README.md) · [The flow](Flow.md) · [Counterexamples](hidden.txt) · [Noisy simulations](average.txt)

## 1 · The unstable answer

In the ingoing Vaidya model, even with known initial conditions, the instantaneous mass at the final time is not uniformly recoverable from a spacing record in the uniform norm. Fix an interval ending at $T$ and compare a constant positive mass with one that drops by a fixed smaller amount during its last $\epsilon$ units of proper time. Smooth the drop with a monotone cubic. The masses are prescribed along the observer. Since $p>0$, each specifies a function of advanced time on the trajectory.

Use identical initial data, bounded masses and a compact region with $r,p,J$ bounded away from zero. Solutions agree up to the start of the layer. The two radial Jacobi accelerations $2MJ/r^3$ are uniformly bounded throughout the short layer. Two integrations give a uniform spacing difference of order $\epsilon^2$ while the final masses differ by a fixed amount. This argument allows unbounded flux derivatives as the layer narrows.

[The calculation](hidden.py) compares mass 5 with a drop to 4. With width $1/64$ the maximum sampled spacing difference is about $5.43\times10^{-8}$. The end mass gap is one. A hard bound on the flux or a prescribed time profile changes the inverse problem.

## 2 · Recovering a weighted average

A smooth window asks a less fragile question. Define $h=\dot J/J$ and $P=r/p$ as in [the anchored reconstruction](Flow.md). Introduce $C=\dot P+hP/2$. Since $\dot h=2K-h^2$ and $\ddot P=-K P$,

$$
\dot P=C-hP/2,\qquad
\dot C=hC/2-3h^2P/4,\qquad
p=(1-2C+hP)^{-1/2}.
$$

This uses only the first rate of change of log spacing. An additional initial value $h_0$ is needed to initialize $C$, unless the combination is otherwise known. The geodesic equation gives $M=-P^2\dot p$. For a smooth weight $w$ vanishing at both ends,

```math
\int_0^T wM\,d\tau=\int_0^T p\,(w'P^2+2wP\dot P)\,d\tau.
```

Thus even the last differentiation can be removed. Divide by the integral of the window for a weighted mean. The weight $w$ in this document denotes a window, independent of the advanced time coordinate.

## 3 · A stability theorem for physical histories

Assume two smooth histories on $[0,T]$ with nonnegative mass, $J>0$, $|h|\le H$, bounded initial values of $P,C$ and $1-2C+hP\ge b>0$. For any fixed twice continuously differentiable window vanishing at the ends the difference of weighted masses is at most

```math
C_*\left(\|\log J_1-\log J_2\|_\infty+
 |P_1(0)-P_2(0)|+|C_1(0)-C_2(0)|\right).
```

Here $`C_*`$ depends only on the displayed bounds, interval and window. The statement is for comparisons **within this class**. It does not assert that a noisy interpolant belongs to the class.

**Proof.** The inequality $\dot h=2K-h^2\ge-H^2$ bounds downward variation by $TH^2$. Upward variation is at most this much plus $2H$. Thus each $h$ has uniformly bounded total variation. Write $Y=(P,C)$ and $\dot Y=A(h)Y$ using the matrix above. Bounded coefficients and the initial bound give uniform bounds on $Y$ and its derivative by Grönwall's inequality. In particular $Y$ is also of bounded variation.

Put $z=\log J_1-\log J_2$. For any scalar or vector coefficient $b_1$ of uniformly bounded size and variation, integration by parts gives, uniformly over upper limits $t$,

```math
\left|\int_0^t (h_1-h_2)b_1\,d\tau\right|
\le (2\|b_1\|_\infty+\mathrm{Var}\, b_1)\|z\|_\infty .
```

In the integral equation for $Y_1-Y_2$ separate $A(h_1)(Y_1-Y_2)$ from $(A(h_1)-A(h_2))Y_2$. The second expression factors as $(h_1-h_2)$ times a polynomial in $h_1+h_2$ and $Y_2$ of bounded size and variation, since $A$ is quadratic. The preceding integral estimate and Grönwall now bound the uniform difference of the two $Y$ by the claimed right side up to a constant.

Finally, put $d_i=1-2C_i+h_i P_i$. Each $d_i$ is bounded and has bounded variation, with $d_i\ge b$. In the integrated mass formula the difference of the two integrands is a sum of bounded multiples of $Y_1-Y_2$ and $(h_1-h_2)$ times a bounded-variation coefficient. To verify this, substitute $\dot P=C-hP/2$, expand products and use

$$
d_1^{-1/2}-d_2^{-1/2}=
\frac{d_2-d_1}{\sqrt{d_1}\sqrt{d_2}(\sqrt{d_1}+\sqrt{d_2})}.
$$

All denominators have a positive lower bound. Products and smooth functions on these compact ranges preserve bounded variation. The extra factors $w,w'$ have bounded variation as well. Apply the integral estimate once more. This proves the bound.

The sign of mass matters to this proof. It controls downward changes of $h$ even while ingoing energy flux can have either sign. The derivative bound can also follow on an interior interval from convexity of positive $J$ and upper and lower bounds on a slightly larger interval. A known initial anchor remains necessary. One cannot use this result to infer an instantaneous value by narrowing the window while ignoring how $`C_*`$ changes.

## 4 · Discretization and observed failures

[average.py](average.py) estimates $h$ from log-spacing increments. For a constant $h$ over a step, the matrix obeys $A^2=-h^2 I/2$, making the update a sine and cosine pair with the continuous value at zero. At each midpoint use the local estimate of $p$ and the discrete difference of $wP^2$ across the cell. The first implementation used a pointwise window derivative and missed a 2% target on the coarsest late test, giving 4.080885 for 4. The discrete difference gives 4.000418 in that case. This is a method change after inspecting the diagnostic, not a blind performance estimate.

The test uses $w=x^2(1-x)^2$ on the last four proper-time units, with $x$ rescaled to the unit interval. Initial radius, advanced clock rate and log-spacing growth are supplied exactly. Simulate multiplicative independent Gaussian spacing noise with standard deviation $10^{-4}$. Smooth with a cubic local polynomial over a one-unit span, interpolating at the ends using the observed interval only. The following are [300 simulated histories per row](average.txt) at step $1/32$.

| Proper time | True mean | Recovered without noise or smoothing | Median fractional error with smoothing | 90th percentile |
|---:|---:|---:|---:|---:|
| 20 | 6.000000 | 6.000021 | 0.0023253 | 0.0051558 |
| 45 | 5.135414 | 5.135430 | 0.0023936 | 0.0055716 |
| 75 | 4.000000 | 4.000027 | 0.0014305 | 0.0040476 |

No estimate was discarded in those rows. The [pointwise calculation](rain.txt) at the late location gives a median fractional error around 0.0494 after its separate smoothing procedure at the same noise level. Raw differentiation makes 206 of 300 estimates invalid there. The time average and the instantaneous value are different targets, and these simulations use different smoothing spans. The comparison is illustrative. A signal with correlated drift, unreported losses or unknown anchors needs a new analysis.
