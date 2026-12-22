[All studies](../../ORDER.md) · [Original source](../../collection/Local-Gravity/Linear.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Deriving the fluctuating clock response at first order

[Guide](README.md) · [Classical background](../Clock-Tail/Curvature.md) · [Frozen observable](Record.md) · [One-bit readout](Ramsey.md)

There is a route to the observable of [Record](Record.md) using the gravitational equations on a curved background. It requires a choice about which quantum object drives a perturbation. Here the input is a Wick quadratic as a *form*, including its off-diagonal matrix elements. The result concerns the sourced part of a linear response. Intrinsic clock fluctuations and reciprocal quantum dynamics are missing.

## 1. Inputs and order of the calculation

Use the homogeneous two-clock background with $T_0=\tau$, $S_0=\sqrt2\tau$, $\mathbf R_0=y$, $g_0=-A^6d\tau^2+A^2dy^2$, $H^2=8\pi G>0$. There is no background classical signal. Introduce a formal load parameter $\epsilon$ multiplying the field stress and its forces on the controllers. Use the linear quantum multiplet solving $(D_{g_0}+A_{\rm mat}(Z_0))U=0$, with $A_{\rm mat}$ the potential matrix in [Excess](Excess.md). The scale factor $A$ is separate. Evaluate both sources on this background because their variations would carry another power of $\epsilon$.

Here we postulate the coefficient equations

```math
\begin{aligned}
 \delta G-8\pi G\,\delta t[Z,S]&=8\pi G\,{:t[U]:}_*,\\
 D_0\delta Z^a+(\delta D) Z_0^a&=J_a=-\tfrac12{:U^\top A_{{\rm mat},a}U:}_*,\\
 D_0\delta S+(\delta D) S_0&=0 .
\end{aligned} \tag{1}
```

Wick ordering uses one transported quasifree reference including the two selected pairs, as in [Record](Record.md). This prescription differs from the absolute renormalized mean in [Order](Order.md). It is an ansatz for a response coefficient. No action for a nonlinear quantum spacetime or change in the canonical commutator with $\epsilon$ is inferred.

Test (1) between finite-particle vectors made from smooth wave packets with smooth Cauchy data, in the representation below. All the Wick bilinear matrix elements are smooth products of solutions. In particular the classical conservation calculation applies by polarization, giving $`\nabla^\mu{:t_{\mu\nu}:}_*=\sum_a J_a\nabla_\nu Z_0^a`$. The corresponding controller term cancels it in the linearized divergence including the variation of the connection. Taking expectations of (1) agrees with the first variation of the difference prescription with the same loading. Requiring all off-diagonal equations supplies more information than taking one expectation.

## 2. The constraints do not require a spherical state

Use a ball containing the relevant domain on the initial flat slice. Keep its spatial metric and the controller positions and normal velocities fixed to first order. In the positive expansion convention set
$$
 \delta K_{ij}=\tfrac13 k\delta_{ij}+
 \partial_i v_j+\partial_j v_i-\tfrac23\delta_{ij}\partial_l v_l .
$$
For each matrix element let $\rho,j_i$ denote the Wick stress components $t(N,N),t(N,\partial_i)$. The Hamiltonian constraint linearizes about $K_{ij}=H\delta_{ij}$ to $4H k=16\pi G\rho$. The momentum constraint requires

```math
 \Delta v_i+\tfrac13\partial_i\mathrm{div}\,v
 =8\pi G j_i+\tfrac23\partial_i k.
```

Extend the smooth right side with a cutoff on a larger ball. The negative Fourier symbol has transverse eigenvalue $|\xi|^2$ and longitudinal eigenvalue $4|\xi|^2/3$. Its inverse is locally integrable at zero in three dimensions. This yields a smooth linear solution on the ball. The exterior choice can affect metric data, and we make no uniqueness assertion for that choice. All statements are about matrix elements. No unsmeared stress restricted to an initial surface is asserted to be an operator on the vacuum.

Use initial harmonic gauge derivatives for lapse and shift. The smooth linearized reduced Einstein and controller system has a common wave principal part and smooth sources, so solves on the finite domain by linear wave evolution. The linearized divergence identity and initial constraints propagate the gauge constraints. One thereby gets sesquilinear forms for the perturbations. The argument does not bound the variance of the metric components themselves.

## 3. The clock subtraction removes a term exactly

Since $T_0-S_0/\sqrt2$ vanishes identically, (1) implies

```math
 \boxed{D_0\delta Y=J_T,\quad
 \delta Y=\delta T-\delta S/\sqrt2,\quad
 (\delta Y,N\delta Y)|_{\tau=0}=(0,0).} \tag{2}
```

The entire $(\delta D)$ term cancels. Changing the material event used to evaluate the difference also contributes zero because the background difference is identically zero. This removes dependence of this coefficient on the free choice of initial metric correction in section 2. It also makes it invariant under linearized coordinate changes. The curved **background** still matters. Flat propagation has no such late interior response in three spatial dimensions.

For a smooth normalized material weight $w(s,z)$ supported at $`6.9<s<7.1`$, $|z|<0.1$, symmetric about seven, solve (2) retardedly. Every pair of inspection and switch events is strictly timelike for small positive $H$. In the background volume measure let $K_H$ denote the retarded kernel averaged over the inspection weight in label measure. Then the response is

```math
 \delta Y[w]=\int K_H(p)J_T(p)\,dV_0(p),\qquad
 K_H(\tau,y)=\frac{H^3}{8\pi}(7+\tau)+O(H^4)
```

on the switch support. The [first interior insertion](../Clock-Tail/Curvature.md) gives this weight because $A''/A=2H^3\sigma+O(H^4)$ in conformal time. The direct cone misses the source. For fixed $H$ the averaged kernel is smooth there by the advanced equation with smooth output test. The expansion also holds after spatial averaging at each inspection time separately with seven replaced by that time. For this last statement the kernel is smooth off the characteristic cone by propagation of singularities on the conformally flat patch. Only its values strictly inside that cone are used.

## 4. Exact normalization at fixed expansion

To construct a curved Hadamard reference, interpolate the homogeneous metric smoothly to a static flat past before the initial slice, with switches off there. Propagate an ordinary vacuum from that past and perform the smooth canonical splittings on the initial slice. The extension serves only to choose a state. In conformal time the rescaled field $AU$ has flat wave principal part and potential $A^2 A_{\rm mat}-A''/A$. The latter is smooth and bounded on the finite slab. This gives the same local one-particle bounds as [Record, section 2](Record.md) by Duhamel and finite speed. One may cut the potential off beyond the domain of dependence for that estimate. The pair-creation estimate uses the same oriented Hadamard product. These facts make the particular smeared clock response an essentially self-adjoint Wick quadratic, a stronger conclusion than for general metric matrix elements in section 2.

Let $d_H$ be the exact retarded response of (2) with the curved unit signal wave substituted into the classical quadratic. That wave depends smoothly on $H$ on the slab. The kernel estimate and [Turning](../Clock-Tail/Turning.md) give

```math
 d_H=\frac{H^3}{8\pi}\{d_m(7)+O(H)\}\ne0
```

for either design at sufficiently small fixed $H>0$. The far conjugate solution still vanishes on the whole switch. Decomposition of $U$ into the selected signal and the independent complementary fields now gives

```math
 \frac{\delta Y[w]}{x^2d_H}
 = Q^2-\tfrac12+\sqrt\nu\,Q L_H+\nu B_H,\qquad \nu=\eta/x^2 .
```

Here $L_H,B_H$ include the exact division by $d_H$. They are centred linear and quadratic complementary smears independent of $\nu$ in this representation. The variance identity of [Record](Record.md) holds with these normalized coefficients. In particular the excess variance of the equal endpoint mixture over the middle preparation is **exactly $3/2$** for this normalized linear coefficient at each fixed admissible $H,\nu$. The spectral laws converge to that of $Q^2-1/2$ as $\nu\downarrow0$ by the common-core argument there.

This conclusion does not require taking a flat limit before the measurement or inserting a remote quadrature as classical data. It does require normal ordering, a sourced perturbation with zero clock-difference data, the chosen mode preparations and calibration by a small response. Physical readings include the factor $\epsilon x^2d_H$. Extrapolating this result to unit load or resolving it in the presence of intrinsic quantum noise needs additional estimates. [Ramsey](Ramsey.md) tests a time-dependent readout of this coefficient. [Causality](Causality.md) explains why the sourced part alone cannot automatically be treated as a complete local field.
