# Can the distinction arrive from outside the laboratory?

**R62 · A three-dimensional launch with identical initial gravitational data**  
[Guide](README.md) · [Why the inverse works](Inverse.md) · [Three fields](Median/README.md) · [Four fields](Rival/README.md) · [Checks](Launch/check.py) · [Output](Launch/results.txt)

The inverse calculation would be less informative if the experiment began with all the independent directions already exposed in the laboratory. We show that the laboratory can start blank. Use disjoint packets that each follow a single unit-speed geodesic in the space of field values. At first every gravitational observation, including all time derivatives at release, agrees across the tested laws. When the waves meet, the measured tensor acquires enough independent directions to recover an entire local geometry.

## 1. Statement

Let $(P,H,p)$ be a smooth Riemannian target of dimension $m=3$ or $4$ with a marked initial value $p$. Use four-dimensional Einstein gravity with $8\pi G=1$, zero cosmological constant and only this wave map for matter. Use the same profiles for all targets of the same dimension. Fix linearly independent **unit** vectors $E_i$ at $p$. A controller need not supply an orthonormal basis for the inverse. For comparing curvature effects between targets choose bases with the same Gram matrix.

At sufficiently small fixed $\epsilon>0$ the following are simultaneous.

* There is an asymptotically Euclidean time-symmetric Cauchy slice with compact support of matter gradients. The receiver region starts free of those gradients. Every packet has rank one wherever its gradient is nonzero. The initial stress and gravitational data are independent of the shape of $H$.
* There is a common nonzero interval after release throughout which the spacetime metrics agree. Initial matter energy is finite and of order $\epsilon^2$.
* Near the central event at time 3, $dX$ has rank $m$. The tensor $Q=\mathrm{Ric}(g)$ recovers the target metric up to local isometry by [Inverse](Inverse.md). For three fields a fixed receiving ball works on a fixed interval. For four use a spacetime neighborhood.
* Distinguishing curvature between targets with matched Gram matrices costs fourth-order precision in launch amplitude at fixed scale. Section 5 states the three-field result precisely.

## 2. Sending the fields

In reference coordinates on the initial slice put $r=|x|$ and $e=x/r$. Use the smooth step $L$ of [R61 §2](../R61/Drive.md) that is zero up to zero, one from one onwards. Form

```math
 \begin{aligned}
 w(r)&=L(2(r-2))L(2(4-r)),\\
 h_i(e)&=\mathrm{sgn}(e_i)L(10(|e_i|-0.8)),\qquad i=1,2,3,\\
 h_4(e)&=\prod_{i=1}^3 L(10(0.75-|e_i|)),\\
 p_i(x)&=\frac{r^2}{24}w(r)h_i(e).
 \end{aligned}
```

Use $h_4$ only for four fields. Take all profiles zero near the origin. The six caps of the first three packets are disjoint since $2(0.8)^2>1$. In the support of the fourth profile all three absolute coordinates are at most $0.75$. Thus distinct packets have separated supports, with a strictly positive gap.

Launch $X=\exp_p(\epsilon\sum_i p_i E_i)$, with zero initial normal derivative. The exponential map here follows target geodesics. Only one summand at a time is nonzero. Its squared derivative is exactly $\epsilon^2 dp_i\otimes dp_i$, using unit speed. This is a preparation condition. Without access to such excitations one cannot assume an apparatus realizes the construction. The inverse calculation does not require the unknown base curvature.

Take extrinsic curvature zero and spatial metric $\psi^4\delta$. Write $D=\sum_i|\nabla p_i|^2$ with reference gradients. The constraints are solved by

```math
 \psi(x)=1+\frac{\epsilon^2}{32\pi}
                \int\frac{D(y)\psi(y)}{|x-y|}\,d^3y .
```

As in [R61 §3](../R61/Drive.md), the integral operator times $\epsilon^2$ is a contraction on bounded functions at small strength. The smooth solution satisfies $\psi\ge1$ and $\psi-1=O(\epsilon^2)$. The momentum source is zero and the proper initial matter energy is $\epsilon^2\int D\psi^2/2$. These are the same data in all trials.

## 3. Why the early histories agree exactly

