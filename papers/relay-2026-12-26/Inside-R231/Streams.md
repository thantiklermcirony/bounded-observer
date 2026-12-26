# Which local geometries can gravitating matter actually produce?

**Daniel John Murray · The Bounded Observer · R231 · Construction for review**

[Main theorem](Law.md) · [Exact matrices](stream.py) · [Rank results](stream.txt) · [Worked example](Witness.md) · [Formal checks](Checks.md)

**Local realization theorem.** At an event prescribe the derivatives of a Lorentz metric through any fixed order $r\ge2$. Suppose its Einstein tensor satisfies the strict dominant energy condition. There is an analytic local Einstein solution with the same derivatives through that order, containing the recording apparatus of [Law §2](Law.md), positive independently moving dust streams and finitely many canonical scalar and Maxwell fields. For $r\le4$ the same fourteen dust directions work in every orthonormal frame, with the frame chosen at the central event and the density profiles tailored to the data.

The existence assertion is local about one event. The number of streams for higher orders may depend on $r$. Values, derivatives and the radius of the resulting solution need not be uniform across a family of prescribed jets. The result does not assert that all prescribed metric functions or even all infinite jets occur. Dust is an ideal continuum, and the construction stops before any individual flow loses regularity.

## 1 · Set the central stress and turn on the recorder

Take an analytic target metric agreeing with the required finite jet, for instance the Taylor polynomial on a sufficiently small patch. Choose Gaussian coordinates there,

$$
 g=dt^2-h_{ij}dx^idx^j,\qquad h_{ij}(0)=\delta_{ij}.
$$

Here $t$ is Gaussian time, distinct from the counter coordinate in [Law](Law.md). Work in the positive time direction. Use $\epsilon>0$ and $n_0>0$ as small as needed. Set the recorder density to $n_0$ initially, and its velocity at the event to the unit normal. Set the initial spatial velocity derivatives to make $\nabla\cdot U$ nonzero there. This is possible because the spatial trace is free, while $U^0$ is fixed by normalization and has zero first variation with spatial velocity at rest.

Take the fourteen wave components to have common central value $\epsilon$. The reference has constant initial value and zero speed. In the following list, each indicated initial perturbation is multiplied by $\epsilon$. Unlisted speeds vanish and unlisted initial values are constant.

| Components | Perturb the initial value by | Initial speed divided by $\epsilon$ |
| --- | --- | --- |
| 1 | zero | $1$ |
| 2 to 4 | $x^i$ | zero |
| 5 to 7 | zero | $x^i$ |
| 8 to 13 | $x^ix^j/(1+\delta_{ij})$ for $i\le j$ | zero |

Subtracting the reference row leaves independent time, spatial, mixed, and symmetric spatial Hessian columns. The resulting fourteen-row matrix including values has rank fourteen. Multiplication of all fields by the same nonvanishing function and changing coordinates are invertible operations on full second jets with the lower orders included. Divide by the reference, use the material chart and remove its constant row and the value column. This gives rank thirteen for the ratio inverse. Set the initial phase counter to zero and use a short patch where its rate is positive. All the fields remain nonzero there. The sensor energy and pressures in [Law §5](Law.md) follow from the initial velocity square sum $\epsilon^2$, spatial gradient matrix $\epsilon^2 I$ and field square sum $14\epsilon^2$.

Choose finitely many stream directions as in section 2. Assign each a strictly positive but sufficiently small central weight. Use sufficiently small recorder data too. The residual between the target Einstein tensor at the event and these contributions is still strictly dominant. In its orthonormal rest frame it is diagonal with energy $\rho>|p_i|$. Decompose it using the eight pressure vertices $(1,s_1,s_2,s_3)$ with $s_i=\pm1$. The coefficients

$$
 c_s=\rho\prod_{i=1}^3\frac{1+s_i p_i/\rho}{2}
$$

are positive and reproduce every diagonal entry by direct summation. Each vertex can be supplied by a separate familiar field.

* All pressures negative comes from the value of a scalar with potential $\phi^2/2$ and zero gradient at the event. All positive comes from a purely temporal gradient of a massless scalar.
* One positive pressure comes from a purely spatial massless scalar gradient on that axis. Two positive pressures come from a pure Maxwell electric field on the remaining axis.

