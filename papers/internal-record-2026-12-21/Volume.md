# The volume available to a clock

[Apparatus](Mechanism.md) · [Earlier classical model](../clock-control-2026-12-20/TravellingSource.md) · [Calculations](volume.py)

Can the same internal record survive when there is no external time variable? Here the matter determines the expansion rate, and the expansion rate limits what the matter can finish. There is a sharp large-scale distinction between an apparatus that finishes in a finite expansion and an apparatus that never finishes even if the volume grows forever.

**Scope.** Take a compact spatially flat homogeneous universe with unit initial volume, $8\pi G=1$ and nonnegative constant vacuum density $\Lambda$. The graph is internal to the matter fields. Its sites are different dynamical variables in each homogeneous cell. They are **not** locations on the sky. Spatial propagation, gravitational waves and the emergence of dimension are outside this reduction.

**[D]** Derivation awaiting independent checking. The cosmological volume is written $V$ without an argument. The function $V(x)$ below is the effective apparatus potential defined in the companion paper.

## 1. The constraint

Write $\alpha=\log V$ for log volume. In lapse $N$ the gravitational kinetic Lagrangian is $-V\dot\alpha^2/(3N)$. Choose stiff matter with Hamiltonian $NH/V$, where $H$ is the entire apparatus Hamiltonian of [the companion paper](Mechanism.md), with no vacuum subtraction. Then the lapse constraint multiplied by $V$ reads
$$
 -3p_\alpha^2/4+H+\Lambda e^{2\alpha}=0 .
$$

**Reduced quantization.** Choose the expanding branch $p_\alpha<0$ before quantization. At a fixed value of $\alpha$ the matter propagator from zero is

```math
 U_\alpha=\exp[-iF_\alpha(H)],\qquad
 F_\alpha(E)=\frac2{\sqrt3}\int_0^\alpha\sqrt{E+\Lambda e^{2x}}\,dx .
```

