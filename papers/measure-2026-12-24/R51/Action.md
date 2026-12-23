# A material record that gravitates

**R51 · A classical action and a finite-time solution**  
[Guide](README.md) · [Three fields](Beams.md) · [Two writes](Writes.md) · [Continuous alternative](Stream/README.md) · [Recovery from expansion](Inverse.md)

The task is to write two signs into matter, track the energy that makes the record possible, and solve the gravitational equation with that energy included. A passive pointer can report the field without extracting any energy in its classical solution. Here the record is carried by waves on physical internal degrees of freedom. Their energy contributes to gravity like rest mass in the solution. There is an explicit price for changing the propagation law and an explicit limit to the time interval covered.

## 1. Postulates

Use general relativity in four dimensions, signature $(-+++)$, $c=\hbar=1$, constants $K_g,H_0>0$, and cosmological constant $3H_0^2$. Distinguish $K_g$ from the positive string coefficients $K_j$. Our example has three independent Maxwell fields, a compressible material with a clock and classical internal lines at each material element. The lines are continuous, of finite internal length. A line is a one-dimensional collection of local degrees of freedom attached to one element. It offers no connection to other elements.

Take a spatial torus with angular coordinates $x_i$ of period $2\pi$. The material labels $Y^i$ also have period $2\pi$. The current density, proper density, velocity and derivative along the flow are

```math
 J^\mu=\frac{N}{(2\pi)^3}[\mu\nu\rho\lambda]\,
 \partial_\nu Y^1\partial_\rho Y^2\partial_\lambda Y^3,\qquad
 n=\frac{\sqrt{-J^\mu J^\nu g_{\mu\nu}}}{\sqrt{-g}},\quad
 U^\mu=\frac{J^\mu}{n\sqrt{-g}},\quad D=U^\mu\partial_\mu .
```

The alternating symbol has $[0123]=1$. Work where the current is future timelike. The current is identically conserved and $D Y^i=0$. Choose any duals $\xi_i^\mu\partial_\mu Y^k=\delta_i^k$. They are unique up to multiples of $U$. The contraction $J^\mu F_{\mu\nu}\xi_i^\nu$ is therefore independent of this ambiguity and metric-independent at fixed labels and field. In particular its variation does not generate an extra metric stress.

Let $z=n/(K_gH_0)$. Use a dimensionless proper clock $\sigma$ and its momentum per particle $C$. Let $L(C)=C$ on $C\ge1$ and $L(C)=C+(1-C)^2$ below it. We only need a neighborhood of $C=6$. For internal coordinate $0\le y\le1/2$ and each field $a$, label direction $i$ and line $j$, use the scalar $q_{aji}$ and boundary variable $P_{aji}$. The $q$ coordinates are internal material coordinates. Their indices are labels, not spacetime vector indices. The density for the action is

```math
\begin{aligned}
{\cal L}={}&\sqrt{-g}\left[K_g({\cal R}-6H_0^2)
 -H_0 n(6+L(C))-6K_gH_0^2 z^2
 -\frac{Q(\sigma)}4\sum_a F^a_{\mu\nu}F_a^{\mu\nu}\right]+J^\mu C\partial_\mu\sigma\\
&+\frac{\sqrt{-g}\,n H_0}{2N}
 \sum_{aji}\int_0^{1/2} K_j(\sigma-y)
 \left[(Dq_{aji}/H_0)^2-(\partial_y q_{aji})^2\right]dy\\
&+\frac{J^\mu}{N}\sum_{aji}P_{aji}
 \left[(2\pi)^{3/2}F^a_{\mu\nu}\xi_i^\nu-\partial_\mu q_{aji}(0)\right].
\end{aligned}
```

Here $F^a$ are closed two-forms, varied by exact changes in their fixed flux sectors. The coefficient $Q>0$ multiplies all three kinetic terms. The far end of each line is fixed at zero. We choose positive response functions of the local clock below. The pressure law, field content, label orientation and clock responses are inputs. No external force or background function of coordinate time is used in the action.

