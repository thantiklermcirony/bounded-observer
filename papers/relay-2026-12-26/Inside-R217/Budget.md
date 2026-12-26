# A common geometry from the cost of keeping two readings possible

**Daniel John Murray · The Bounded Observer · R217 · Analytical draft for review**

[Guide](README.md) · [Space-time estimate](Tube.md) · [Observation protocols](Channels.md) · [Counterexample](Binding.md)

A body might carry a bit by leaving almost all of it in one component. If some of the body becomes inaccessible, does its mere presence still count as an independent record? Here we ask for a fixed separation between two messages through **each** component separately. The result covers records that need last only for a finite interval.

## 1 · The assumptions

Take the $N$ fields of [Tube §1](Tube.md), with spatial dimension three, $N$ finite, positive definite kinetic matrices $G_j$, drifts $\alpha_j$ and nonempty common open velocity region $U$. The potential is smooth, has bounded Hessian, dominates a positive multiple of the summed squared amplitudes and has a Hermitian mass matrix at the common vacuum. There is no assumed relation among the cones. The fields have fixed calibration, a common lab time and a volume convention.

At each constant $b\in U$ allow a fresh pair of finite-energy solutions, one per value of a bit. Their time dependence is arbitrary. The two alternatives share a deadline $T>0$ and the same apparatus. The preparation may vary with $b$. The settings and the schedule cannot themselves disclose the bit.

- **Cost.** Each alternative satisfies $T F_b\le A$. Here $F_b=E-b\cdot P$ is the positive energy generating translation along the moving path. The product has units of action. One bound applies to the entire range of velocities. Finiteness of each experiment in isolation does not supply such a uniform cap.
- **Room.** In coordinates $\xi=X-bt$ the union of sampled positions in one trial lies in a set of volume at most $V_0$. We can allow a different set per component. A bound on diameter suffices. The room is a sampling region in unbounded space, with no reflecting walls.
- **Return path.** A sample of field $j$ must be reachable from the initial centre and able to report to the final centre using that field's own propagation cone. This restricts the region to its two-way diamond. We grant access to every value in that domain. A relay through another field can evade this rule.
- **Readout.** For each component require uniform positive separation of the two possible field histories over its allowed region $D_j$, measured by

```math
 \Delta_j^2=\int_{D_j}|\phi_j^+-\phi_j^-|^2\,d^3X\,dt .
```

For additive error with space-time $L^2$ norm at most $r$, a guaranteed distinction requires $\Delta_j>2r$, since at equality both histories can be reported as their midpoint. For two known templates, projection onto the normalized difference suffices above threshold. [Channels](Channels.md) treats adaptive Gaussian readouts too. This choice of readout and noise units matters. The receivers are supplied, and their existence as autonomous instruments is a separate question.

## 2 · The equivalence

**Theorem.** There are finite bounds $A,V_0$ and $d_0>0$ such that at every $b\in U$ the experiment above can achieve $\Delta_j\ge d_0$ for every field if and only if all the propagation ellipsoids coincide.

**Why a difference eventually hides a reading.** If the ellipsoids differ, choose $b_0\in U$. Along some ray from $b_0$ the first and last intersections with the individual boundaries have different distances. Otherwise the radial functions determine identical open sets. At the first boundary $`b_*`$ at least one field $s$ reaches its front while another $f$ is strictly interior. Approach along this ray and set $a=1-(b-\alpha_s)^TG_s^{-1}(b-\alpha_s)$.

For a short trial the reachable cross section in the first field shrinks. For a long trial the budget per unit time goes down. The second field then disperses out of a bounded room in the sense of [Tube §§2–4](Tube.md). Combined, for all choices of duration at that velocity,

```math
 \boxed{\min(\Delta_s^2,\Delta_f^2)\le C A(1+A)\,a^{1/(20N+3)}.} \tag{1}
```

The constant depends on the law, the boundary neighbourhood and the room bound. It is independent of duration, velocity within the neighbourhood, initial shape and bit. Since the right side tends to zero, the required uniform separation fails even with a velocity-dependent choice of the best possible duration.

Equivalently, maintaining $\Delta_j\ge d_0$ with a fixed room requires $A(1+A)\ge d_0^2 a^{-1/(20N+3)}/C$. This is a sufficient exponent for divergence and can be weak at practical speeds. It is distinct from the inverse cube charge law for the restricted R216 states.

## 3 · A construction if the cones coincide