For a coefficient $c_s$ the nonzero amplitude, derivative or electric field has magnitude $\sqrt{2c_s}$ in the standard normalization of field energies. There are at most five scalar fields and three independent Maxwell fields in addition to the recorder. The use of independent electromagnetic fields avoids interference terms. These are stipulated matter species in a mathematical library. They are not a count of known fundamental fields. For the energy conditions on these stress tensors see [Maeda and Martínez](https://arxiv.org/abs/1810.02487).

Transform their event data to the chosen initial frame. Prescribe analytic initial scalar values and velocities with those first jets. The Maxwell electric and magnetic vectors in the initial normal frame may both be nonzero after the boost. Give each locally constant **densitized** spatial components $`\sqrt{\det h}\,E^i`$ and $`\sqrt{\det h}\,B^i`$ equal to their event values. Both source-free Gauss constraints then hold on the patch. Use source-free Maxwell evolution, the canonical Klein–Gordon equations and the specified fluid equations. These contributions are conserved on any background when their respective equations hold.

## 2 · Fill the remaining stress derivatives

First work on the analytic target metric held fixed. For stream $j$ choose an analytic future timelike initial velocity field $u_j$, extended by geodesic motion. Its contribution is $d_j u_j^a u_j^b$, where

$$
 u_j^a\nabla_a u_j^b=0,\qquad \nabla_a(d_j u_j^a)=0 .
$$

Unit normalization is optional. A nonunit affine velocity has constant squared norm along its trajectories. On normalizing it, the physical mass density becomes $`d_j\,g(u_j,u_j)`$. The streams are independent, so streams with distinct velocities can pass through the same point.

Write $Z^{ab}=G^{ab}-T^{ab}$ on this fixed target, including the recorder, auxiliary fields and dust in $T$. The central value has been matched. Once derivatives below order $m$ agree, conservation implies the order $m$ mismatch belongs to

```math
 \ker C_m,\qquad
 C_m:\mathrm{Sym}^2 V\otimes\mathrm{Sym}^m V^*
 \longrightarrow V\otimes\mathrm{Sym}^{m-1}V^*,
 \qquad (C_m z)^b_I=\sum_a z^{ab}_{a I}
```

for $V$ the tangent space. Differentiate the divergence identity $m-1$ times. All connection terms contain mismatch derivatives of lower order.

Changing only order $m$ spatial derivatives of an initial stream density leaves all lower derivatives unchanged. In the order $m$ change of the spacetime jet, contraction of any derivative slot with $u$ vanishes by differentiating the continuity equation. Restriction to the initial spatial tangent space is an isomorphism from $\mathrm{Sym}^m\mathrm{Ann}(u)$ because $u$ is transverse. The possible changes therefore span

$$
 u\otimes u\otimes \xi^{\otimes m},\qquad u\text{ future timelike},\quad \xi(u)=0 .
$$

**Span lemma.** This span is exactly $\ker C_m$. A functional on the ambient space is a polynomial $P(u,\xi)$ of bidegree $(2,m)$ on pure tensors. If it annihilates those changes it vanishes for all future timelike $u$ on $\xi(u)=0$. On $u^0\ne0$ substitute $\xi_0=-\sum_i u^i\xi_i/u^0$. Clearing denominators gives a polynomial vanishing on an open real set. Thus $P$ is divisible by $\xi(u)$ after localizing at $u^0$. The linear form in the $\xi$ variables has relatively prime coefficients $u^0,\ldots,u^3$, so is primitive and irreducible and does not divide $u^0$. The divisibility holds in the original polynomial ring. The quotient has bidegree $(1,m-1)$, precisely the range of multipliers representing the dual of contraction. This proves the assertion by annihilators. The dual is injective, so the contraction is onto.

A finite subfamily suffices at each fixed order by finite dimensionality. Take their union through $m=r-2$ and include four independent timelike directions. This choice can be made before choosing the small positive central weights. Fix density derivatives successively from $m=1$ through $r-2$. The coefficients can have either sign because the central densities are strictly positive and the patch may shrink. Realize the finite lists by analytic initial functions. The full mismatch now vanishes to order $r-2$ at the event **on the target**.

## 3 · Convert the event calculation into an exact solution

The preceding calculation on the target does not make it a solution away from the event. There are two further steps.

**Exact constraints.** Use the Gaussian initial spatial metric and its first time derivative from the target on the whole small initial patch. The four components $G^{0b}$ on that slice are the constraint expressions depending only on these data and their spatial derivatives. Change the four initial densities belonging to the independent velocities by solving

```math
 \sum_{j=1}^4 u_j^0 u_j^b\,\delta d_j=Z^{0b}
```

pointwise on the slice. The coefficient matrix is invertible near the event. Each analytic correction has zero derivatives through order $r-2$ at the centre because the right side does. The corrected densities remain positive after shrinking, and the constraints hold identically. No change in data of the Maxwell fields or recorder is required.

**Evolution.** Evolve the coupled Einstein and matter system in Gaussian coordinates. The spatial trace-reversed equations have leading time term $\partial_t^2 h_{ij}/2$ on the geometric side and no second derivatives of the metric on the matter side. They solve for these six derivatives. Introduce spatial and first time derivatives of the scalar fields and spatial metric as separate variables. Their defining relations propagate by cross differentiation. The wave and scalar equations solve for the second time derivatives, and the source-free Maxwell curl equations solve for the field velocities. The Maxwell divergence constraints propagate by the exterior derivative identities. In the recording fluid, conservation of number and the spatial projections of its forced stress equation determine density and spatial velocity derivatives. The principal time coefficients at initial rest are one and the positive enthalpy, up to signs for raised indices. The energy projection follows from the equation of state. For each dust stream solve first for $\partial_t u^a$ and then $\partial_t d$ using $u^0>0$. This is an analytic first-order system solved for its time derivatives near the event. The same argument applies to the matter equations on the original fixed target.

Cauchy–Kowalevski gives a local analytic solution. With $Z=G-T$, the spatial trace-reversed equations imply $Z_{ij}=h_{ij} Z_{00}$. Conservation and Bianchi give the homogeneous first-order system $\nabla^a Z_{ab}=0$ in the four remaining components, with zero initial data and invertible principal time matrix. Analytic uniqueness makes all components zero. For context on dust Cauchy problems see [Choquet-Bruhat and Friedrich](https://arxiv.org/abs/gr-qc/0605096). The argument here is local analytic evolution with finitely many separately transported streams. We invoke no global dust existence result.

**Why the prescribed jet survives.** The target metric solves the spatial evolution equations with residual vanishing through order $r-2$. All its initial metric data match. The changes of initial matter data vanish through order $r-2$ in the first-order matter variables. Compare Taylor derivatives by the number of time indices. Given the metric and its first derivatives on a slice, the matter time recursions use at most first derivatives of those matter variables and first derivatives of the metric, whose spatial derivatives are available from previously determined slices. More precisely, after matching metric derivatives of total order through $r$ having at most $j+1$ time indices and matter derivatives through $r-2$ having at most $j$ time indices, the spatial Einstein equations differentiated $j$ times in time and up to $r-2-j$ times in space supply the metric derivatives with $j+2$ time indices. The matter equations similarly supply the next time derivatives through total order $r-2$, using the already matched data. This starts at $j=0$ and ends at $j=r-2$. All desired derivatives agree. Returning to the original chart gives the prescribed jet.

## 4 · Fourteen directions and an exact test

For $m=1,2$ the number of free derivatives is

$$
 D_m=10\binom{m+3}{3}-4\binom{m+2}{3}=36,\ 84
$$

respectively. At order zero it is ten. As free coordinates keep every spatial-spatial stress derivative and every purely spatial derivative of a component with one or two time indices. The other entries are determined by the divergence, in order of increasing number of time derivatives. At each order, one prescribed velocity supplies $\binom{m+2}{2}$ independent initial density derivatives. At second order thirteen velocities give at most 78 entries. Fourteen is minimal for this linear density interpolation with fixed velocity fields. It is not a minimum for other matter models or for learning a particular law.

[stream.py](stream.py) lists fourteen $u=(2,i,j,k)$ with $i,j,k$ in $`\{-1,0,1\}`$. Each is future timelike. The three covectors $u^0dx^i-u^i dt$ span its annihilator. The columns use the unnormalized symmetrized products of these covectors times $u\otimes u$. [The selected column indices](stream.txt) give square matrices of sizes 10, 36 and 84. Their integer right inverses up to scale have denominators 20, 576 and 4608, respectively. [Lean](Record.lean) verifies the three surjections over the reals, with [certificate.py](certificate.py) checking their origin in the computed arrays. Order zero provides enough linear directions and in particular four independent fluxes. It does not say that these fourteen positive streams realize arbitrary zeroth-order stresses. That is why section 1 supplies the additional matter.

For $r=4$ no extra streams are needed beyond those fourteen. The numerical witness checks the second-order transport equations and gravitational mismatch on an explicit target. The general induction, constraint correction and existence argument above require mathematical review.
