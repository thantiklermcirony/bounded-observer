# Can the same matter support the proof and the measurement?

**Daniel John Murray · The Bounded Observer · R233 · Conditional construction**

[Guide](README.md) · [Gravity argument](Intrinsic.md) · [Timing test](Clock.md) · [Exact checks](bridge.py) · [Output](bridge.txt)

The gravity argument needs six ways of varying stress while preserving a slice's energy and momentum. The signal experiment needs a material clock and a supply of messengers. We give a local model containing both. Then we show what would determine the two constants remaining in the equation. The calibration uses an independently specified frequency. This avoids fixing the gravitational coupling in its definition.

## 1 · A shared material model

Use dimensionless energy units $`m n_*`$ and $`x=n/n_*`$. Start with [the messenger bath](Light.md) of density $\epsilon x^{4/3}$, with $\epsilon=10^{-3}$. Add a small number of independently gravitating components with $\zeta=10^{-4}$.

| Component | Energy density | Isotropic pressure in the homogeneous reference |
|---|---:|---:|
| Comoving carrier | $(1-\zeta)x+x^2/576-(\epsilon+\zeta)x^{4/3}$ | $x^2/576-(\epsilon+\zeta)x^{4/3}/3$ |
| Massless messengers | $\epsilon x^{4/3}$ | $\epsilon x^{4/3}/3$ |
| Freely falling dust | $\zeta x$ | 0 |
| Twelve null beams | $\zeta x^{4/3}$ | $\zeta x^{4/3}/3$ |

The total is exactly $Y=x+x^2/576$ and $p=x^2/576$. Each component is separately conserved on the reference. The beam directions and weights give isotropic total pressure on the flat background. Individual beams have anisotropic stress. The carrier has positive energy, pressure and compressibility with sound speed below one on the full crossing, by $x^{2/3}>192(\epsilon+\zeta)$ and $1-\zeta>(8/9)(\epsilon+\zeta)x^{1/3}$. The [checks](bridge.py) verify the margins.

The table changes the bare carrier equation of state in the signal example. It preserves the clock number density, response scales and **total** source in the reference. We retain the balanced mean-source model and angularly homogeneous unlabelled bath. The beams are a separate population from the labelled signals. No station has to use beam angles as a calibration input.

## 2 · Six pressure changes on the same slice

In a local orthonormal frame choose six pairs of opposite null directions. For each $`i<j`$ take the unit spatial directions $v_{ij}^{\pm}=(e_i\pm e_j)/\sqrt2$ and their negatives. A pair with total weight $w$ has energy $w$, zero momentum and spatial stress $wvv^T$. At equal weights the six projectors sum to twice the identity. Equal densities persist with the common radiation scaling in the flat homogeneous solution.

For a desired small symmetric change $D$ of the spatial stress, let $k$ be the third index distinct from $i,j$. Change the two pair totals by

$$
 \delta w_{ij}^{\pm}=(D_{ii}+D_{jj}-D_{kk})/2\ \pm D_{ij}.
$$

Their total stress change is exactly $D$, the energy change is $`\mathrm{tr}\,D`$, and the momentum stays zero. Change the dust energy by $`-\mathrm{tr}\,D`$. Small changes keep every population positive. Without a component of nonzero trace, massless beams at fixed energy could change only the five trace-free pressures. The resting dust supplies the missing freedom.

**Nearby frames and repeated preparations.** The thirteen columns given by the twelve individual null stress tensors and the dust stress span the ten symmetric stress components. The six pressure changes above give six, the dust gives energy, and differences within opposite pairs span the three momentum directions. A boost acts invertibly on stress components, and normalizing the directions at a new normal rescales columns by positive factors. The rank persists. On a sufficiently small patch, a nonsingular ten-column minor has an analytic inverse. Small changes of weights can therefore prescribe pure pressure changes in every nearby frame, holding the normal flux fixed. This is local initial-data freedom. No instantaneous intervention across a whole slice has been assumed physically feasible.

**Existence in the Einstein example.** For consistency we can take the gravitational evolution of [Intrinsic §7](Intrinsic.md) with its analytic data. Null beams obey the same equations for affine velocity and density as the dust streams, with zero velocity norm preserved. Their positive time components allow the same local normal form. The barotropic fluid on the balanced sector has number conservation and the spatial Euler equation, whose time coefficients at rest are one and a positive enthalpy. These remain invertible on nearby slices. Irrotational potential data can be retained since the enthalpy times the velocity one-form has vanishing exterior derivative initially, and its exterior derivative is Lie transported by the Euler equation.

For the continuous angular bath, take a compact sphere of initial null directions as labels. Use per-label energy weights and geodesic velocity fields with the same transport equations on a short patch. The initial spectral energies may be integrated out since massless paths are independent of their magnitude. For an initial slice let $p^a=(1,v)$ in an orthonormal frame and give each direction weight $d$. Solve $\nabla_p p=0$ and $\nabla_a(dp^a)=0$. The integrated stress $`\int d p^a p^b\,d\Omega`$ is conserved. At an alternative initial slice retain the actual angular distribution there. Continuous labels may be carried through a change of slice. Their contribution to the coupled equations is a bounded integral in the supremum norm.

