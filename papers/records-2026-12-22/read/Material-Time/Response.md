[All studies](../../ORDER.md) · [Original source](../../collection/Material-Time/Response.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Remove the spatial cutoff at the order the clock detects

[Guide](README.md) · [Classical reduction](Reduction.md) · [Quantum calculation](Quantization.md) · [Noise](Noise.md)

The earlier calculation kept just the sourced piece of the clock. The task here is to obtain its coefficient and the incoming fluctuations from one reduced Hamiltonian. Two derivatives of the classical flow suffice in the stated scaling. This makes it possible to prove convergence without assuming that a nonlinear discretization of gravity is stable at every amplitude.

## 1. Which limits are being taken?

Fix a mass design from [Turning](../Clock-Tail/Turning.md), the balanced background $H>0$ sufficiently small, and the material gauge $`S=\sqrt2\,s,\ R=y`$ on a cubic torus of period 48. The rods wind once. The initial spatial metric is flat and the initial extrinsic curvature is $H$ times that metric in the positive expansion convention. Use the [solved constraints](Reduction.md), with $T=0$, $P_T=1$ and zero probes. The initial signal position is the constant $a$, with zero momentum. The potential and its first derivatives vanish on these initial data. The switch is flat there, while the probe mass remains in the Hessian. The signal costs no initial gradient or kinetic energy on this compact geometry. The same initial metric and momenta solve the constraints throughout this family. The local spacetime domain of interest fits before a return around the torus.

Let $z$ comprise the reduced canonical pairs. On a regular chart around the homogeneous orbit $`z_*(s)`$, $0\le s\le8$, denote the reduced generator by $\mathcal H$. Write $P_N$ for real spatial Fourier projection component by component, $`|n|_\infty\le N`$, using orthonormal coefficients. The finite regulator is the exact restriction $`\mathcal H|_{\mathrm{ran}\,P_N}`$ with the original spatial integrals, so its Hamiltonian vector field is $P_N X_{\mathcal H}(z_N)$. The projection is applied after varying. No pointwise multiplication on a coarse grid is implied. At fixed $N$ use a smooth real compact extension equal to this Hamiltonian near the background orbit, supported in the regular chart. A common cutoff can be taken invariant under simultaneous signal and probe inversion. The quantum proof will depend only on the first few derivatives on that orbit.

The order is as follows.

1. At fixed $H,N$ let the signal amplitude scale $x$ and the normalized commutator scale $\eta$ shrink together as in [Quantization](Quantization.md). The signal coordinate $a$ has width of order $x$.
2. Take $N\to\infty$ at fixed $H$ in the coefficients and probabilities left by step 1.
3. Take $H\downarrow0$ in the normalized result.

An approximation of any prescribed accuracy follows by choosing small positive $H$, then sufficiently large $N$, then sufficiently small $x$ with the specified $\eta$. No uniform claim for every other path to these limits is made.

## 2. Why the two derivatives converge

Write $\Phi_s$ for the classical flow, and $e$ for the unit initial constant signal displacement. On the homogeneous solution $`z_*`$, the switches are smooth nonconstant functions of $s,y$ even though the signal and probes are zero. Thus the linearized equations split into two independent blocks.

* The signal and probes satisfy the linear system
$$
 U''-A^4\Delta U + A^6 A_{\rm mat}(s,y) U=0
$$
in the background $`g_*=-A^6 ds^2+A^2dy^2`$. Here $A$ is the scale factor and $A_{\rm mat}$ the symmetric positive-square potential matrix. Their momenta equal the time derivatives on the background. The finite equations have $P_N$ on the product with the matrix. Smooth solutions from the unit launch converge with all fixed derivatives on the slab. To see this, subtract the projected continuum solution. At every fixed Sobolev order the wave energy with an added position norm obeys a Grönwall estimate with multiplication by the smooth potential bounded independently of $N$. The projected error forcing is bounded by the omitted smooth Fourier tail. This gives faster than inverse polynomial convergence at any fixed order. The estimate applies starting anywhere on the slab for fixed smooth data or uniformly smooth families. We do not claim convergence in operator norm over arbitrary high-frequency inputs.
* The metric and $T$ block is translation invariant. The potential is quadratic in the vanishing multiplet, so its pure controller derivatives vanish there. This block commutes exactly with $P_N$. Its homogeneous propagation can lose a finite number of derivatives in the reduced variables. What matters is a bound polynomial in spatial frequency, uniform over the slab at fixed $H$.

Here is the polynomial bound. Start at any $s_0$ with one Fourier mode of arbitrary reduced perturbation. Restore $P_S,P_R$ by the linearized solved constraints. This costs at most two spatial derivatives and coefficients bounded for fixed $H$. The extrinsic curvature and scalar normal derivatives are then algebraic. Use a harmonic chart for linearized Einstein and the free scalars, with initial lapse and shift equal to the background values. Their initial time derivatives follow from the harmonic conditions and first spatial derivatives. The linearized constraints propagate by the linearized Bianchi identity. The harmonic system is a wave system with smooth time-dependent coefficients. Differentiating $|u'|^2+(1+A^4|\xi|^2)|u|^2$ for a mode cancels the second-order spatial term. The remaining first-order terms are bounded by a constant times that energy. Grönwall is uniform in the frequency.

Return to material gauge by the infinitesimal coordinate change prescribed by the four reference field perturbations. The background reference Jacobian is invertible. Taking the Lie derivative of the background metric and restoring its normal derivative uses at most two further derivatives of this change. Second time derivatives can be eliminated by the wave equations. At the initial slice the gauge functions vanish and the reconstructed induced data agree with the given reduced data. Equivalence of the smooth gauge evolution in [Reduction](Reduction.md) and uniqueness of the linear mode ODE identify this construction with the homogeneous reduced propagator. Thus for some finite $p$ it is bounded by $C_H(1+|\xi|)^p$ on the full metric and clock block.

At first order in $a$ only the signal block is excited. At order $a^2$ the metric and clock block is forced by

```math
 \tfrac12 D^2 X_{\mathcal H}(z_*)[u,u],\qquad u=D\Phi_s\,e .
```

Here $u$ is the first variation including the propagated probes. The expression involves a fixed finite number of spatial derivatives of smooth fields. At finite cutoff take its projection with $u$ replaced by $u_N$. Its difference from the continuum forcing is superpolynomially small in every fixed Sobolev norm by the first block estimate. Apply the polynomial propagator bound mode by mode to Duhamel's integral, spending $p$ derivatives. This proves convergence at this order including the metric response. No projection identity for a nonlinear product is required. The initial quadratic correction vanishes in the reduced variables.

## 3. What the second derivative gives

Let $h$ be a smooth nonnegative spatial weight supported in radius 0.1 of the central rod labels, of integral one. Use a smooth nonnegative time pulse $k$ with integral one, supported within $|s-7|<0.1$ and symmetric about seven. Let $Y_s=T-s$ in the material chart. Write

```math
 b_{N,H}(s)=\tfrac12 D^2\left[\int h(y)Y_s(\Phi^N_s(z),y)\,d^3y\right]_{z=z_*(0)}[e,e],
 \qquad d_{N,H}=\int k(s)b_{N,H}(s)\,ds .
```

The first derivative in direction $e$ vanishes. In the continuum the scalar equation gives

```math
 D_g(T-S/\sqrt2)=
 \psi\,\partial_T\mathbf g\cdot(\chi-m^{-2}\mathbf g\psi).
```

The background difference and its first signal variation vanish. Consequently **the order-$`a^2`$ metric correction drops out of this particular equation**, although it is present in the joint solution. The order-$`a^2`$ equation is the retarded background equation with the unit first-order waves on the right. Changes of the sampling event also multiply vanishing lower orders. This proves
$$
 d_{N,H}\longrightarrow d_H,\qquad
 d_H=\frac{H^3}{8\pi}\left[d_m(7)+O(H)\right],\qquad
 d_m(7)=I-8.5E_0 .
$$
The expansion uses [the interior kernel](../Local-Gravity/Linear.md) and [the energy calculation](../Clock-Tail/Turning.md). Taking $S/\sqrt2$ instead of $T$ as the inspection time does not change this coefficient. Both clocks coincide on the background. The sign bounds give a nonzero **signed** calibration $`d_*=H^3d_m(7)/(8\pi)`$ at fixed $H$.

For initial perturbations outside the signal and probe block, the first derivative of the same clock sample is the freely propagating difference with its initial data fixed by the constraints. Its time integral is the linear observable $L_{N,H}$ of [Noise](Noise.md). The combination of these two derivatives gives the detector law.
