# One constrained system for the signal, memory, clock and expansion

**R71 · Daniel John Murray · Bounded Observer programme**  
[Main result](README.md) · [Source](../Source/README.md) · [Quantum error proof](Bound.md) · [Calculation](check.py)

The classical [source](../Source/README.md) probes an internal geometry through a spatially rotating velocity. Here we quantize its signed radial amplitude, six memory pairs, a material clock and the longitudinal gravitational momentum **after** restricting the classical theory to a sector with exact symmetry. The transverse area is the time coordinate. We retain both gravitational canonical pairs before solving the Hamiltonian constraint.

## 1. Input action

Use $8\pi G=c=\hbar=1$. Fix coordinates on a spatial three-torus with $x$ of period $2\pi$ and total coordinate volume $V$. The homogeneous metric is

$$
ds_{\rm geom}^2=-N^2 d\xi^2+e^{2\sigma}dx^2+e^s(dy^2+dz^2).
$$

The time variable for reduction is $s$, log transverse area in the adopted units. The material clock is a free massless scalar $T$. Use a two-dimensional field target with length element

```math
r_0^2[du^2+S_q(u)^2d\phi^2],\qquad
S_q''=-qS_q,\quad S_q(0)=0,\quad S'_q(0)=1,\qquad r_0=1/4096.
```

It has sectional curvature $q/r_0^2$. The four settings are $q=1,0,-1,-2$. The coordinates describe internal field values. Choosing $q=-1$ is a physical hypothesis beyond the one-axis bounded composition law. For the helical sector $\phi=x$, $u=u(\xi)$, the velocity rotates once around the ring. In regular normal coordinates a signed meridian continues through the pole. The source is charged initially and no drive is applied during the subsequent evolution.

For each pair $h$ introduce two compact scalar fields $Q_{h,+}, Q_{h,-}$ of period $2\pi$. Extend the target metric by the diagonal terms

```math
\sum_{h,\epsilon=\pm1} b_{h,\epsilon}(u)\,dQ_{h,\epsilon}^2,\qquad
b_{h,\epsilon}(u)^{-1}=2Vg_h[2+\epsilon F(u)] .
```

Here $Vg_h$ denotes a fixed coupling chosen for this torus. There is no dependence of the local action on the instantaneous size of the universe. Set $R=13/10$ and $F(u)=16z^2(1-z)^2$ for $z=u^2/R^2\le1$, zero elsewhere. On the sphere extend evenly and periodically with period $2\pi$. Thus $0\le F\le1$, $|F'|\le16/R<13$ and $F$ has a continuous first derivative. The metric is positive. The response senses geodesic distance to a marked origin in specified radial units. The same calibrated response is assumed for all four candidates. Changing that response changes the inference.

Matter uses the scalar kinetic Lagrangian $-G_{ab}\nabla X^a\cdot\nabla X^b/2$. The remaining action is Einstein curvature divided by two. Rotor and clock fields are homogeneous. Their gradients and the radial gradient in time are orthogonal to the angular gradient in space. Momentum flux vanishes, the stress is homogeneous, and the angular equation is satisfied since the angular current is independent of $x$ and purely spatial. Transverse pressure is isotropic. These observations justify the classical symmetry reduction. Generic field fluctuations outside this ansatz are absent in the quantum experiment.


## 2. The gravitational constraint

