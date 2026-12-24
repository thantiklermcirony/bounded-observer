[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R111/Nonlinear/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Does the transverse test survive its own gravitational field?

[Pulse and readout](../Across/README.md) · [Research guide](../README.md) · [Algebra](../../../../papers/observation-2026-12-24/Inside-R111/Nonlinear/check.py) · [Transcript](../../../../papers/observation-2026-12-24/Inside-R111/Nonlinear/results.txt)

## Conditional small-amplitude result

There is an independently prepared Einstein–matter model with the same background geometry and linear transverse response as the test in Across. It admits a nonzero interval of pulse amplitudes for which the **threshold decision** survives nonlinear evolution, including the change in the metric. The construction gives no numerical lower bound on the width of that interval. It concerns a local field reading on an ideal freely falling detector path. The detector's own mass and recording dynamics are still omitted.

For this result take $T\in[3,3.27]$, $0\le\eta\le12$, and a spatial three-torus with periods at least 4. Use the metric, displacement range, clock interval and initial profile in [Across](../Across/README.md). The launch slice is given directly at $T=3$. The earlier process that wrote the record is not part of this existence result. We work entirely below $\phi=\log 4$, so the later switch and the material of the R111 transfer experiment are unnecessary.

## 1. Reproduce the plateau with smooth matter

Use the scalar kinetic metric
$$
d\phi^2+e^{-\phi}(dX^2+dY^2+dU^2)+dw^2+\tfrac15 dZ^2
$$
and the same interaction $-\eta C_{abc}C^{abc}/(2\cdot3!)$, $C=d\phi\wedge dZ\wedge dX$. The new pair $Y,U$ replaces the earlier material background. Take
$$
\phi=\log T,\quad X=\sigma=\pm1,\quad Z=x,\quad w=0,\quad Y=qT,\quad U=qx,\qquad q^2=1/96,\quad q>0.
$$
Use circle targets of periods $P_x,qP_x$ for $Z,U$, respectively, if the longitudinal coordinate has period $P_x$. Equivalently use their affine lifts with periodic perturbations. The two added equations hold since $Te^{-\phi}=1$. Their equal timelike and spacelike derivative norms cancel in the scalar clock equation. Their trace-reversed stress adds $\kappa q^2/T=1/(64T)$ to each of the $TT,xx$ Ricci components, with no flux or transverse term. Thus the solution has
$$
A=T,\qquad L=2\sqrt{T/3}\exp\left[\tfrac3{40}(T^2-9)+(T-3)/64\right].
$$
The extra interaction and its first variation vanish on this background.

## 2. Launch while satisfying the constraints exactly

Let $P=\chi_x\chi_z f$ be the compact pulse profile of Across with cutoffs between zero and one. At $T=3$ keep every field value and all metric data fixed. Change only two coordinate velocities,
$$
X_T=\varepsilon P,\qquad
\phi_T=\tfrac13\sqrt{1-3\varepsilon^2P^2}.
$$
The spatial derivatives of these two fields vanish at launch. Thus $C=0$ and the new term contributes no initial stress. The change contributes no momentum and
$$
\phi_T^2+X_T^2/3=1/9
$$
pointwise. The same lapse multiplies both physical velocities, so the normal energy agrees exactly. The Hamiltonian and momentum constraints are satisfied by the unchanged spatial metric and extrinsic curvature. The adjustment of $\phi_T$ starts at order $\varepsilon^2$. For example, $|\varepsilon|\le0.001$ suffices for a positive initial radicand by $\sup P\le140/(64w_{\rm pulse})$ with $w_{\rm pulse}=0.006$. This particular number is **only an initial-data check**.

## 3. Why local nonlinear evolution is available

Use generalized harmonic gauge with source fixed to match the background connection in these coordinates. The reduced metric equations have wave principal part and matter stress depending at most on first derivatives. The scalar equations involve at most first derivatives of the metric. On scalar solutions the matter divergence vanishes by diffeomorphism invariance. Taking the divergence of the trace-reversed reduced equations therefore gives the homogeneous gauge-constraint wave equation just as in the vacuum derivation. The unchanged metric data satisfy the gauge conditions initially. Their normal gauge derivatives vanish by the four Einstein constraints, so the reduced solution satisfies the full equations. For the gauge argument see Lindblom and collaborators, [A New Generalized Harmonic Evolution System, equations 11–16](https://arxiv.org/pdf/gr-qc/0512093#page=4).

For the scalar equations let $P^{\mu\nu}$ be the matrices of second partials of the Lagrangian density with respect to field derivatives. They satisfy $(P^{\mu\nu})^{\mathsf T}=P^{\nu\mu}$. In an orthonormal frame on the background the velocity block $P^{00}$ is positive definite. The negative of the entire spatial block $`(P^{ij})_{ij}`$ is positive definite. In fact only the two transverse $X$ diagonal entries are changed from the kinetic form, to
$$
T^{-1}\left(1-\eta/(TL^4)\right)\ \ge\ 3/(4T).
$$
The [Hessian check](../../../../papers/observation-2026-12-24/Inside-R111/Nonlinear/check.py) differentiates the alternating product before evaluating the background. The other fields have their positive kinetic coefficients. The coordinate lapse and stretches preserve positivity. These inequalities are uniform on the compact slab and persist in a neighbourhood, including at the perturbed initial data for small enough amplitude.

To see the reduction explicitly, write $v=\partial_T\Psi$, $z_i=\partial_i\Psi$ for the scalar fields. Use $\partial_T z_i=\partial_i v$ in the velocity equation. Its spatial principal terms are $(P^{0i}+P^{i0})\partial_i v+P^{ij}\partial_i z_j$. Multiply the spatial compatibility equations by $-P^{ij}$. The resulting time matrix is block diagonal with blocks $P^{00},-P^{ij}$ and the spatial matrices are symmetric, since the velocity and gradient cross blocks are transposes. The equations for the field values introduce only lower order terms. The defining derivatives are preserved by compatibility. The metric wave block similarly admits a first-order symmetric reduction near this zero-shift background. There are no cross-block second derivatives.

## 4. Uniform control and the observable

The first-order state $S$ includes the metric, matter fields and their first derivatives, using periodic differences from the winding background. The piecewise polynomial profile is $C^2$ with bounded piecewise third derivative, hence belongs to $H^3$ on the three-torus. Take $s=3>3/2+1$. We use the local existence, energy and continuation results for first-order symmetric or symmetrizable hyperbolic systems in Michael Taylor, [Pseudodifferential Operators and Nonlinear PDE, sections 5.1–5.2](https://mtaylor.web.unc.edu/wp-content/uploads/sites/16915/2018/04/NLIN.pdf#page=107). The following is the application to this family.

* In a small $H^3$ neighbourhood of the smooth background $S_0$, positivity is uniform and the $C^1$ norms are bounded by Sobolev embedding. The difference $D=S_\varepsilon-S_0$ obeys a symmetric energy estimate $\partial_T E_3(D)\le K E_3(D)$, with $E_3$ comparable to the squared $H^3$ norm. To obtain this estimate keep the perturbed coefficients on the left. The coefficient differences on the right multiply derivatives of the smooth background and are $`O(\|D\|_{H^3})`$. The commutators are controlled by the bounded $H^3$ norms and $C^1$ bounds. Initial difference $O(\varepsilon)$ and a first-exit argument then keep the solution in the neighbourhood through 3.27 for sufficiently small $|\varepsilon|$. The uniform gap to the switch at $\log4$ persists.
* Write $S_1$ for the linearized solution with the velocity profile $P$ in $X$ and zero other initial variations. Its metric variation vanishes because the first-order change of stress is zero. Indeed the original $X$ is constant and $C$ vanishes at the background. The linearized matter term from the squared form acts only on $X$, so the $X$ component is exactly the unit-amplitude wave of Across.
* For $D-\varepsilon S_1$ use the background linearized operator. After solving for time derivatives, the remainder source is $O(\varepsilon^2)$ in $H^2$. It consists of smooth quadratic Taylor remainders and products of a coefficient difference with a first derivative of $D$. The preceding $H^3$ estimate and the algebra property of $H^2$ in three spatial dimensions give this bound. The initial remainder has the same order. The linear energy estimate gives $`\sup_T\|D-\varepsilon S_1\|_{H^2}=O(\varepsilon^2)`$. Constants can be chosen uniformly in $\eta$ on the stated compact range.

Evaluate $X$ along a geodesic starting at the indicated initial receiver position with unit normal velocity. The background line is comoving. The first-order state includes metric derivatives, so $H^2$ embedding bounds the change in the connection in supremum norm by $O(\varepsilon^2)$. Comparison of the geodesic equations in proper time against the smooth background gives an $O(\varepsilon^2)$ displacement. The test times are strictly inside the slab. The normalized received value therefore satisfies
$$
\frac{X_\varepsilon(\text{receiver at }\tau)-\sigma}{\varepsilon}
     =u_1(\text{background receiver at }\tau)+O(\varepsilon)
$$
uniformly for the stated timing and placement ranges. The unit linear wave has bounded first derivatives, so moving the sampling point does not change the estimate.

Choose $`0<\varepsilon<\varepsilon_*`$ small enough for the normalized remainder to be below $1/120$. For $0\le\eta\le1$ the linear response is larger than $1/3$, while for $10\le\eta\le12$ it is zero. Even with normalized read error 0.15, the two results stay on opposite sides of $1/6$. The error allowance in original field units scales as $0.15\varepsilon$. An instrument with fixed absolute noise need not resolve arbitrarily small signals. The proof does not certify exact nonlinear silence, a nonlinear arrival gap, a numerical value of $`\varepsilon_*`$, or the existence of a working amplitude at a specified noise floor.

## Verification

Run **python -B check.py** with SymPy and compare with [the log](../../../../papers/observation-2026-12-24/Inside-R111/Nonlinear/results.txt). The script checks the principal matrices, initial identities and decision margin. The [Lean file](../../../../papers/observation-2026-12-24/Inside-R111/Bridge.lean) covers the launch identity, cone inequality and last threshold implication. The reduction, energy argument and geodesic comparison are written mathematics requiring independent review.