All instantaneous generators are functions of one self-adjoint operator. The square root and branch are choices, related to [volume time in cosmology](https://arxiv.org/abs/1508.07664). Quantizing the unreduced constraint could give different evolution. The varying square root does not directly solve the second order Wheeler–DeWitt equation.

## 2. Why a narrow packet matters

Work at fixed initial translation momenta and labels in the diagonal frame. Write
$$
 E=E_0+A/2+16A+\sum_c q_c^2/(2L) .
$$
Omit the final sum in the frustrated case. In this fibre the initial unit vector $\psi$ obeys

```math
 \|(H_d-E)\psi\|=O(\epsilon^{2/3}),\qquad
 \|(H_d-E)^2\psi\|=O(\epsilon^{4/3}).
```

Indeed on the initial support all gates except the launch potential are off. The sum of the first-order deviations in that potential vanishes since $\sum y_a=0$. The difference from $A U(x)$ acting on the relative vacuum is $O(\epsilon^2)$ with up to two relative derivatives or scaled centre derivatives. Smooth cutoff tails are exponentially small even after polynomially many inverse powers of $\epsilon$. In $x/\epsilon^{2/3}$ coordinates the centre kinetic term and $A(U(x)-16)$ each carry a factor $\epsilon^{2/3}$ on the fixed bump, with bounded derivatives in the rescaled coordinate. This proves both estimates, including the terms with a relative oscillator applied to the potential error.

Define $u_\alpha(E)=F_\alpha'(E)$. For $E'\ge A/2$ the second derivative in magnitude is at most $u_\alpha(E')/A$. The ratio $u_\alpha(E')/u_\alpha(E)$ is bounded by $\max(1,\sqrt{2E/A})$ from the integrands. Taylor's theorem and spectral calculus therefore give

```math
 \|U_\alpha\psi-e^{-i(F_\alpha(E)-E u_\alpha)} e^{-i u_\alpha H_d}\psi\|
 \le C\,u_\alpha(E)\epsilon^{4/3}.
```

Here $U_\alpha$ is written in the same diagonal frame. This is a norm estimate on prepared states, uniform whenever $u_\alpha\le C' T$. The scalar phase cannot be discarded between distinct momentum fibres for observables that mix them. Our clock and register tests preserve the fibres.

## 3. Threshold

A direct integral gives

```math
 u_\alpha(E)=
 \begin{cases}
 \alpha/\sqrt{3E},&\Lambda=0,\\
 [\mathrm{arsinh}\,\sqrt{E/\Lambda}-\mathrm{arsinh}(e^{-\alpha}\sqrt{E/\Lambda})]/\sqrt{3E},&\Lambda>0 .
 \end{cases}
```

With no vacuum density, take $\alpha=12 T\sqrt{3 E_{\max}}$ across the preparation box. All fibres have passed the latch and the earlier result applies. With **any fixed positive** vacuum density, the effective time stays bounded even as $\alpha\to\infty$. By the first spectral moment estimate the vector then stays within $O(T^{-2/3})$ of the initial vector up to a scalar phase in each fibre. The clock cannot complete the read with appreciable probability as $T$ grows. This says that making the apparatus slower can destroy the very effect that slowness helped produce.

For the transition region write $\Lambda_T=\exp(-2dT)$ and $\alpha=bT$ with $b,d>0$ fixed in model units. Then
$$
 u_{bT}(E)/T\longrightarrow \min(b,d)/\sqrt{3E}
$$
uniformly on the prepared energy interval. This follows from the large and small argument bounds for inverse hyperbolic sine. The limit of $u_\infty(E)/T$ has $d$ in the numerator.

Define completion to include $x_a\ge9$ at every site and write

```math
 D(q,j)=\sqrt{3E}\int_0^9
 \frac{4\sqrt A\,dx}{\sqrt{V(0)-V(x)}} .
```

The denominator vanishes only at zero, as a constant times $\sqrt x$. The ray is past 9 precisely when $\sqrt{3E}$ times its scaled matter time exceeds this threshold. For fixed $q,j$ strictly above threshold in $\min(b,d)$ the clock completes and the register conclusion of the first paper holds. Strictly below it the completion event has probability tending to zero. A partly turned latch need not be unreadable. This is a threshold for full coverage. The argument gives no verdict exactly at equality. Integrate the conditional probabilities by dominated convergence when that level set has zero weight.

## 4. Can such a volume law come from ordinary homogeneous matter?

Here is an explicit realization by a **chosen** scalar target manifold. It shows how much structure is being imported. The shape of that target is not determined by the trace theorem.

At each site let the finite local spin space have dimension $n$. Add an $SU(n)$ coordinate with invariant vector fields normalized so that the corresponding Hermitian generators act on one defining-representation column or row of matrix elements as the chosen traceless Hermitian matrices. Concretely take a fixed row of the group matrix and differentiate under right multiplication by $\exp(itB)$ with $`-i\,d/dt`$ at zero. On a coefficient vector of that row this acts by $B$. Haar integration makes this finite subspace isometric after a common normalization. Each $J,X,Z$ is traceless as a local matrix. Choose a trace-orthonormal basis $B_i$. The sum $\sum B_i^2=C_n I$ with $C_n=(n^2-1)/n$, by conjugation invariance and the trace.

Use real clock and field coordinates as before. Add one cyclic angle per site and edge with momenta $p_a,p_e$. Define an inverse target metric through the following quadratic kinetic energy. Use the expression for $H_d$ without the constant, the launch potential, the transverse spin term or any springs. Substitute invariant momenta for the label and spin matrices. Then add at each site
$$
 \frac{A}{8 L C_n}\sum_i p_{B_i}^2+
 \left(\frac{A}{8L}+\frac{A}{L}U(x_a)\right)p_a^2+
 \frac{\delta f_a}{2}\sum_c(p_a-p_{X_{ca}})^2.
$$
On each edge add
$$
 \left(\frac{A}{4|E_{\rm graph}|}
 +\frac{c_{ab}}2[(r_a-r_b)^2+\sum_c(u_{ca}-\sigma_{ab}u_{cb})^2]\right)p_e^2 .
$$
These squares give a strictly positive inverse metric since the unshifted group, clock and cyclic directions have positive cost. All dependence is internal to the homogeneous model.

One ordering detail is important. In the product frame of coordinates and Haar generators call the determinant of the inverse metric $D_g>0$. Add a spectator angle with inverse metric entry $1/D_g$ and zero momentum. The full volume form is now the constant product measure in that frame. One can split the compensator into local factors because the shifts in the scalar momenta are triangular with determinant one and the remaining blocks are indexed by sites and edges.

Choose the nonnegative Laplace–Beltrami kinetic operator by closing its form. Each participating vector field has zero divergence in this measure. No coefficient of a squared direction depends on the coordinate it differentiates. The sector with site and edge momenta all one, spectator momentum zero and each group in the specified row is invariant. The group contribution and the site angles each give $A/8$ in constants, the edge angles $A/4$. Also $(I-X)^2=2(I-X)$. This yields $H_d$ on that sector. Clock-dependent right multiplications implement $W$ as a coordinate change, since both rotations have traceless generators. The selected sector and measure were required.

The classical scalar action is one half the spacetime contraction of target-metric field gradients. On homogeneous fields, Legendre transformation gives precisely the target kinetic energy divided by volume. A varying choice of target coefficients changes the physics while preserving this volume dependence. This construction shows a consistency result and an obstruction to uniqueness. A sufficiently flexible target can encode an apparatus by design. It does not explain why nature selects this target, a particular gauge group, a three-dimensional space, or the Einstein coupling.

The extra offsets in the construction gravitate. Changing the baseline energy changes $D(q,j)$ even if the entire nongravitating readout is unchanged. This is one reason not to discard an additive constant when transferring a clock argument to gravity.
