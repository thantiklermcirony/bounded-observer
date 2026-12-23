# From local strain to the sign, with an error budget

**R66 · Companion to [the one-site protocol](README.md)**  
[Calculation](check.py) · [Results](results.txt) · [Selected identities](Patch.lean)

Use (2) of the main paper. Set $e=\epsilon^2\le1/64$, $u=e^2r$, $p=\dot r$, $v=\dot\sigma/\epsilon$, $f=f_K(\sigma)$ and $y=(\sinh\sigma,\sigma,\sin\sigma)/\epsilon$ choosing the entry for $K=-1,0,1$ respectively. Then $f^2=1-K e y^2$, $\dot y=fv$, $\dot f=-K e yv$, $\dot v=K e V^{4/3}H f y$. Define
$$
 Y=(U-H)/e^2,\qquad Z=(\exp(u/3)-\exp(-2u/3))/e^2,\qquad L=\mu V+\alpha V^{2/3}/3 .
$$
Equation (2) gives
$$
 \ddot r+Lr=-K V^{4/3}H y^2-\beta b-e V^{4/3}Y-\alpha V^{2/3}(Z-r)/3 .
$$
Initially $r=p=y=0$, $f=v=1$.

## Uniform bounds through doubling

Work until the first exit from $|r|\le0.1$, $|p|\le0.5$, $|y|\le0.5$, $|v|\le1.1$. Then $|u|<0.000025$, $|H-1|<0.14e^2$, $|Y|\le0.201$, $|Z|\le0.101$, $|Z-r|\le0.011e^2$ by exponential Taylor bounds. Also $|f-1|\le0.126e$ from its square and the positive initial sign. The maximum of $s^2(1-s)^4$ on $[0,1]$ is $16/729$ so $b<0.044$. The winding term exceeds $1.4e$ and dominates $(2/3)\beta e^4 b r$ in magnitude. The beam term is at least $\alpha V^{2/3}$ by convexity. Substitution gives
$$
 0\le D-D_0\le4.5e,\qquad \tau\le2(1-1/\sqrt2)/\sqrt3<0.35 .
$$
For the upper bound the scalar kinetic term costs at most $0.605e$, the winding term less than $3.81e$, the beam excess is quadratic in $u$, and the remaining terms together cost below $0.01e$. Hence $`1/1.01<a_i<1.3`$ and $\sqrt{3D}<3$.

The equation for $v$ gives $|v-1|\le0.45e$, hence $|y|<0.36$. Even using the outer bounds, $|\ddot r|<0.75$, hence $|p|<0.27$, $|r|<0.05$. There is no first exit and the ODE continues through doubling.

Put $S=\sqrt{D/D_0}$, thus $d\tau=d\tau_0/S$. In the total derivative $dD/dV$ the derivatives through the canonical variables cancel. The winding partial is $(2/3)e V^{1/3}(H f^2+2U)<2.55e$. Differentiating the remaining coefficients at fixed $u,\sigma,\dot u,\dot\sigma$ using $|b'|\le13$ and the same beam remainder gives $`|D_V-(D_0)_V|\le2.6e`$. Since $D_0\ge1$, $`(D_0)_V\le1.05`$ and $dV/d\tau_0<5.1$,
$$
 1\le S\le1+2.25e,\qquad |dS/d\tau_0|\le20 e,\qquad |y-\tau_0|\le1.1e .
$$
The last bound integrates $|fv/S-1|\le(0.45+0.126\cdot1.1+2.25)e$ over at most $0.35$.

## The calibration identity

With prime now denoting $d/d\tau_0$, integration by parts with zero endpoint terms gives

```math
 \int Vwr\,d\tau=
 \int z(\ddot r+Lr)\,\frac{d\tau_0}{S}
 +\int z'\big[(1-S^{-2})p+rS'/S^2\big]\,d\tau_0 .
```

Indeed $\int z''r/S=-\int z'(r/S)'$ and $`\int z\ddot r\,d\tau=-\int z'p\,d\tau_0`$. This identity compares the true clock with the pulse clock. Dropping that difference before division by the small signal would be unsafe.

In the first integral replace $H y^2/S$ by $\tau_0^2$ at cost at most $1.5e$ inside this factor, using $|y|<0.36$. Replace $b/S$ by $b$, and bound $eY$ and $Z-r$ directly. Including all coefficients, the cost in the bracket is less than $6e$. The second integrand has bracket bounded by $(4.5\cdot0.27+0.05\cdot20)e<3e$. The bias integral now vanishes. Thus

```math
 \left|\int Vwr\,d\tau+KR\right|
 \le e\left(6\int |z|\,d\tau_0 +3\int |z'|\,d\tau_0\right)
 <26000\, e R .
```

This is a conservative relative bound, including the flat row as an absolute fraction of the unit response.

## Computation and material test

The replay uses the antiderivative

```math
 \tau_0(V)=\sqrt3\,[J(1)-J(V^{-1/3})],\qquad
 J(x)=\frac{\sqrt{\alpha x(1+\alpha x)}-\log(\sqrt{\alpha x}+\sqrt{1+\alpha x})}{\alpha^{3/2}} .
```

Differentiating recovers $d\tau_0/dV$. The script integrates four moments on each of 64 and 128 boxes using Arb series through degree 16 at the left endpoints and a degree-17 coefficient enclosure on the full box for the remainder. Exact ratios define $`c_*,R`$. Direct outward bounds on 4,096 further boxes give $`\int |z|d\tau_0<1.269\,10^{-6}`$ using the larger dust time element, $`\int |z'|d\tau_0<8.444\,10^{-5}`$ and
$$
 |w|<0.11,\quad |\partial_V w|<4,\quad |\partial_V^2 w|<140 .
$$
Here $w=3V^2(1+l) z_{VV}+V(9+8l) z_V/2+(\mu+l/3) z$ with $l=\alpha V^{-1/3}$. All three functions vanish at both endpoints. A separate floating-point integration uses the actual nonlinear equations. It is a cross-check only.

**Frozen sound speeds.** For the mean material use the [local log-strain test](../../R64/Sound/README.md) with the energy from the main paper. At zero shape and zero bias the kinetic form on any unit polarization is one and the acoustic form is $\mu(1/2+d^2/6)$ where $d$ is the direction-polarization dot product. Even if the additional site energy is spread into a continuum at one fixed level, the kinetic correction there is at most $`\sqrt2\,g|w|`$. The mixed derivative and shape gradient in the acoustic form cost at most $`\sqrt2\,g(4|w_V|+5.1|w|)<0.046`$. This gives strict margins. For the mean material on the actual paths, $|X|<0.000025$ and $|\beta|\epsilon^4\le1/4096$. The bias term has gradient bounded by $1/4096$, mixed derivative by $6/4096$ and pure volume second derivative by $30|X|/4096$, using the polynomial in the energy. The log derivative estimates in Sound §4 apply. The mean acoustic form therefore lies between $0.10$ and $0.27$ and inertia exceeds $0.99$. This checks the local principal part of the continuous material. It cannot establish stability of an individual distribution of point scatterers or a fluctuating-metric solution.