## 2. The internal line accounts for the current

Use the metric and labels
$$
 ds_{\rm geom}^2=-d\tau^2+(b/\omega_i)^2d\mathbf x^2,\qquad
 Y^i=x_i,\qquad N=K_gH_0(2\pi/\omega_i)^3,\qquad w=\omega_i/H_0.
$$
Thus $z=b^{-3}$. Varying $C$ gives $D\sigma=H_0 L'(C)$, so $\sigma=H_0\tau$ at $C=6$ with zero initial clock. Use conformal time $`ds=w\,d\sigma/b`$, $s(0)=0$ and $d\mu=d^3x/(2\pi)^3$. Set $E_i=(2\pi)^{3/2}F_{si}$ and $B_i=(2\pi)^{3/2}F_{kl}$ in cyclic order. The electric sign convention follows directly from the action. Before solving, the Maxwell density per $`ds\,d\mu`$ is $Q(|E|^2-|B|^2)/2$ per field. The boundary term per $`d\sigma\,d\mu`$ is $P\cdot[(w/b)E-q_\sigma(0)]$ per line.

Suppressing the field index, the line and boundary variations give
$$
 \partial_\sigma(K_j q_{j,\sigma})=\partial_y(K_j q_{j,y}),\qquad
 q_{j,\sigma}(\sigma,0)=\frac{w}{b(\sigma)}E,\qquad
 P_{j,\sigma}=-K_j(\sigma) q_{j,y}(\sigma,0).
$$
These follow from the full action at the stated configuration. The $y=0$ line boundary contributes $+K_j q_{j,y}$, the integrated boundary kinetic term $+P_{j,\sigma}$. In comoving coordinates the electromagnetic equations, including the constraint, are
$$
 \partial_s(QE+\sum_j P_j)=-Q\nabla\times B,\qquad B_s=\nabla\times E,\quad
 \nabla\cdot(QE+\sum_jP_j)=\nabla\cdot B=0 .
$$

Start all lines blank with $P_j=0$. Define

```math
 W(\sigma,x)=\frac{w}{b(\sigma)}E(s(\sigma),x),\qquad
 q_j(\sigma,x,y)=\int_0^{\max(0,\sigma-y)}W(v,x)\,dv .
```

For $0\le\sigma\le0.30$ no signal reaches the far end. The profile, including $K_j$, depends on $\sigma-y$ and solves the bulk equation. The launch of a nonzero field into a blank string has a characteristic front with a jump in the first derivatives. It is an exact finite-energy weak solution there. Continuity of $q$ and equality $q_\sigma=-q_y$ on either side cancel the front terms in the distributional equation. No front delta is needed in the energy.

Thus

```math
 \partial_s P_j=K_j(\sigma)E,\qquad
 P_j=\int_0^{1/2}K_j(\sigma-y)q_{j,\sigma}\,dy,\quad
 {\cal H}_j=\frac12\int_0^{1/2}K_j(\sigma-y)(|q_{j,\sigma}|^2+|q_{j,y}|^2)dy
 =\int_0^\sigma K_j(v)|W(v)|^2dv .
```

The middle identity follows by integration of the bulk equation and the blank initial condition. The measured $P_j$ is actual stored canonical momentum. The terminal current is its change. The line energy $\mathcal H_j$ is in units of $H_0$ per normalized comoving volume. On this outgoing solution $`\partial_\sigma{\cal H}_j=W\cdot\partial_\sigma P_j`$. The modulation contributes no work because the line Lagrangian vanishes pointwise.

## 3. What the metric sees

Vary the metric holding the label current fixed. The factor $`\sqrt{-g}\,n`$ varies as the proper time of a particle path and $D$ varies inversely. The resulting line stress is

