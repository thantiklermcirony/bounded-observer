[All studies](../../ORDER.md) · [Original source](../../collection/Record-Law/Experiment.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Two offsets detect a change of the gravitational kinetic term

**Conditional calculation · 21 December 2026**  
[Guide](README.md) · [Charge derivation](Charge.md) · [Tests](../../collection/Record-Law/charge.py) · [Results](../../collection/Record-Law/charge.txt)

## 1. A physical quantity that can disappear from one test

Use dimensionless units. Take unit coupling and weak speed, three free scalar rods and $h_0=q_0\sqrt{1+2W_0}$ with $q_0>0$. Introduce an alternative with the wrong trace coefficient,

```math
F=Q(X)+\alpha(\mathrm{tr}\,X)^2-R-2,\qquad
Q(X)=\mathrm{tr}(X^2)-(\mathrm{tr}\,X)^2/2.
```

At unit coupling the Einstein representative has $\alpha=0$. The comparison uses $\alpha=1/80$. As a trial rule, the latter permits instantaneous solved updates. Its failure under the additional charge condition is precisely what we intend to test.

Use flat initial data in rod coordinates depending only on $x=x^1$,

```math
t=\mathrm{tr}\,X=3+x/5+d x^2,\qquad
X=\mathrm{diag}(1,(t-1)/2,(t-1)/2),\qquad d=0\ \text{or}\ 1/10.
```

The first row is constant so $`\mathrm{div}\,X=0`$. We report charge per transverse label area. For instance take transverse shifts periodic with constant winding of the labels and transversely uniform profiles. Alternatively use larger transverse windows and the one-dimensional interior calculation per area, with boundary corrections dealt with separately.

At constant clock field the spatial constraint sets all three rod momenta to zero. The scalar equation gives $q_0=t-1-\alpha t^2>0$ on $[-1,1]$ and on a slightly larger patch. Direct substitution in the bracket gives $\mathcal B^1=4\alpha t'$ and the other components zero. The rate $r=1$ here. For $d=0$ the current is constant. An order comparison involving its spatial derivative would give zero even for the wrong law.

## 2. Two initial clock tilts and two advances

Use $w=(1-x^2)^4$ on $[-1,1]$ with zero extension and mass $m=256/315$. The endpoint regularity suffices for the derivatives used here. Let $f=2+x$ in that interval.

| Preparation | Starting slope of the clock field | Advance profile on the interval |
|---|---|---|
| 1 | $\lambda w$ | $f$ |
| 2 | $\lambda f w$ | 1 |

Smoothly taper the advances outside the interval while the clock slope is zero. Return its primitive further out. Test the same first rod charge in both cases. The difference of mixed derivatives divided by $2m$ is

```math
\mathcal A=\frac{D(f,w)-D(1,fw)}{2m}=\frac{1}{m}\int_{-1}^1 w\,4\alpha t'\,dx=\frac45\alpha.
```

The answer is independent of $d$ because the excess slope is odd. The prediction for the two tested laws is **0 versus 0.01** in this normalization.

### A second calculation before using the current formula

At zero clock tilt the reduced density $`-P_0^*`$ is the gravity plus rod density. Its derivative with respect to the clock gradient is zero at these data, because the rods have zero momentum and the clock energy is even in its gradient. In the first tilt derivative of (1) one can instead use the direct reduced brackets as follows. Write $`H=-P_0^*`$ and integrate the first rod as $-D^z_1+H T_1$. A translation of $z$ alone differentiates $H$ in the $x$ direction except for the explicit clock gradient. The term involving that explicit gradient in $\dot Q$ is proportional to $H_{T_i}(T_1 f_i-f\partial_iT_1)$ and is at least second order in the tilt. The remaining linear term is $`\{H[w],H[f]\}`$ at the base state. This is a bracket of the reduced degrees of freedom only.

Put $A=F_X$. In the functional derivatives only the metric curvature variation contributes derivatives of the smearing. The rod momentum variations from solving $D_a=0$ are multiplied by zero rod velocities at the base. Antisymmetrization gives the exact integral

```math
D(f,w)=\int_{-1}^1 (2-4\alpha t)(w f''-f w'')\,dx,
```

where $`A_{11}-\mathrm{tr}\, A=2-4\alpha t`$. The program integrates both polynomials by rational arithmetic. At $d=1/10,\alpha=1/80$ the two responses divided by $m$ are $1/25$ and $1/50$. At $d=0$ they are $1/50$ and zero. Their difference is unchanged.

## 3. Keep the starting slopes finite

For slope $\theta$ the spatial equation gives $q_1=-\theta q_0$, with the other two momenta zero. Write $E=t-1-\alpha t^2$. The regular branch obeys
$$q_0\sqrt{1+\theta^2}+q_0^2\theta^2/2=E,\qquad
r^2=1+(1+2E)\theta^2.$$
The matter flux law exactly cancels all matter momentum contributions on the spatial constraint, so $\mathcal B^1=4\alpha t'$ is unchanged. Insert $\theta=\lambda w$ in the first experiment and integrate (1) by parts to obtain the rate divided by $\lambda$:

```math
\frac{\dot Q_0}{\lambda}=\int_{-1}^1 (w f'-f w')\frac{4\alpha t'}{1+(1+2E)\lambda^2 w^2}\,dx.
```

Replace $w$ by $fw$ and $f$ by one in the second. Here $Q_0$ means $Q_c$ with $c=0$, the first rod charge.

For $d=1/10,\alpha=1/80$, $|4\alpha t'|\le0.02$, $1+2E\le5.6$, $w\le1$, and $|f|\le3$. Each numerator weight excluding the current has absolute integral at most $m+6$ since $\int |w'|=2$. As $|1/(1+y)-1|\le y$ for $y\ge0$, the finite-tilt estimator differs from 0.01 by at most

```math
0.02(m+6)\,5.6(1+9)\lambda^2/(2m)=4.694375\lambda^2.
```

At slope scale 0.01 the error bound is below 0.00047. Quadrature gives 0.010001363. The Einstein result remains zero. **These are rates at the initial instant.** Finite duration, measurement noise and housing the instruments inside the system require additional controls. No material experiment or cosmic observation is claimed.

## 4. Fixed-width measurements can still recover a whole difference

For the separable family in [Tolerance](Tolerance.md), $J^j=\partial_i B^{ij}$ on a flat prepared patch. Take $X$ varying along $s=n\cdot x$ and constant on two plateaux $X_a,X_b$. Let $w$ equal a normalized transverse weight times a longitudinal window that is one throughout the transition and tapers only in the plateaux. The paired test (2) then gives

```math
\int w J^j\,d^3x=n_i [B^{ij}(X_b)-B^{ij}(X_a)].
```

No spatial resolution of the intervening transition is required. Three orientations give the complete difference of matrices. This uses a regular branch throughout the transition and access to both plateaux. The spike example in [Tolerance](Tolerance.md) shows why this result does not control every second derivative in load space. In fact for that example $`|\int wJ^j|\le 2\delta\|\partial_j w\|_1`$ by one integration by parts, even while the kinetic Hessian error grows without bound.
