[All studies](../README.md) · [Original source](../../../papers/observation-2026-12-24/Inside-R109/Response.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# An active probe makes the hidden sign gravitationally visible

[R109](README.md) · [Write](Seed.md) · [Fourth-order check](../../../papers/observation-2026-12-24/Inside-R109/Seed/response.py) · [Results](../../../papers/observation-2026-12-24/Inside-R109/Seed/response.txt)

A complete passive history of the spacetime misses the record. Can a question asked at the same energy on both records make them distinguishable in the metric itself? In the model of [Seed](Seed.md) the answer is yes. The response first differs in the fourth order of time for the spatial Ricci component studied below.

**Scope of the intervention.** We prepare new Cauchy data in an already written region. This is an active counterfactual experiment with the constraints enforced. Dynamically implementing that rotation with a local device is open. We do not splice incompatible velocities across an unforced equation of motion.

## 1. Keep the full equations during the probe

Let $\Psi=(\phi,X,Y)$ and $G=d\phi^2+e^{-a\phi}h$ be the target in Seed. Retain the two torus symmetries and write $W=\partial_T\Psi$, $S=\partial_x\Psi$. Norms, inner products and covariant derivatives $D$ in this calculation use $G$. On the metric $e^{2B}(-dT^2+dx^2)+(T/T_0)(dy^2+dz^2)$, the wave map and Einstein equations reduce to
$$
D_TW=D_xS-W/T,\qquad D_TS=D_xW,
$$
$$
B_T=\tfrac12\kappa T(|W|^2+|S|^2)-1/(4T),\qquad
B_x=\kappa T\langle W,S\rangle.
$$
The second wave equation expresses torsion freedom. The first uses $\sqrt{-g}g^{TT}=-T/T_0$ and its spatial counterpart. The two gravity equations are the sum of the $TT,xx$ equations and the $Tx$ equation in [Spatial](Spatial/README.md).
 The map equations give $\partial_x B_T=\partial_T B_x$ and
$$
B_{TT}-B_{xx}=\tfrac12\kappa(|S|^2-|W|^2)+1/(4T^2).
$$
Thus the remaining Ricci equations hold as well. In particular $`\mathrm{Ric}_{xx}=\kappa |S|^2`$. The dilaton $\phi$ now evolves as part of the map. Freezing it to its original history would give the wrong probe.

Only short-time smooth solutions are needed. In target coordinates the two variables $W\pm S$ obey first-order transport along opposite null characteristics with identical source $-W/T-\Gamma(\Psi)(W+S,W-S)$. Integrate these and $\Psi_T=W$ from smooth data. On a compact coordinate patch with $T$ bounded away from zero the source is Lipschitz on bounded sets. The integral map is a contraction on a short time strip, with spatial derivatives through any fixed finite order included in the norm after taking sufficiently smooth data. Subtracting the two transport equations preserves $S=\Psi_x$. This also gives the domain of dependence inside the null lines. Integrate the compatible gravity equations for $B$.

## 2. Rotate the velocity, holding energy and initial geometry fixed

On a slice $T=C>T_0$ choose a compact interval strictly inside the written slab. The map is spatially constant there, at $(\phi_c,\sigma,0)$, $\phi_c=\log(C/T_0)/a$. The original $S$ is zero and $W=V e_\phi$ with $V=1/(aC)$. Take an orthonormal frame $e_1,e_2$ of the fibre at this point. Prepare
$$
w(x)=V[\cos\beta(x)e_\phi+
\sin\beta(x)(\cos(\omega x)e_1+\sin(\omega x)e_2)]
$$
as the new velocity, leaving the field values unchanged. Use a smooth angle supported in the interval, equal to a fixed $\beta$ with $0<\beta\le\pi/2$ near the centre, and $\omega\ne0$. Outside keep the previous data. All velocities retain their previous norms and $S=0$ on the changed region. The initial energy, momentum, all stress components, metric and extrinsic curvature therefore agree, including through the taper.

This prescription uses a velocity of **fixed norm** $V$ and spatial rotation in the local kinetic metric. The coordinate component along $Y$ differs between signs. Applying the same raw coordinate velocity would already distinguish them by input energy. The result below is independent of the particular orthonormal fibre basis, its handedness and the initial phase. Access to the kinetic normalization is a real assumption.

## 3. Identify the first difference

Work in the central constant-angle neighbourhood. Primes denote spatial derivatives of the initial vector in its fixed tangent space. Put $P=w'$, $A^2=|P|^2=V^2\omega^2\sin^2\beta$. Then $P\perp w$ and $w'''=-\omega^2 P$. Use the curvature convention $[D_T,D_x]Z=\mathcal R(W,S)Z$ in which $\langle\mathcal R(P,w)w,P\rangle=K V^2 A^2$ for the sectional curvature of that plane. At $T=C$ the equations above give
$$
S=0,\qquad D_TS=P,\qquad D_T^2S=-P/C,\qquad
D_T^3S=w'''+2P/C^2+\mathcal R(w,P)w .
$$
For the last derivative start from $D_T^2S=D_x^2 S-D_xW/T+\mathcal R(W,S)W$. Every commutator on differentiating the spatial derivatives vanishes initially since $S=0$. Differentiating the explicit curvature term leaves one factor $D_TS=P$.

In a target frame parallel along $T$ at fixed $x$, square the Taylor series in $t=T-C$ to obtain

```math
\mathrm{Ric}_{xx}=\kappa A^2\left[
t^2-\frac{t^3}{C}+
\left(\frac{11}{12C^2}-\frac{\omega^2}{3}-\frac{V^2 K}{3}\right)t^4\right]+O(t^5).
```

The two sectional curvatures are $`K_\sigma=-a^2/4+\sin^2\beta\,e^{a\phi_c}K_h(\sigma)`$ by the warped target formulas. As $K_h(+1)=-5/4$ and $K_h(-1)=3/4$,

```math
\boxed{\mathrm{Ric}_{xx}^{(+)}-\mathrm{Ric}_{xx}^{(-)}
=\frac{2\kappa}{3}V^4\omega^2 e^{a\phi_c}\sin^4\beta\ t^4+O(t^5).}
```

This difference is strictly positive at sufficiently small positive time. It vanishes at this order with no spatial modulation, no tilt or a flat fibre. An arbitrarily weak rotation reduces this leading signal by the fourth power of its small angle.

**Invariant reading.** Select the equal-area torus slices, so $T$ is fixed by orbit area. In their longitudinal unit direction $n=e^{-B}\partial_x$, the local reading is $`\mathrm{Ric}(n,n)=e^{-2B}\mathrm{Ric}_{xx}`$. The initial $B,B_T,B_{TT}$ agree by the constraints, $S=0$ and $D_TW=-w/C$. Hence the leading difference above is simply multiplied by $e^{-2B(C)}$. This is a difference a local curvature probe could in principle resolve given adequate precision. It requires no identification of the two field-coordinate systems in the final measurement.

The calculation is local in time, with smooth data. It proves separation for sufficiently short positive times, without specifying a practical error tolerance. The [independent series calculation](../../../papers/observation-2026-12-24/Inside-R109/Seed/response.py) works in the original coordinates and evaluates the polynomial coefficient without inserting the sectional curvature formula into the evolution. A complete autonomous write, read and restoration procedure with finite resolution is still open.

## 4. Reverse the calculation to identify the local kinetic geometry

There is a more general conclusion. Use a constant initial field on a patch of a homogeneous slice with nonzero velocity norm $V$. Choose any orthonormal pair $e_1,e_2$ in its full target tangent space, and turn the velocity in their plane at spatial angular rate $\omega$ near the centre. This is the preceding calculation at full tilt. A smooth rotation back to the original velocity in the outer patch preserves the constraints. No special coordinates, warp or sign pair are needed for the short-time argument.

Let $c_4$ be the fourth Taylor coefficient of $`\mathrm{Ric}_{xx}`$ at the centre, in the displayed areal coordinates. Recover it from the unit component using the measured longitudinal metric factor if necessary. Then the sectional curvature of that plane at the prepared point is
$$
K(e_1,e_2)=\frac{3}{V^2}
\left(\frac{11}{12C^2}-\frac{\omega^2}{3}
-\frac{c_4}{\kappa V^2\omega^2}\right).
$$
The input norm and spatial frequency are calibration data. This is an inverse result for a family of preparations. Uniform rotation in space with no spatial variation gives $S=0$ and keeps the geometry blind to direction. The variation in direction **across neighbouring sites** is essential.

In target dimension $n$ a finite menu of such preparations determines the entire curvature tensor at that point up to frame choice. Indeed let
$$
B(x,y,z,w)=\langle\mathcal R(x,y)w,z\rangle,\quad
Q(x,y)=K(x,y)(|x|^2|y|^2-\langle x,y\rangle^2).
$$
For dependent arguments set $Q=0$. Otherwise orthonormalize the pair for the experiment. The curvature symmetries give $Q(x,y)=B(x,y,x,y)$. Put
$$
L(x,z;y)=\frac{Q(x+z,y)-Q(x-z,y)}4,\qquad
D(x,z;y,w)=\frac{L(x,z;y+w)-L(x,z;y-w)}2 .
$$
Then $L=B(x,y,z,y)$ and $D=B(x,y,z,w)+B(x,w,z,y)$. By the algebraic Bianchi identity,
$$
3B(x,y,z,w)=D(x,z;y,w)-D(x,w;y,z).
$$
Evaluating the formula on basis quadruples costs at most $8n^4$ sectional queries before reuse. This loose bound counts ideal coefficient measurements. Extracting a derivative from noisy finite observations is a different resource question.

Thus a family of gravitational responses determines a local invariant which an entire passive spacetime history failed to determine. This conclusion requires the two-symmetry Einstein wave-map equations, repeatable initial data, a known tangent-frame calibration, and access to derivatives. It does not reconstruct the global target, its topology, a unique matter action or a fundamental law from boundedness alone.