The wave-coordinate reduction and energy proof of [R61 §§3–4](../R61/Drive.md) apply to any smooth target on a compact coordinate neighborhood of $p$. Work through coordinate time 4. Use, for example, 24 derivatives in the initial estimates, to retain the fixed higher derivative bounds used below. The slab is common to any fixed finite list of smooth targets for sufficiently small $\epsilon$. The causal speed in these coordinates is below $11/10$.

Whenever a backward domain hits only one packet, the matter there is the composition of a free massless scalar $\varphi$ with its target geodesic $\gamma$. Indeed the wave map tension is $`\gamma'\Box_g\varphi+(\nabla_{\gamma'}\gamma')|d\varphi|_g^2`$, and the stress is the free scalar stress since $|\gamma'|=1$. This comparison works strictly locally by uniqueness of the reduced equations. One can extend the common metric data and the single scalar outside a backward cone for that comparison. Constraints are required on the actual data. Before the backward domains reach two different packets the metric therefore evolves identically in all trials. No target-space isometry between the two laws was used.

For an explicit gap, directions of two different packets are separated by at least $0.05$ in Euclidean chord distance, and both radii are at least 2. Since $|re-sf|^2=(r-s)^2+rs|e-f|^2$, the supports are at least $0.1$ apart. Through coordinate time $1/25$ the backward balls have diameter less than that. The initial interval of equality covers the **entire** slice. This is stronger than just matching a central observer before the first wave arrives.

## 4. Why full rank occurs

Identify each small target neighborhood by normal coordinates centered at $p$. The initial coordinate values are precisely $\epsilon\sum p_i E_i$. In these coordinates $H=H(p)+O(|X|^2)$ and the target Christoffels are $O(|X|)$. If $U_i$ solves the flat wave equation from displacement $p_i$ at rest, write $V=\sum_i U_i E_i$. The uniform local energy estimates give

```math
 g=\eta+O(\epsilon^2),\qquad X=\epsilon V+O(\epsilon^3),\qquad
 Q=\epsilon^2 V^*H(p)+O(\epsilon^4).
```

Indeed $X$ and its derivatives are initially and throughout the fixed slab $O(\epsilon)$, sourcing the metric at second order. Both the wave map source and changing the curved wave operator to the flat one then cost third order. One more product gives the asserted fourth-order remainder. These estimates hold with at least six derivatives on the fixed laboratory. Here $`V^*H(p)`$ uses the constant inner product on the tangent space.

Use $11/4\le t\le13/4$, $|x|\le1/5$. All sampling spheres in Kirchhoff's formula land inside the radial plateau. With $a=x\cdot e$ and $D_0=\sqrt{t^2-|x|^2+a^2}$ the displaced sphere calculation of [R61](../R61/Ball.md) gives
$$
 U_i=\frac1{24}\partial_t\left\langle h_i(e)\frac{(D_0+a)^4}{D_0}\right\rangle .
$$
Brackets denote normalized solid angle. For the first three angular functions only the odd kernel $4a(t^2-|x|^2+2a^2)$ contributes. Its derivative is $8ta$. Therefore **throughout the whole window**
$$
 U_i(t,x)=\frac{t}{3}\mu x_i,\qquad
 \mu=\int_0^1 u L(10(u-0.8))du \ \ge\ 19/200 .
$$
In the three-field trial the spatial Jacobian is a positive scalar times the basis matrix in leading order. This gives full rank on the ball, even if the basis is oblique. The strength needed to control the remainder depends on its conditioning. At the center these waves vanish and their time derivatives vanish.

For four fields the even packet has zero spatial gradient there. Direct spherical integration gives
$$
 U_4(t,0)=\frac{t^2}{8}\nu,\quad
 \partial_t U_4(t,0)=\frac{t}{4}\nu,\qquad
 \nu=\langle h_4\rangle\ge 0.0098 .
$$
Indeed on eight disjoint spherical caps of chord radius $0.07$ centered at the unit body diagonals every absolute coordinate is below $0.65$, and each cap has probability $0.07^2/4$. The four-dimensional leading derivative matrix at time 3 has determinant of magnitude $\mu^3(3\nu/4)$ times the absolute basis determinant. This remains nonzero in a fixed spacetime neighborhood after division of the true derivative matrix by $\epsilon$ and taking $\epsilon$ small. The [full-rank inverse](Rank/README.md) can therefore use incoming packets with no initial velocity or a priori marked control plane.

