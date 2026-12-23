# From a remote pulse to a quantum record at fixed action

**R59 · A linear two-field writer on a classical solution**  
[Guide](README.md) · [Readout theorem](Volume.md) · [Arithmetic and simulation](Signal/README.md) · [Results](Signal/results.txt)

A sign starts away from a station, in a wave whose mean integrated momentum vanishes. There is no difference in the initial memory. A local interaction transfers the sign to two equal and opposite mean momenta. The operator increments cancel exactly. The sum has initial variance $5\eta/4$ in §4 and need not be zero in an individual realization. The calculation below starts with specified quantum states before writing. It provides the outgoing probability distributions needed by the readout theorem, with a finite nonzero commutator scale, in one continuum experiment.

We change the writer. The [earlier nonlinear device](../R58/Quantum.md) has a dynamical marker and clock on a quantum mesh. Here the signal and memory are linear quantum fields in three space dimensions. The clock, marker and gravity are **classical backgrounds**. They solve their source equations without the test fields. No claim of a self-consistent quantum source for the metric is made.

## 1. Two backgrounds with one set of initial gravitational readings

Use unit periods in $x,y,z$, $8\pi G=1$, area time $t\ge1$, and the exact metric
$$
 ds^2=a(t)^2(-dt^2+dx^2)+t(dy^2+dz^2),\qquad a=e^A,\quad A(1)=0.
$$
The common sources are a clock $C=\log t$ and a material mark $r=R(t)(\cos kx,\sin kx)$, with $k=2\pi$. Add a spectator $Z$ with values on a flat unit two-torus. The two preparations are
$$
 Z_0=(D(t)\sin kx,1/k-D(t)\cos kx),\qquad Z_1=(x,0)\pmod1.
$$
For $u=R,D$ solve $u''+u'/t+k^2u=0$ with $u(s)=1/k,u'(s)=0$, at $s=1.15$ for $R$ and $s=1$ for $D$. All fields solve the free wave equation in the displayed geometry. Their fluxes vanish. Write

```math
 J_u(t)=\tfrac12\int_1^t s(u'^2+k^2u^2)\,ds,\qquad
 A_i(t)=\tfrac14\log t+J_R(t)+
 \begin{cases}J_D(t)&i=0,\\(t^2-1)/4&i=1.\end{cases}
```

These satisfy both [local Einstein constraints](../R58/Gravity/README.md). At launch the two $Z$ profiles give identical pointwise stress and the same first time derivative of the geometry. Their winding differs. This is a global difference in the state, not a change in the laws.

For each radial mode, $`v=\sqrt t\,u`$ has energy $E=v'^2+(k^2+1/(4t^2))v^2$ with $E'=-v^2/(2t^3)$. Thus $E$ tends to a strictly positive limit, with error $O(t^{-2})$. Also $`J'_u=E/2-vv'/(2t)`$. This gives $A_0=\alpha t+O(\log t)$, $\alpha>0$, and $A_1=t^2/4+O(t)$. Both have first and second derivatives bounded by a polynomial. The same geometry within each background serves both signal signs.

## 2. A gate shared by both backgrounds

Use a scalar signal $S$ and a memory $M$. Both are real. In addition to the canonical kinetic terms add a potential

```math
 \tfrac12\,\Lambda(S-M)^2,\qquad
 \Lambda=-e^{2C}(\partial C)^2\,\lambda,\qquad
 \lambda=100 f(e^C)\chi(\arg r/(2\pi)).
```

Here $(\partial C)^2$ is the spacetime contraction. Its use gives $\Lambda=\lambda/a^2$. The coupling is a chosen local scalar response to the background clock and mark. Take smooth plateaus between zero and one.

| Function | Equals one | Vanishes outside |
|---|---|---|
| $f$ | $[1.145,1.155]$ | $[1.14,1.16]$ |
| $\chi$ | $|x|\le0.01$ | $|x|\le0.02$ |

Distances in the last row are periodic. Multiply the marker response by a smooth radial cutoff zero near the origin and one at radii above $0.15$. On the time window $|R'|^2+k^2R^2$ is bounded by $(1.15/1.14)^2$ by the radial equation. Thus $|R''|\le(k+1/1.14)1.15/1.14$, so $R>0.158$ throughout and the mark gives exactly the stated $\chi(x)$. The factor is set to zero outside the clock support. The station spans the transverse directions while writing. The eventual reader need not do so.

With $\nabla_\perp=(\partial_y,\partial_z)$, define
$$
 \mathcal D=\partial_t^2+t^{-1}\partial_t-\partial_x^2-(a^2/t)\Delta_\perp .
$$
The hyperbolic equations are
$$
 \mathcal D S=-\lambda(S-M),\qquad
 \mathcal D M=+\lambda(S-M).
$$
The Hamiltonian in area time is the sum over fields of the integrals of $(\pi^2/t+t\phi_x^2+a^2|\nabla_\perp\phi|^2)/2$, plus $\int t\lambda(S-M)^2/2$. Here $\pi=t\phi_t$ and coordinate integrals have unit total volume. The quadratic form is nonnegative. There is no externally inserted source of either sign. The time dependence can do work. For $P_\phi=\int\pi_\phi$, $P_M'=\int t\lambda(S-M)=-P_S'$ exactly, including as a linear field identity. Both momenta are separately conserved from $T=1.16$.

## 3. Transferring a signal with no uniform momentum

Take two coherent preparations with mean fields and memory velocity zero at launch. Set the signal's mean velocity to $\sigma h(x)$ with $\sigma=\pm1$,
$$
 h(x)=h_0(x)-h_0(x-1/2).
