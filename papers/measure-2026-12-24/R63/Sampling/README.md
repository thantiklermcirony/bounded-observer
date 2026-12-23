# The gravitating clocks can measure their own correction

**R63 · Two classical Einstein–dust experiments**  
[Earlier sampler](../../R62/Meter/README.md) · [Signed curvature identity](../../R62/Median/README.md) · [Checks](check.py) · [Output](results.txt) · [Lean algebra](Sampling.lean) · [Log](Lean-log.txt)

A gravitating reader adds a term to spacetime Ricci. For comoving dust and waves released at rest, its contribution is determined by the trace of the tides that same dust experiences. The directional readings left over measure the wave metric. The density can vary from point to point and need not be supplied.

* In a spatially flat launch, **114 directional tides at 19 sites** suffice in our examples. We give a protocol using 228 elapsed radar times and explicit dependence on clock error and a local regularity budget. Even an unknown twist of the recovered metric need not be assigned to the base curvature.
* In a separate exact evolving family, **two elapsed times on one dust clock** distinguish the two curvature signs with an absolute timing tolerance of $10^{-6}$ in the chosen units. This proof has no unknown Taylor remainder. It uses more information about the preparation.

These are conditional observability results. The mass and velocity field of the clocks gravitate as a smooth pressureless continuum. We supply marked worldlines, proper-time records and ideal light relays in the test-signal limit. Pressureless dust by itself has no electronic state or reflector law. The energy of those operations and a finite catalog of individual clock masses are outside this model.

## 1. A single velocity replaces the boosts

Use signature $(-+++)$, $8\pi G=1$, zero cosmological constant, future unit dust velocity $u$ and positive rest density $\rho$. With a wave map $X$ into a positive metric $G$, the trace-reversed field equation is

```math
 R_{\mu\nu}=(X^*G)_{\mu\nu}
    +\rho(u_\mu u_\nu+g_{\mu\nu}/2).
```

Let the dust be normal to the marked launch slice with spatial metric $\gamma$. Use positive expansion $\Theta=\frac12\mathcal L_u\gamma$, $`\theta=\mathrm{tr}\,\Theta`$. Write $q$ for the spatial restriction of $`X^*G`$. Launch $dX(u)=0$. This last condition also follows on the flat isotropic launch below if the map has full spatial rank into a three-dimensional target. The momentum constraint forces $dX(u)$ to be orthogonal to every spatial map derivative.

Let $E_{ij}=R_{iuju}$ with the convention that relative geodesic acceleration is $-E$. Contracting the Gauss equation gives

```math
 R_{ij}={}^{(3)}R_{ij}(\gamma)+\theta\Theta_{ij}-(\Theta^2)_{ij}-E_{ij},
 \qquad \mathrm{tr}_\gamma E=R_{uu}=\rho/2 .
```

Thus in orthonormal launch coordinates on a flat region with $\Theta=H I$,

```math
 \boxed{\rho=2\mathrm{tr}\,E,\qquad q=(2H^2-\mathrm{tr}\,E)I-E.} \tag{1}
```

No other species may contribute unknown stress to this formula. A nonzero normal wave derivative adds its squared length to $R_{uu}$. Ignoring that term would bias the recovered $q$ downwards by the same scalar times $I$.

Measure $E(e,e)$ in the three coordinate directions and each of the three directions $(e_i+e_j)/\sqrt2$. Subtract the average of the two axial readings from each corresponding diagonal-direction reading to obtain $E_{ij}$. An absolute error $e_0$ per direction gives density error at most $6e_0$ and entry errors of at most $4e_0$ in $q$ by (1). Correlations between errors are unrestricted. These measurements all refer to **one comoving velocity**. We use spatial information about the launch metric and expansion that a sampler using timelike boosts would not necessarily have.

## 2. A launch where the correction varies

Use units $H=1$. On a coordinate patch about the origin take $\gamma=I$, $\Theta=I$ and the identity as initial map. In target coordinates $(x,y,z)$ use one of the metrics

```math
 q_k=dx^2+(1+kx^2)dy^2+(dz-y\,dx)^2,\qquad k=-1,0,1 .
```

Take the patch inside $(-1/4,1/4)^3$. The dust is initially comoving with
$$
 \rho_0=(3-y^2-kx^2)/2 .
$$
The Hamiltonian constraint reads $`\mathrm{tr}\,q_k+2\rho_0=6`$. The momentum constraint has both sides zero. The density is strictly positive. The clocks carry order-one mass in these units. All three experiments have the same initial spatial metric and expansion. Density is used to verify the launch and withheld from the observer.