After dropping the gravitational boundary term, the spatially flat kinetic term is $K^i_j K^j_i-K^2$ with Einstein factor one half. See [Gourgoulhon's derivation of the ADM action](https://luth.obspm.fr/IHP06/lectures/gourgoulhon/lectures_eg.pdf#page=67). The three principal rates are $\dot\sigma/N,\dot s/(2N),\dot s/(2N)$ up to common sign. With $n=N e^{-\sigma-s}$ and $M=Vr_0^2$ the reduced Lagrangian is

$$
L=\frac Vn\left(-\dot\sigma\dot s-\frac{\dot s^2}{4}
+\frac{\dot T^2+r_0^2\dot u^2+\sum b_i\dot Q_i^2}{2}\right)
-\frac{nM}{2}e^{2s}S_q(u)^2 .
$$

The momenta include $p_\sigma=-V\dot s/n$ and $p_s=-V(\dot\sigma+\dot s/2)/n$. Write $W(s,u)=e^{2s}S_q(u)^2/2$. Variation of $n$ gives the constraint

$$
-\frac{p_\sigma p_s}{V}+\frac{p_\sigma^2}{4V}
+H_m(s)=0,\qquad
H_m=\frac{p_T^2}{2V}+\frac{p_u^2}{2M}+MW(s,u)+
\sum_{h,\epsilon}g_h[2+\epsilon F(u)]p_{h,\epsilon}^2 .
$$

On the expanding branch $\lambda=-p_\sigma/V>0$ is conserved. Use $s$ as time. Then $n=1/\lambda$ and

$$
H_{\rm red}=-p_s=\lambda V/4+H_m/\lambda,\qquad
T'=\frac{p_T}{V\lambda},\qquad
\sigma'=-1/4+\frac{H_m}{V\lambda^2}.
$$

The memory energy appears in the gravitational equation. Its force on the signal comes from the derivative of the **same** term in $H_m$. For $p_T=V,\lambda=1$ without the memory the classical equation is $u''=-\partial_u W$ and $\sigma'=1/4+r_0^2[(u')^2/2+W]$, agreeing with [Source](../Source/README.md) at unit winding. The curvature signal would disappear if the angular gradient were discarded.


## 3. A particular quantization

Choose canonical ordering in these reduced variables. Quantization after reduction need not agree with imposing constraints on an unreduced field theory. In a Fourier representation of $T,\sigma,Q_i$ the conserved momenta label fibers. Each memory pair is prepared in the span of the charge eigenstates $(1,0),(0,1)$. Its input is their equal coherent superposition with common phase. Let $G=\sum_h g_h$. A choice of the six occupied rotors gives $\gamma=\sum_h\epsilon_h g_h$ and Hamiltonian

$$
H_\gamma=\lambda V/4+\frac{1}{\lambda}
\left[\frac{p_T^2}{2V}-\frac{\partial_u^2}{2M}+MW(s,u)+2G+\gamma F(u)\right].
$$

The $\gamma F$ term is an operator. The scalar momentum force includes $-\gamma F'/\lambda$. The derivative of the energy expectation in an evolving state is $2M\langle W\rangle/\lambda$. This is the work associated with expansion in area time. A global conserved positive energy of an expanding spacetime is not assumed.

Use the real line for $q\le0$ and the circle for $q=1$. Restrict to even wave functions to respect the equivalence of $u$ and $-u$ under an angular shift of the helical pattern. The Hamiltonians preserve this subspace. The even lift is equivalent to a Neumann endpoint on the quotient. This explicitly selects a measure and boundary condition.

The forms have common domain $`H^1\cap\{\psi:S_q\psi\in L^2\}`$, and are semibounded with norm equivalence on the compact time interval. Their only varying coefficient is $e^{2s}$. Hence unitary propagation with a form-energy identity is available, for example by the [common-form theorem, Theorem 3.10](https://arxiv.org/pdf/2112.11063#page=13). The direct integral evolves the full prepared state. Momentum supports are bounded away from $\lambda=0$.

We use the relational rate $-1/4+H_m/(V\lambda^2)$ and its integrated expectation for longitudinal expansion. We adopt the quantization of the classical Hamiltonian rate as our definition, without a claim about differentiability of the propagated packet in $p_\sigma$. No self-adjoint position operator canonically conjugate to a half-line momentum is required for this statement. The rate is an observable of the reduced model. A statement about its mean alone gives no bound on the dispersion of a single metric reading.