More explicitly, use analytic spatial data, taking values for the labelled variables in continuous functions on the compact label set. Adjoin spatial metric derivatives and solve first for the time derivatives of velocities, then the densities. In analytic spatial polydisks of radii $R_0+s\delta$, the right side is analytic in field values and affine in first spatial derivatives. The coefficients have uniform bounds on a sufficiently small ball around the initial data because the metric, positive time components and enthalpy stay away from degeneracy. No angular derivative enters. The Cauchy estimate for one derivative bounds the difference of the right sides at radius index $s$ by a constant times the field difference at index $s+\sigma$ divided by $\sigma$. The analytic scale existence argument of [Garay, theorem 7.1](https://amj.math.stonybrook.edu/html-articles/Files-2015-2024/16-50/) applies. The normal constraints propagate as in [Intrinsic](Intrinsic.md). On a small patch all relevant ranks and signs persist. This supplies the pressure variants in the analytic sector, including after nearby changes of slice.

The analytic data here describe the **stress-carrying** fields. Passive labels and the balanced tags can be added after solving them because their stipulated mean stress change is zero. The tags can have switches of finite differentiability. The argument does not treat discrete noise or a measuring device with unbalanced occupation as an analytic spectator. This construction uses Einstein evolution to test consistency. Its existence is separate from deriving the form of that equation in the first place.

## 3 · How to fix the two constants

The [spatial theorem](Intrinsic.md) gives $T=a_E G+b_E g$ with $a_E\ne0$ on a connected family. Choose a preassigned positive material frequency $\nu$ independent of these constants. Measure expansion in its units, $y=(H/\nu)^2$. Define $K$ using the same scale. Put

```math
 \alpha=\frac{mn_*}{3a_E\nu^2},\qquad
 \Lambda=\frac{b_E}{3a_E\nu^2},\qquad S=\frac{\rho}{m n_*}.
```

Here $\Lambda$ denotes the normalized offset in this section. The homogeneous time projection requires

$$
 y=\alpha S-Kx^{2/3}-\Lambda .
$$

Use three normalized timing weights with supports in $j\le x^{1/3}\le j+0.01$ for $j=1,2,4$. The supports are separated. Take $`M_j=\int w_j\sqrt{Y/y}\,dx`$. These are the earlier timing integrals with $\nu$ in the response instead of a gravitationally defined scale. If all three $M_j=1$ and $S=Y$, then the following values follow without prior knowledge of curvature or the sign of the coupling.

$$
 \alpha=1,\qquad K=0,\qquad \Lambda=0 .
$$

In particular $`a_E=mn_*/(3\nu^2)>0`$ and $b_E=0$ **conditional on those readings**. Choosing a different trial frequency need not produce those readings. No cosmic measurement is claimed here.

**Proof with error.** Suppose $|M_j-1|\le d\le10^{-4}$ and $|S-Y|\le sY$ on the supports, with $0\le s<1/4$. Each average picks some effective $x_i$ in its own support. Write $z_i=x_i^{2/3}$, $Y_i=Y(x_i)$, $u=\alpha-1$. Then

$$
 |uY_i-Kz_i-\Lambda|\le E Y_i,\qquad E=2.01d+|\alpha|s ,
$$

since $y_i=Y_i/M_i^2$ and $2/(1-d)^3<2.01$. The slopes $A=(Y_2-Y_1)/(z_2-z_1)$ and $B=(Y_3-Y_2)/(z_3-z_2)$ satisfy $`0<A<2.5`$ and $B>5$, using just the endpoints. Subtract adjacent inequalities before taking absolute values, or bound the differences of their signed residuals, to get

$$
 |uA-K|\le3.2E,\qquad |uB-K|\le6.8E .
$$

It follows that $|u|\le4E$, $|K|\le14E$ and from the first reading $|\Lambda|\le20E$. Therefore these hold with the known bound

```math
 E_*=(2.01d+s)/(1-4s)
```

in place of $E$. The [calculation](bridge.txt) and [formal checks](Record.lean) separate the endpoint arithmetic from the linear argument. At $s=d=10^{-4}$, $|\alpha-1|\le0.001205$. The ten-link test provides a tighter geometric bound without using the inventory.

## 4 · Finite counts and a failure control

As a separate finite comparison, give the one-use flags of [Clock](Clock.md) the response rate $`3\nu x\sqrt{Y}\,w_j(x)`$, depending on density alone. A clear flag has probability $e^{-M_j}$. Use $N=2^{35}$ independent flags per window. At $d=10^{-4}$ accept each if the fraction clear differs from $0.367879441$ by at most $0.18d$. The comparison constant differs from $e^{-1}$ by less than $10^{-9}$. At $|M_j-1|\ge d$ the true clear probability differs from $e^{-1}$ by at least $0.36d$, by monotonicity and the derivative on $[1-d,1+d]$. Either error therefore requires a sample deviation of at least $0.17d$. The three-window union bound $6\exp[-2N(0.17d)^2]$ is below $2\cdot10^{-8}$. This assumes ideal rates, synchronized gates and accurate counts. The price is 103,079,215,104 flags. It is an optional comparison, outside the budget of the ten-link protocol.

An exact ambiguity survives if inventory is open. For any $c>1$ take $`a_E=c\,mn_*/(3\nu^2)`$, $b_E=0$, $K=0$ and add a conserved copy of the material with density $(c-1)Y$ and corresponding pressure. This rescales the source along with the gravitational coefficient, keeping **the same metric**, the same readings and the same light paths. The extra source has positive energy. No improvement in timing precision resolves that ambiguity.

There is an alternative ideal determination of the coupling. In a pressure pair holding $h,K$ fixed in the notation of [Intrinsic](Intrinsic.md), the spatial Einstein tensor changes by $`X-h\,\mathrm{tr}_h X`$ for $X=\Delta\dot K$. A known nonzero total pressure change $\Delta S$ then satisfies $`\Delta S=a_E(X-h\,\mathrm{tr}_h X)`$. Any nonzero component fixes $a_E$ if both changes are measured. A single absolute normal energy measurement could then fix $b_E$. The needed controlled gravitational histories remain an assumption. A completely unobserved component proportional to the metric is indistinguishable from a shift of $b_E$.