The estimates are stated in a common wave-coordinate chart. A geodesic initially normal near the origin shifts position, frame and time by $O(\epsilon^2)$ over the finite interval. A slightly smaller patch, or the same compact window with its available buffer, preserves rank for small strengths. After recovering the target metric the inference is intrinsic.

## 5. What an error bar must cost

Consider a three-field trial at time 3. In the packet coordinates, the measured spatial restriction of spacetime Ricci is

```math
 q_\epsilon=\epsilon^2 M+\epsilon^4 H_\epsilon(x),\qquad
 M_{ij}=\mu^2\langle E_i,E_j\rangle,\qquad \|H_\epsilon\|_{C^4}\le C .
```

The leading matrix is constant in space. The same form holds in normal release coordinates at common proper time 3 by differentiating the geodesic equations, since the coordinate change is the identity plus $O(\epsilon^2)$ in the needed norms. Constants may depend on the launch and target. This special affine leading wave makes fixed-spacing estimation possible.

**Sufficiency.** On a fixed central stencil of spacing $h$, estimate first and second derivatives by centered differences. Suppose each observed metric entry has absolute error at most $\delta$. Constant terms drop out. For $`0<h<1/10`$ the errors in the first and second derivatives are bounded by constants times $\epsilon^4 h^2+\delta/h$ and $\epsilon^4 h^2+\delta/h^2$. Normalize the metric by $\epsilon^2$. Its inverse stays bounded for $\delta\ll\epsilon^2$. Its first two derivative sizes are $O(\epsilon^2)$ and the errors are $O(\epsilon^2 h^2+\delta/(\epsilon^2 h^2))$. On bounded jets of uniformly positive metrics the orthonormal Ricci operator is a smooth function of metric and jets. Its extremal eigenvalues are Lipschitz in operator norm. Rescale its curvature by $1/\epsilon^2$ for the original metric. Thus the [extreme-sum estimate](Median/README.md) satisfies
$$
 |\widehat\kappa-\kappa(X(3,0))|\ \le\ C'\left(h^2+\frac{\delta}{\epsilon^4 h^2}\right)
$$
when the right side stays bounded, for positive meter and regularity margins fixed beforehand. Here and below $\kappa$ is evaluated on the projected base point. Its difference from $\kappa(p)$ is $O(\epsilon^3)$ since $V(3,0)=0$. To separate a fixed nonzero curvature gap choose $h$ sufficiently small and then $\delta\le c\epsilon^4$ with a sufficiently small constant. For consistent estimation without a fixed gap one may take $\delta=o(\epsilon^4)$ and balance the terms. The [meter](Meter/README.md) gives an explicit finite-data example on a separate, fully specified preparation.

**Necessity for bounded absolute error.** Take two different base curvatures, for example hyperbolic and spherical unit surfaces times a flat line. Use the same profiles and initial Gram matrix. Throughout the common slab their $Q$ tensors differ by at most $C''\epsilon^4$. Even the metrics $g$ differ by this order. Subtract the reduced gravitational equations with the same initial metric and use the finite-slab estimates as in [R61 §5](../R61/Drive.md). The same bound holds for any fixed collection of tidal readings with bounded observers and smooth response, with matched initial geodesic data. In a common chart the componentwise midpoint data fit both trials if the absolute tolerance exceeds half their separation. A tolerance asymptotically larger than $\epsilon^4$ cannot guarantee the correct sign from those readings. No probabilistic cancellation of errors was assumed.

This establishes the power of $\epsilon$ for this matched experiment. It is not an optimal constant or a bound on adaptive devices whose boost, gain, duration or access to individual matter fields grows without limit. The result gives a precision target. It supplies neither a cost-free sensor nor a self-consistent quantum observer with that precision.

## 6. What would falsify the model?

A recognized unit receiver and the same constant-curvature base predict the same extreme sum at every regular measured point and for every change of twist. A reproducible disagreement beyond calibrated errors excludes that combination. If an experiment fails the positivity, rank, regularity or symmetry requirements first, the interpretation fails earlier. These tests compare specified laws. They are not observations that any of those laws governs our universe.