**Local development.** This example only needs an open neighborhood of the marked sites. In dust proper time use $g=-dt^2+\gamma(t)$, $u=\partial_t$, $\rho=\rho_0/\sqrt{\det\gamma}$. The dust is geodesic and its current is conserved. The spatial equations and wave equation are

```math
 \dot\gamma=2\Theta,\qquad
 \dot\Theta=q+\tfrac12\rho\gamma-{}^{(3)}\mathrm{Ric}(\gamma)
                -\theta\Theta+2\Theta^2,\qquad
 D_t X_t+\theta X_t=\mathrm{tr}_\gamma DdX .
```

Here the last trace is spatial and $q$ is the evolving spatial pullback. These give analytic second-order equations solved for the second time derivatives of $\gamma,X$. The analytic Cauchy theorem gives a common short development on a compact subpatch. The constraints propagate by contracted Bianchi and conservation of the two source stresses. Explicitly the trace-reversed residual has zero spatial components, and its trace correction has zero divergence. The remaining normal and mixed components therefore satisfy a homogeneous first-order system solved for their time derivatives with zero initial data. Analytic uniqueness makes them zero. No extension through caustics is used.

**The output.** The recovered metric has unit Killing direction $\partial_z$. Its base is $dx^2+(1+kx^2)dy^2$, with Gaussian curvature $-k$ at the origin. Its intrinsic Ricci tensor there is
$$
 P_k=\mathrm{diag}(-k-1/2,-k-1/2,1/2).
$$
Indeed the first-kind Christoffel columns at the origin are zero except the permutations of $A_{12}=-e_3/2$, $A_{13}=e_2/2$, $A_{23}=-e_1/2$ in their first two indices. The curvature operator on $12,13,23$ is diagonal with entries $-k-3/4,1/4,1/4$. Adding the smallest and largest eigenvalues of $P_k$ gives $-k$, including a triple tie at $k=-1$. The [R62 identity](../../R62/Median/README.md) makes this rule valid even without a given fiber direction when a unit Killing field exists.

**A special shortcut.** If the family above is supplied, $`2\partial_{xx}\mathrm{tr}\,E=-k`$. Three traces at $x=-l,0,l$ give this exactly by centered second difference on the quadratic, with error at most $24e_0/l^2$. This shortcut depends on how the preparation links density to curvature. For example replacing $q_k$ by $q_k-(y^2+kx^2)dx^2$ makes the trace three and the dust density constant across all trials, while the base curvature at zero is now $1-k$. The normal trace alone is then blind to that change.

## 3. A certificate beyond the three reference profiles

Use the [19-site stencil](../../R62/Meter/README.md) with $l=1/16$, comprising the center, six axial neighbors and four corners in each of the three coordinate planes. Assume $e_0\le10^{-7}$ and absolute third and fourth coordinate derivatives of competing $q$ components at most one on the stencil box. Compare the reconstructed entries against any reference $q_k$ agreeing within $4e_0$ at every site. If no reference fits, this particular certificate abstains. The following bound covers **every** compatible metric under these regularity assumptions and the unit Killing hypothesis. It does not require that the actual law be one of the three quadratics.

The sitewise difference from the reference is at most $w=8e_0$ per entry. The reference is quadratic. The centered first, pure second and mixed second differences and their Taylor remainders bound the differences of the two center jets by
$$
 d_1=w/l+l^2/6,\qquad
 d_2=\max(4w/l^2+l^2/12,\ w/l^2+l^2/3).
$$
Put $r=3w$. At the center $`\|q-I\|\le r`$ and $`\|q^{-1}-I\|\le r/(1-r)`$ in operator norm. Each first-kind column differs by at most $a=(7/4)(3/2)d_1$ since $\sqrt3<7/4$. The reference columns have norm at most $1/2$. Hence the error of each product $A^Tq^{-1}B$ is at most
$$
 d_A=(a+a^2+r/4)/(1-r).
$$
In the curvature formula the four second derivatives have coefficients of magnitude $1/2$ and there are two such products. Thus each curvature entry differs by at most $d_R=2d_2+2d_A$. To contract, first use $I$ on the difference, then $q^{-1}-I$ on the actual tensor. The reference entries have absolute value at most $7/4$. The resulting Ricci component error and base curvature error are bounded by

```math
 d_P=3d_R+9(7/4+d_R)\frac r{1-r},\qquad
 |K_{\rm base}+k|\le 2\,\frac{3d_P+3r/2}{1-r}<0.118 .
```

