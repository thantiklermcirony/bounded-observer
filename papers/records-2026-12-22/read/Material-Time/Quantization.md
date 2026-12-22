[All studies](../../ORDER.md) · [Original source](../../collection/Material-Time/Quantization.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Quantizing the constrained experiment before taking its weak-signal limit

[Guide](README.md) · [Reduced Hamiltonian](Reduction.md) · [Pulse](Pointer.md) · [Flow derivatives](Response.md) · [Visibility](Visibility.md)

**Claim and scope.** At fixed spatial projection and fixed small positive expansion, the interaction-picture branch unitaries and their overlap in a reduced, chart-regularized Einstein and matter model have an explicit joint scaling limit. There is no claim of strong convergence of the separate Schrödinger-picture propagators. The incoming metric and clock variables fluctuate. The detector exerts reciprocal forces. The first signal that survives in the clock difference is quadratic in the chosen initial position. No measurement of that position is inserted. This is a reduced phase space quantization with an ordered low-noise and continuum limit for particular observables. We have no fixed-$`\eta`$ continuum quantum gravity here.

## 1. Fix a single Hamiltonian for all four inputs

Use the regular chart of [Reduction](Reduction.md) and the Fourier restriction of [Response](Response.md). Use the scalar potential in [Pointer](Pointer.md) with no common offset. Let $z$ be the finite canonical vector and $z_0$ its homogeneous initial centre. Extend the real branch symbols smoothly with a **common** compact cutoff equal to one in a fixed neighborhood of the whole unperturbed homogeneous orbit. Choose its support inside the regular chart. At fixed expansion and Fourier cutoff hold this extension cutoff independent of the signal and commutator scales. The error constants may depend on the extension. For sufficiently small $x$ both perturbed square roots stay regular there. The unperturbed Hamiltonian is $\mathcal H_0$ and the branch symbols are $\mathcal H_\pm(s)$. Time is the material coordinate $s$. At fixed settings the Schrödinger generator in phase units is

```math
 \frac1\eta\begin{pmatrix}
 \mathrm{Op}^W_\eta(\mathcal H_+) & 0\\
 0 & \mathrm{Op}^W_\eta(\mathcal H_-)
 \end{pmatrix}.
```

Use Weyl ordering on the reduced canonical space. The smooth compact symbols give bounded self-adjoint operators at each fixed regulator and positive $\eta$. They generate unitary evolution on the common Hilbert space for the finite experiment. The compact extension is a regularization. It does not prove a global lower energy bound for the unextended classical branch. No constraint algebra for unreduced operators or equivalence of other quantization orders is assumed.

Use the signed $`d_*=H^3 d_m(7)/(8\pi)`$ from Response. At fixed $N,H$ choose a fixed $\rho>0$ and set

```math
 D=x^2 d_*,\qquad \eta=\rho^2 D^2,\qquad
 \lambda=\sqrt\eta/D=\rho\,\mathrm{sgn}(d_*).
```

In particular $\eta/|D|\to0$ while $\sqrt\eta/|D|$ remains nonzero. In the earlier scaling $\eta=L^{-2}$, this changes apparatus normalization. Keeping $H$ fixed while varying $L$ also requires changing the physical radius as in [Scale](../Clock-Tail/Scale.md), with the balanced clock slopes here.

Split off one signal position and momentum with profiles $(1,0)$ and $(0,b_N)$, where $\int b_N=1$. For example project a smooth shell at radii 21 to 23. The spatial volume here is $48^3$, and the position profile is exactly one. Complete this canonical pair in the signal sector and keep the other sectors independent. In fixed dimensionless canonical variables with commutator $i$, the displacement of the physical phase vector is

```math
 z-z_0= x e Q+\frac{\eta}{x} e' P+\sqrt\eta\,J_c Z .
 \tag{1}
```

Here $e,e'$ are the two profiles and $J_c$ embeds the other canonical pairs. The different scales of the selected pair multiply to $\eta$. Formula (1) is implemented by a translation and a linear canonical identification of the Schrödinger representations. Weyl symbols pull back exactly under it. Use fixed oscillator inputs $|0\rangle,|1\rangle,|2\rangle$ and displaced vacua in these dimensionless variables, and a centred Gaussian on $Z$ independent of that pair. Finite mixtures are allowed. Its covariance can depend on $H,N$. A choice on metric and clock variables is made in [Noise](Noise.md). No matching idle mode is needed here. An idle mode with constant position profile and momentum $O(\eta/x)$ can be added since it contributes zero unit-position stress and has no direct switch coupling.

A projected shell leaks at finite $N$. We do not use strict finite propagation at fixed projection. The small coefficient of the conjugate variable in (1) is sufficient.

## 2. Keep the forces in the evolution

Let $U_0$ denote the unperturbed propagator and $U_\sigma$ the exact branch propagators for $\sigma=\pm1$. The generator of $`V_\sigma=U_0^*U_\sigma`$ is the conjugate by $U_0$ of the Weyl operator with symbol
$$
 B_{\sigma,x}=\frac{\mathcal H_\sigma-\mathcal H_0}{\eta}
 =\sigma(F_s/D-G_s/2)+R_{\sigma,x}.
$$
Here $F_s$ is the cutoff integral of $`Nv\, k h A^{-6} b(Y)`$ in the notation of Pointer, using $N$ for lapse inside the integrand. $G_s$ replaces the saturation function $b$ by one. At the homogeneous trajectory $F_s=0$, $G_s=k(s)$. On the common compact support each fixed-order derivative of $B_{\sigma,x}$ is $O(1/|D|)$. Each derivative of the remainder is $O(\eta/D^2)=O(1)$. To see this, use the integral Taylor remainder of the smooth square root with perturbation proportional to $(\eta/D)(b(Y)-D/2)$. In particular $R_{\sigma,x}$ on the homogeneous trajectory is $O(\eta)$, since $b(0)=0$. Discarding the remainder by its uniform norm alone would be invalid.

For each time conjugate this symbol by the unperturbed dynamics. Fixed-time Egorov with the compact smooth unperturbed symbol gives

```math
 U_0(s)^*\mathrm{Op}^W_\eta(B_{\sigma,x})U_0(s)
 =\mathrm{Op}^W_\eta(B_{\sigma,x}\circ\Phi^N_s)+O_{\rm op}(\eta/|D|).
```

Indeed $D B_{\sigma,x}$ is a bounded family of smooth symbols with common compact support. Transport one symbol backwards from time $s$ by the classical flow. The Weyl commutator divided by $i\eta$ differs from the Poisson bracket by a symbol of order at most $O(\eta)$ in the bounded symbol norms needed for the operator estimate. Integrate the conjugated error by unitarity. The constants are uniform on the fixed time slab at fixed $H,N,\rho$. See [Egorov's theorem, section 6.4](https://personal.math.ubc.ca/~lior/teaching/2425/428_W25/428_notes.pdf) for this approach. We have transported the instantaneous generator. There is no use of an ordinary fixed-symbol theorem on an increasingly oscillatory final exponential.

## 3. A scaled operator limit

Pull back by (1). Taylor expand $F_s\circ\Phi_s^N$ around $z_0$. Its value and first signal derivative vanish. Its first derivative in the remaining directions is $k(s)L_s$, where $L_s$ is the linear clock fluctuation averaged with the spatial $h$ at that time in unit commutator variables. In particular there is no signal or probe component in $L_s$. The quadratic coefficient in direction $e$ is $k(s)b_{N,H}(s)$ of Response. Derivatives of $Nv/A^6$ drop out at these orders because $Y$ and its first signal variation vanish on the background. Thus the interaction generator tends on Schwartz inputs to

```math
 \boxed{\displaystyle
 \sigma\,K(s)=\sigma\, k(s)\left[
 b_{N,H}(s)Q^2/d_*-\tfrac12+\lambda L_s
 \right].} \tag{2}
```

The same result holds for the label-volume coupling with the corresponding $F_s,G_s$ and zero square-root remainder.

Here are details of the convergence on vectors. Write $\zeta=(Q,P,Z)$ for the dimensionless **symbol** variables. In (1) the linear rescaling matrix has norm $O(x)$, its complementary entries are $O(x^2)$ and the selected momentum coefficient is $O(x^3)$. The cubic Taylor remainder of the transported $F_s$, after division by $D$, has bound $C x\langle\zeta\rangle^3$. For derivatives of order one and two the Taylor bounds carry the corresponding factors from the rescaling. Higher derivatives cost $O(x^{j-2})$ at order $j\ge3$. Omitted mixed quadratic terms and the suppressed momentum term satisfy the same first bound. The transported $G_s-k(s)$ and $R_{\sigma,x}$ after rescaling are $O(x\langle\zeta\rangle)$ with analogous derivative bounds. These estimates are global because the original cutoff symbols and all needed derivatives are bounded. The smooth compact extension never needs to coincide with gravity in the tails of a wave packet.

In unit Weyl calculus, symbol bounds $C_\alpha x\langle\zeta\rangle^3$ through sufficiently many derivatives give an operator bound from Schwartz space to $L^2$ of order $x$ times a finite sum of Schwartz seminorms. This follows directly in the Weyl integral by integration by parts in momentum for decay in the coordinate difference and in the input coordinate for momentum decay. Take both powers above the dimension plus the polynomial growth, with spare decay for the output norm. The Egorov error is separately $O(x^2)$ in operator norm. These bounds apply uniformly in $s$ on the pulse. The constants may grow with $N,1/H,\rho$ and preparation widths.

## 4. Time ordering and the record

The propagator of (2) preserves Schwartz space with uniformly bounded seminorms on this finite interval for any given Schwartz vector. It is a quadratic phase in the selected position times a Weyl displacement on the other variables times a scalar phase. Apply Duhamel to the difference of the actual and limiting interaction propagators on the **limiting** orbit of each such vector, using unitarity of the actual propagator. The generator estimate gives an $O(x)$ error there, and density gives strong convergence on all fixed vectors. This method does not assume a small response of the apparatus conditional on the detector branch.

Write $`L_{N,H}=\int k(s)L_s\,ds`$ and

```math
 M_{N,H}=(d_{N,H}/d_*)Q^2-\tfrac12+\lambda L_{N,H}.
```

All commutators $[K(s),K(t)]$ are scalars because $Q$ commutes with all the $L_s$ and the latter are linear forms on canonical variables. For either sign the time-ordered propagator of (2) differs from $e^{-i\sigma M_{N,H}}$ by the **same** scalar phase, by the Weyl relations on successive intervals. It cancels in $`V_+^*V_-`$. Therefore, in the initial variables of (1),

```math
 \boxed{\,U_+^*U_-=V_+^*V_-\ \longrightarrow\ e^{2i M_{N,H}}\,} \tag{3}
```

strongly. Strong convergence to a unitary also gives strong convergence of adjoints. With an initial equal superposition of the two branches, the register click law is $`(1+\mathrm{Re}(e^{-i\varphi}\langle U_+^*U_-\rangle))/2`$.

The cancellation does not remove the back action. Each branch displaces the complementary canonical variables in opposite directions and shears $P$ by $`-2\sigma(d_{N,H}/d_*)Q`$ in the limiting interaction picture. Tracing out the complementary state gives the overlap penalty in [Visibility](Visibility.md). Keeping a single classical metric waveform and applying a qubit phase to it would miss this penalty.

The proof describes a reduced quantum system including the metric pairs, active clock, signal, probes and a shared register. The passive clock and rods have been used as coordinates and their momenta solved by the constraints. Finite projection is spatially nonlocal, the regulator is chart dependent, and a single spin active over a tube needs a realization. Only the displayed coefficients and register statistics are taken through the successive limits. The proof does not furnish a causal continuum operator algebra of all these fields or select the gravitational equation from observer assumptions.