$$
Use an even smooth $h_0$ with values in $[0,1]$, equal to one on $0.05\le |x|\le0.10$, supported on $0.04\le|x|\le0.11$. The mean integrated signal velocity vanishes in both cases. All initial local states in the station's blank neighborhood coincide. The changes in stress expectation from the common centered state agree pointwise because the classical mean enters quadratically. This concerns differences under coherent translation. Absolute vacuum stress is not assigned here.

Write $`Y=\sqrt t\,\sigma\langle S-M\rangle`$. It is transverse-constant and satisfies
$$
 Y_{tt}-Y_{xx}=-(1/(4t^2)+2\lambda)Y,\qquad Y(1)=0,\quad Y_t(1)=h.
$$
The massless solution is $Y_0(t,x)=\tfrac12\int_{x-(t-1)}^{x+(t-1)}h(s)ds$. Throughout the gate its interval includes both inner lobes and misses the shifted packet, hence $Y_0\ge0.05$. Globally $|Y_0|\le0.16$ through $T$. The periodic wave integral has operator bound
$$
 L=\tfrac18(0.16)^2+100(0.02)^2=0.0432
$$
for the source above on this slab, using its clock support. Thus $`\|Y-Y_0\|_\infty\le0.16L/(1-L)<0.0073`$. Every contribution to the weighted gate integral has the correct sign. On the inner plateau this yields

```math
 \sigma\langle P_M(T)\rangle
   =\int_1^T\!\int \sqrt t\,\lambda Y\,dx\,dt
   \ \ge\ 0.01\cdot0.02\cdot100\cdot0.0427
   =0.000854.
```

This bound covers every cutoff with the stated plateaus. The same $P_M$ law will hold on both geometries for the quantum preparation below, since the equation and the initial state on the transverse-constant sector coincide. With the coupling removed, both signs give the same memory state. The [readout theorem](Volume.md) also shows that the **signal itself** with no gate loses its late local contrast in both backgrounds. Its two initial uniform momentum laws agree.

## 4. An outgoing quantum law with a specified error

Use the initial representation of [Volume §2](Volume.md). For each field let $`y=\sqrt t\,\phi`$ and at $t=1$ take independent centered Gaussian canonical pairs $`(\sqrt\omega\, y,y'/\sqrt\omega)`$ with variance $\eta/2$ per real quadrature. Use $\omega=1$ for the uniform pair and $\omega=2\pi|\mathbf n|$ otherwise in real orthonormal spatial modes. Shift the means as above. These smooth displacements cost finite excitation energy relative to this state. In our units the mean-field increment in the initial Hamiltonian is $\tfrac12\int h^2\le0.14$ and is independent of sign. This choice specifies covariances for smeared observables, without asserting a preferred vacuum, the Hadamard property or a finite renormalized stress. An [alternative Hadamard preparation](Regular.md) gives the same error bounds.

Only longitudinal modes can enter $P_M(T)$ since $\lambda$ has no transverse dependence. To bound its variance, bound this real linear functional on initial data of unit norm in the scaled quadratures. Then $Y=\sqrt t(S-M)$ for those data has initial position $L^2$ norm and velocity norm with inverse frequencies each at most $\sqrt2$. The free solution has norm at most $2\sqrt2$ through $T$ by the cosine and sine propagators, with the uniform velocity multiplier at most $0.16$. For the potential term the $L^2$ operator norm of the free velocity propagator is at most $t-s$. Consequently

```math
 \sup_{1\le t\le T}\|Y(t)\|_2\le 2\sqrt2/(1-L).
```

The norm of $`P_M(1)=\overline{y'_M}(1)-\overline{y_M}(1)/2`$ is $\sqrt{5/4}$. Apply Cauchy–Schwarz to the area of the gate each time, using $`\|\chi\|_2\le0.2`$. The norm of $P_M(T)$ is at most

```math
 C_*=\sqrt{5/4}+\sqrt{1.16}\,100\cdot0.02\cdot0.2\cdot2\sqrt2/(1-L)<2.40.
```

The incoming Gaussian law therefore gives outgoing laws $\mathcal N(\pm m,s^2)$ with $m\ge0.000854$ and $s^2\le(2.4)^2\eta/2$. The variance is positive since the transformation is invertible. These are the laws of a linear observable in the initial representation. No classical noise model is added.

Take the **fixed** scale $\eta=10^{-8}$. The separation in standard deviations from the midpoint exceeds five. Equal priors and threshold zero would yield error below $3\times10^{-7}$ if one could measure the global momentum. [Volume](Volume.md) proves the same limiting optimum **within a fixed proper box** on the contractible background. It also proves that every such read of the outgoing memory approaches 50% success in the wound background with these very same outgoing momentum distributions.

One does not need a discontinuous threshold to see the difference. Rotate a two-state pointer by an angle rising linearly from zero to $\pi/2$ between values $-10^{-4}$ and $+10^{-4}$ of the laboratory average divided by $\log(t/T)$, constant outside. Measure its second basis probability. On the contractible background its limiting error is below $6\times10^{-6}$ by the tail at $(0.000854-0.0001)/(2.4\sqrt{\eta/2})$. The [cost analysis](Cost/README.md) specifies the energy and implementation assumptions for this local operation.

This is a limit for a single late observation. The numerical percentages are guarantees within the specified model at that scale. No conversion to calendar time or claim of practical accessibility follows. The switch requires a prepared classical marker and clock. The interaction and units are chosen inputs. A fully dynamical treatment of the quantum fields' gravitational and material sources, including the observer, remains open.