The last step compares the Rayleigh quotients of $(P,q)$ and $(P_k,I)$ on all unit coordinate vectors, using $`\|P_k\|\le3/2`$, then takes both extrema. There is no division by an eigenvalue gap. A zero reference does not certify exact flatness. Without derivative control a small unsampled bump can alter a second derivative while preserving the readings.

## 4. From elapsed times to tides

Here is a way to implement the directional input without six extra streams of fast observers. At each site send two simultaneous radar pulses in the sense of marked destinations. For a unit chart direction $e$, comoving relays at coordinate displacements $re/2$ and $re$ return the respective first flashes without delay. Record each return on the emitting dust clock. Thus the unexpanded round-trip lengths are $r,2r$. The background dust and waves evolve while the light travels.

For the flat isotropic launch of §2 write $T_e(r)$ for the elapsed return time. In a sufficiently small convex region,
$$
 T_e(r)=r+\tfrac12 r^2+\tfrac16(1-E(e,e))r^3+c_e r^4+O(r^5). \tag{2}
$$
To see this, the synchronous curvature formula is $E=-\dot\Theta+\Theta^2$. Hence $\gamma=I+2t I+t^2(I-E)+O(t^3)$. Pass to $v=\log(1+t)$ and divide the metric by $(1+t)^2$, preserving the light cones. The spatial coefficient becomes $I-v^2E+O(v^3)$. On each leg $v=O(r)$ and the spatial variation of $E$ contributes only $O(r^3)$ to that coefficient. Null rays have coordinate acceleration $O(r)$ with $v$ as parameter, so their unit directions differ from the straight chord directions by $O(r^2)$. The Euclidean length excess from this bending is $O(r^5)$ because the endpoints are fixed. Integrating the null condition over the two legs gives return coordinate $v=r-E(e,e)r^3/6+O(r^4)$. Exponentiation yields (2). For smooth dependence at $r=0$ one may rescale space offsets and $v$ by $r$ first. The endpoint equations at zero scale are straight unit-speed rays with a nonsingular endpoint map in the two angles and travel time. The implicit function theorem on each leg supplies the Taylor expansion including the fourth-order coefficient.

With clock errors at most $\delta$ and $|T_e^{(5)}|\le M_5$ on $[0,2r]$ use
$$
 \widehat E_e=1-\frac{3}{4r^3}
 [16\widehat T_e(r)-\widehat T_e(2r)-14r-6r^2],
 \qquad
 |\widehat E_e-E(e,e)|\le\frac{51\delta}{4r^3}+\frac3{10} M_5 r^2 .
$$
The fourth-order term cancels. These are **228 return times**, with no need to compare clock origins between emitter and relay. The launch slice, destination labels and clock rate are supplied. Errors in the relay position, timing, path selection and readout must all fit the timing budget. Results at the 19 sites may be compared later. The short local existence argument does not build a long-lived collection network.

For scale only, $r=1/20000$, $\delta=10^{-22}$ and $M_5=100$ would give $8.52\times10^{-8}$ if the development and bound cover those paths. We have not proved that numerical fifth-derivative bound or supplied such clocks. Analyticity on the finite set gives some common finite bound and positive path range. For any such bound sufficiently small $r$, then sufficiently small positive $\delta$, achieve the tidal tolerance. The following separate experiment avoids this unknown constant.

## 5. Two returns in an exact evolving spacetime

For this second experiment let $\gamma$ be the product of a constant Gaussian curvature surface $\Sigma_K$ and a line with coordinate $z$. Assume $|K|\le1/4$. Take

```math
 g=-dt^2+a(t)^2\gamma,\quad X=\text{spatial identity},\quad
 q=(K+2d)\gamma_{\Sigma_K}+2d\,dz^2,
 \quad \rho=\frac{3(1-d)}{a^3},\qquad 1/4\le d\le3/4.
```

The observer knows the parameter ranges. The values of $d,K$ and the dust density are withheld. The target $q$ is positive. The map solves the wave equation since each product factor has the original spatial connection after constant rescaling. The dust is comoving. Set $a(0)=1,\dot a(0)=1$. The expanding solution has
$$
 \dot a^2=d+(1-d)/a,\qquad \ddot a=-(1-d)/(2a^2).
$$
Indeed $R_{tt}=-3\ddot a/a=\rho/2$, and

```math
 R_{ij}=\mathrm{Ric}(\gamma)_{ij}
       +(a\ddot a+2\dot a^2)\gamma_{ij}
       =q_{ij}+\tfrac12\rho a^2\gamma_{ij}.
```