```math
 T_{\rm lines}^{\mu\nu}=\frac{nH_0}{N}\sum_{aj}{\cal H}_{aj}\,U^\mu U^\nu .
```

The sum includes the three components of each vector line through the norm. There is no spatial pressure from a line. Energy propagates in its internal coordinate and stays on the material worldline. The material excluding lines has
$$
 \rho_{\rm mat}=H_0n(6+L(C))+6K_gH_0^2 z^2,\qquad
 p_{\rm mat}=6K_gH_0^2 z^2.
$$

The Maxwell stress is the usual one multiplied by $Q$. In [the chosen fields](Beams.md), $|E|=|B|=V$ and each $F_{\mu\nu}F^{\mu\nu}$ vanishes. Both the Maxwell and line sources in the $\sigma$ equation therefore vanish. Conservation of the label current implies $DC=0$, which verifies $C=6$. This conclusion need not hold for disturbed fields.

The matching law is
$$
 \boxed{\partial_s Q+\sum_j K_j(\sigma)=0.}
$$
Under this condition the first Maxwell equation reduces to the vacuum equation for $E$. Conversely, the same undistorted free profiles require this relation wherever the electric field is nonzero. The current remains nonzero and the line energy increases. The Gauss constraint is preserved because the electric profiles are transverse and $K_j$ is uniform in space.

Let $h=H/H_0$, $\lambda=w V^2/(2N)$ and $`u=\sum_{aj}{\cal H}_{aj}/(6N)`$. The Einstein constraint and energy equations on this solution reduce to

```math
 \begin{aligned}
 h^2&=(1+b^{-3})^2+\lambda Q b^{-4}+u b^{-3},&
 b_\sigma&=bh,\\
 u_\sigma&=-\lambda Q_\sigma/b,&
 (\lambda Q/b+u)_\sigma&=-\lambda Q b_\sigma/b^2 .
 \end{aligned}
```

Initially $b=1,Q=1,u=0$. The last equation is the first law in the comoving box. The only uncancelled term is radiation pressure work. Field loss, storage and expansion work are independently available in [the calculation](capture.py). Zero flux, homogeneous isotropic stress and total continuity give the remaining Einstein equations on the expanding branch.

There is a remaining check on the material labels. The action is invariant under spacetime diffeomorphisms with compact support. On the equations for the metric, fields, clocks, internal lines and their boundaries, its variation reduces to $`\int\sum_i {\cal E}_{Y^i} v^\mu\partial_\mu Y^i`$ for any compactly supported vector field $v$. Thus $`\sum_i {\cal E}_{Y^i}\partial_\mu Y^i=0`$. The three gradients are independent. This proves each remaining label equation. Fixing the magnetic flux sector is compatible with this variation because the Lie derivative of a closed two-form is exact. The outgoing front is treated with the matching traces described above. The string's scalar kinetic invariant vanishes on both sides. Its integrated stress is continuous at launch.

## 4. What is finite and what is assumed

The stored record, the integrated electromagnetic current and the energy term in the Einstein equation all belong to this same solution. We can change either sign while keeping the stored energy exactly fixed. On any time slot $J$, Cauchy–Schwarz implies

```math
 |\Delta P_j|^2\le
 \left(\int_J K_j(\sigma)\,d\sigma\right)
 \left(\int_J K_j(\sigma)|W|^2\,d\sigma\right).
```

This is a cost for this absorbing device. It is not a universal minimum thermodynamic cost of writing a bit.

This construction uses finite time, volume, stored energy and internal length. It has infinitely many classical degrees of freedom and identical devices distributed across space. The local observer reads one material element. The finite interval ends before any echo and while $Q$ stays positive. A permanently erasable or reusable observer, a realization with finitely many modes, a complete stability theorem, a microscopic quantum stress tensor and empirical validation remain separate tasks. See the [shear test](Shear/README.md) and [elastic extension](Stability.md) for a problem that appears away from the symmetric solution.
