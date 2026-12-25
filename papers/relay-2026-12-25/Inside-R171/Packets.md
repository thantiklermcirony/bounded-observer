# Testing the exchange with no net momentum and no open ends

**R171 · A spatial alternative to a homogeneous test** · [Guide](README.md) · [Exchange theorem](Exchange.md) · [Controller](Rotor.md)

Could a laboratory close the momentum account by using signals of its own? This version uses two compact disturbances in the same apparatus. Their total momentum vanishes. The momentum density is almost never zero everywhere inside. Only **integrated energy** is compared. The proof does not replace that comparison with assumed pointwise equality.

## 1. Inputs

Use the calibrated frozen scalar and source-free Abelian gauge model of [Exchange](Exchange.md) on a flat patch with constant coefficients. Fix a smooth spatially rotation-equivariant involution $T$ of the three copies acting on the local loads $Z$. It fixes the vacuum and mixes copies as $M\otimes I$ to first order. Assume it preserves momentum and maps compatible compact profiles to compatible profiles, in both directions. Require that it acts affinely on active slices and leaves passive outputs fixed there. The canonical response test or the modulation test in §4 of Exchange is sufficient. A raw linear reflection satisfies these kinematic conditions automatically.

Write $`g(Z)=\sum H((TZ)_a)-\sum H(Z_a)`$. Use smooth compact scalar momenta, gradients of compact functions, and curls of compact vector potentials as the input loads. Assume the transfer can be performed repeatedly with bounded positive energy contribution as in the first theorem, here for every sufficiently small such preparation with **zero integrated total momentum**. The domain must include the reverse test. The needed interior loads and compact cutoffs must fit inside the permitted range.

Take any one localized preparation. In a disjoint region add a properly rotated copy, using a half turn about an axis perpendicular to its integrated momentum. The momenta cancel. Rotation symmetry makes both integrated changes equal. The gate preserves zero total momentum and can be applied back. The bounded energy argument in both directions gives

```math
 \int g(Z(x))\,d^3x=0
```

for the original packet. The same construction can be carried out separately for each disturbed preparation. If a spatial reference, additional charge or boundary cost obstructs these steps, this version needs its own correction.

## 2. From integrated readings to the wave law

Any small constant tuple $Z_0$ occurs on a smaller ball inside a compact preparation. Multiply each scalar momentum and linear scalar potential by a smooth cutoff equal to one there. For constant vector $V$ take the curl of a cutoff times $(V\times x)/2$. Keep the ball and cutoffs fixed while reducing the overall amplitude as needed.

Inside that ball take a smooth cutoff $\chi$ and add a compatible variation with leading term $\chi(x)u\cos(m n\cdot x)$ for any active $u$. For a gradient with longitudinal amplitude $c$ use the potential $c\chi\sin(m n\cdot x)/m$. For a transverse vector amplitude $w$ use the curl of $-(n\times w)\chi\sin(m n\cdot x)/m$. The cutoff corrections are uniformly $O(1/m)$. The scalar momentum needs no derivative correction.

Differentiate the integral comparison twice in the perturbation amplitude at zero, before taking the large $m$ limit. The integrand on the support uses the constant Hessian of $g$ at $Z_0$. Averaging the cosine squared gives

```math
 0=\tfrac12\int\chi^2\,d^3x\ D^2g(Z_0)[u,u].
```

Thus the active Hessian vanishes by polarization. A null integral alone would not imply that $g$ vanishes as a function. Vanishing of the restricted Hessian is enough.

Write $B$ for the affine transfer's active matrix, and $P_a$ and $\widetilde P_a$ for individual input and output active Hessians. We have

$$
 \mathrm{diag}(P_a)=B^T\mathrm{diag}(\widetilde P_a) B .
$$

Multiply by the inverse matrices to isolate the output side. Compare two backgrounds differing only in the active entries of copy $r$. Passive data and $B$ stay fixed. Take an off-diagonal output block $i,j$. The result is

```math
 0=(B^{-1}_{ri})^T [P_r(x)-P_r(y)] B^{-1}_{rj},
```

where the subscripts denote blocks **of the inverse**. Near zero both blocks are invertible since $M^{-1}=M$ has no zero entries. Hence the Hessian is independent of the active load. The same differentiations of flux as in [Exchange](Exchange.md) give $A^2=I$. This is a written proof using compatibility rather than the homogeneous maximum principle.

## 3. Which version of the gate is worth testing?

For the raw linear $M$ there is a stronger conclusion. The integrated change vanishes for every compact preparation. Scalar momenta can be varied freely in its interior, so $g_q=0$ at every local tuple. The classified energy of [Form](Form.md) has $H_q=q+RkV+\tfrac12Rk\Omega+b(k)$ in normalized coordinates. Apply $g_q=0$ to the first input of $(x,0,0)$. Terms homogeneous of degree two and three in $H_q$ are multiplied by $\sum a_i^3-1=-4/9$ and $\sum a_i^4-1=-16/27$ respectively, where $a_i=M_{i1}$. Varying the amplitude separates the two. Thus $R=0$ and $b=0$. Even if the integrated comparison misses local divergences, a raw reflection in these coordinates selects the normalized quadratic. A dressed reflection can preserve the larger family.

## 4. What would allow a fixed background approximation?

For scalar configurations write $\phi=\phi_0+\epsilon u(x/\epsilon)$ on a packet of size $O(\epsilon)$ with fixed compact profiles. Momenta, gradients and gauge field amplitudes remain of order one while displacements in field value are $O(\epsilon)$. After subtracting the common vacuum and dividing by packet volume, continuous coefficients converge uniformly on the bounded loads to their frozen values. In a quartic potential about zero the extra potential density is of order $\epsilon^4$. The derivative energy density can stay finite.

The ideal comparison follows in this limit only if the device actually approaches the proposed pointwise map on these tests, all uncounted work per packet is $o(\epsilon^3)$, and the amortized reserve per use is comparably small. For fixed reserve $B$ one needs $B/(m_{\rm uses}\epsilon^3)\to0$ in fixed reference units. A fixed loss per packet or a fixed spatial cutoff defeats that extrapolation. The two limits are separate. One can first freeze coefficients for each smooth packet, then vary the internal modulation frequency. Exact gravitational constraints, higher derivatives and quantum granularity can obstruct either limit. No microscopic implementation of this continuum experiment is assumed to have been observed.