The mixed components vanish. This is a solution through the entire experiment. The unit Killing direction is $\partial_z/\sqrt{2d}$. The signed control curvature is **$K/(K+2d)$**, distinct in general from the spatial $K$.

Place an emitter $O$ and two dust relays $A,B$ at fixed $z$. Mark two perpendicular initial spatial geodesic legs $OA=OB=1/2$ on the surface. Send one flash from $O$. At $A$ send both a direct return to $O$ and a signal relayed by $B$ to $O$. Select the shortest spatial legs. In conformal time $v=\int_0^t dt'/a(t')$ each spatial length equals the corresponding light travel time. The two elapsed proper times on the same clock are

```math
 t_1=F_d(1),\qquad t_2=F_d(1+h_K),\qquad
 F_d(L)=\int_0^L\left(\cosh(\sqrt d\,v/2)+
            \frac{\sinh(\sqrt d\,v/2)}{\sqrt d}\right)^2dv ,
```

where $h_K$ is the spatial distance $AB$. Differentiating the squared factor verifies the expanding solution. The legs do not require a measurement of $AB$ in advance.

For $K=0$, $h_0=1/\sqrt2$. For $K>0$ the distance is shorter, and for $K<0$ it is longer. In geodesic polar coordinates the angular length coefficient is $\sin(\sqrt K r)/\sqrt K$ or $\sinh(\sqrt{-K}r)/\sqrt{-K}$ respectively. Comparing to $r$ along the straight or minimizing path gives the strict inequalities. The selected legs lie within a convex patch of the simply connected space forms. This comparison uses the specified product model. It does not identify the sign of the internal curvature with that of physical space in general.

Infer $\widehat d$ by inverting the first time, clipping to the allowed interval. For $0\le L\le2$ the positive power series gives $\partial_d F_d(1)\ge1/12$ and $\partial_d F_d(L)\le18$. Indeed the unsquared factor at $z_0=v/2$ is $\sum_{n\ge0}d^n[z_0^{2n}/(2n)!+z_0^{2n+1}/(2n+1)!]$. It is at most $e^{z_0}<3$, with derivative between $z_0^2/2$ and $z_0 e^{z_0}/2$. Thus $|\widehat d-d|\le12\delta$ for time errors at most $\delta$. The signed statistic
$$
 \widehat D=\widehat t_2-F_{\widehat d}(1+1/\sqrt2)
$$
differs from its ideal value by at most $217\delta$. A result below $-217\delta$ certifies positive curvature and one above $217\delta$ certifies negative curvature. Otherwise abstain. Numerical inversion and evaluation errors, if present, must be included in these allowances or separately added.

For $K=\pm1/4$ the space-form right-triangle laws give
$$
 \cos(h_+/2)=\cos^2(1/4),\qquad
 \cosh(h_-/2)=\cosh^2(1/4).
$$
The [rational series checks](results.txt) give $h_+<0.704$, $`0.707<h_0<0.708`$, $h_->0.710$. Since $`F'_d\ge1`$, the ideal residual has magnitude greater than $0.002$. At $\delta=10^{-6}$ even twice the allowed residual error is smaller. The sign is therefore guaranteed for every allowed $d$ and either of these two preparations. The discrimination uses **spatial triangles** and the known relation in this matter family. The first experiment instead keeps the spatial geometry and expansion fixed and measures the directional tides.

**A numerical replay.** The script uses rational intervals to generate nine synthetic pairs, rounds them to six decimals and passes only the times to the decision rule. For instance, with $d=1/2$ the first time is $1.649346$ in all three trials. Second times $4.002430,4.018733,4.034730$ respectively certify positive curvature, require abstention and certify negative curvature. Bisection encloses the compatible $d$ range and compares the second time to all flat predictions in it. The series for $F_d$ through degree 24 has a tail bounded by $(2^{25}/25!)(13/12)$ since its exponential-series coefficients are in $[0,1]$ and $L\le2$.

## Checks and scope

Run `python check.py` for the [exact rational checks](results.txt). The script exhausts all 64 directional error vertices at each site for the linear correction, bounds the nonlinear curvature error analytically and checks the two clock margins. [Eight Lean statements](Sampling.lean) check the scalar density, subtraction, polarization error, radar cancellation and budget, warped field equation, first integral and sign margin. Geometry, local existence and signal propagation are written proofs. Neither experiment builds a microscopic transponder or derives the matter law from the ability to measure it.