For ellipsoids with interior, coincidence fixes the common centre $\alpha$ and matrix $G$ by central symmetry and normalization. Write $Y=G^{-1/2}(X-\alpha t)$, $v=G^{-1/2}(b-\alpha)$, $h=\sqrt{1-|v|^2}$ and $J=\sqrt{\det G}$. Put $z=Y-vt$. In the $Y$ chart every equation has principal part $\partial_t^2-\Delta$. For each chosen velocity use

$$
 r=z_\perp+z_\parallel/h,\qquad s=ht-v\cdot r ,
$$

where the split is relative to $v$, with identity at zero. These transformations follow by completing the square. They preserve $dt^2-|dY|^2$ and the time orientation. The chain rule gives the same equations on $(s,r)$ because the interaction uses only field values. This step occurs **after** assuming coincident principal forms for the sufficiency direction. It is not used in the exclusion.

Take two compact smooth preparations in this rest chart which differ in every field on a small ball at $s=0$. For example use a real positive bump in every component and its negative, with zero velocities. By continuity their histories differ on a small cylinder. If a common absolute phase is unavailable, one may instead use initial data identical in every field with nonzero real values there and opposite imaginary velocities. The two histories then have distinct time increments in every component by their first derivatives. They cannot agree on the cylinder up to independent constant phase rotations. Compactness of the finite product of phase circles gives a positive minimum distance even after optimizing the phase origins. One may use the ordinary fixed-template version for the theorem.

Choose $T_0$ so the cylinder lies in $`|s|+|r|<T_0`$. The rest endpoints $s=\pm T_0,r=0$ correspond to moving central events $t=\pm T_0/h,z=0$. Shift the time origin as needed. The observed cylinder is contained in each component's diamond. Its union of positions in $\xi=G^{1/2}z$ has bounded volume independent of velocity. In fact the contraction along $v$ only reduces the required footprint. The space-time Jacobian is $`d^3X\,dt=J\,d^3r\,ds`$, so the squared distances on the cylinder are the same at every velocity.

For completeness the energy transforms as

$$
 F_b=hJ E_{\rm rest},\qquad T F_b=2T_0 J E_{\rm rest}.
$$

Indeed at fixed $z$, $`\partial_t\psi=h\,\partial_s\phi`$. The gradient coefficients in $z$ are $h^2$ parallel to $v$ and one transversely. With $`d^3\xi=hJ\,d^3r`$ the resulting integrand after division by $hJ$ is the rest energy density $e$ minus $\sum_j\partial_s\phi_j\cdot(v\cdot\nabla_r\phi_j)$ on $s=ht-v\cdot r$. This is exactly the flux of the conserved current with time component $e$ and spatial component $-\sum_j\partial_s\phi_j\cdot\nabla_r\phi_j$ through that slice. Its integral equals the energy on $s=0$. Compact initial support and finite propagation justify integration between the slices. At each fixed $|v|<1$ the support between them is spatially bounded by $|r|\le R+|ht|+|v||r|$ for some initial support radius $R$. One can integrate on either side of an intersection of slices separately. This proves sufficiency with a fixed finite budget.

The demonstration requires neither a stable soliton nor an infinitely-lived template. It uses prepared solutions and a finite patch. The signals can exist before the readout begins. The theorem does not claim that the two alternatives were autonomously written at the first event.

## 4 · Where the conclusion fails

**A faster return path.** Take two untilted wave speeds one and two, so $|b|<1$. If both samples may use the faster cone in both directions, a fixed small cylinder around the midpoint fits the faster diamond at every such velocity. For centred lab times $|t|\le T/8$ and $|X-bt|\le T/8$, each trip has time at least $3T/8$, and its average velocity differs from $b$ by at most $1/3$. Choose compact initial alternatives at the midpoint which differ in each field on a ball about the origin. For sufficiently small fixed $T$ the entire cylinder has positive separation by continuity, uniformly in $b$. Its volume and $T(E-b\cdot P)$ are bounded. Reading only the stronger component works for the same reason. This is a grant of a faster readout path, without constructing electronics able to perform the conversion.

**Finite velocity range.** On a compact subset of $U$ all fields have a uniform interior margin. The same midpoint construction, reducing the spatial radius by a fixed factor if necessary, supplies a counterexample to inferring common geometry from such a range. No finite list of successful finite tests by itself establishes the universal budget premise.

**What the theorem leaves open.** A real device may have access to several communication paths, time-dependent amplification, highly selective coupling to derivatives, external power or a growing volume. Bounded observation alone does not exclude any of these. The physical issue is whether some independent reason forces separate return paths or another sufficient restriction for the exclusion, such as keeping the moving energy within a fixed multiple of the unbound cost at bounded charge. The latter replaces the return restriction on the negative side of [Tube §4](Tube.md). Neither reason has been derived for nature.
