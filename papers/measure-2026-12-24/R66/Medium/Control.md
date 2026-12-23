# A closed excursion of the scalar bypasses the shape-only cost

**R66 · Active control in the spatially averaged quantum model**  
[Local velocity record](README.md) · [Parent quantum model](../../R65/Coupled/README.md) · [Operator estimates used](../../R65/Coupled/Control.md) · [Checks](results.txt)

A lower bound for reading shape need not be a lower bound for every interaction. Here a quantum memory applies a **known shift of the scalar velocity**, independent of $K$. In the flat law the scalar makes a closed excursion. In a curved law there is a phase from the winding energy along that excursion. The detector can use a single winding on the torus. It still needs access to one coherent global register.

## 1. Statement and preparation

Use (2) of [the coupled paper](../../R65/Coupled/README.md) with its reference scalar band $1\le\kappa\le2$, its original coherent state and product vacuum, the material bias $|\beta|\le1$, and the positive spectral square root. Omit the optional elastic band. **Replace** the three-level shape drive by
$$
 \Delta D_j = a c_j w(V)(P-\epsilon),\qquad
 j=0,1,2,\qquad c_j=\sqrt j .
$$
Use a smooth bounded saturation of $P$ in this term as specified below. The strength $a$ is positive. The same profile and scale are used for all alternatives. Take side length $L_c=2\pi/\epsilon$ in action units, $h=L_c^{-3}$. For $a$ proportional to $\sqrt\epsilon$ as calibrated below, the exact final state obeys

```math
 \left\|\Psi_K(2)-3^{-1/2}\sum_{j=0}^2
 e^{2\pi i K j/3}|j\rangle\otimes\Phi_0(2)\right\|=O(\sqrt\epsilon).
```

The vector $\Phi_0$ is the *exact* undriven flat unbiased quantum solution at this size and preparation. Thus the calibrated three-label measurement fails with probability $O(\epsilon)$, uniformly in the tested laws and bias range. There is no finite error constant here.

This volume is $\mathcal V=(2\pi)^3\epsilon^{-3}$, already required by one complete spatial winding at the specified gradient on a cubic torus. Its product with $\epsilon^8$ tends to **zero**. The interaction changes the hypotheses of [the eighth-power theorem](../../R65/Coupled/Threshold.md). In particular the controlled displacement in the scalar is larger than the undriven excursion and its initial variance scale. Returning it is important. The construction does not refute that theorem.

### What is physically assumed by the new term?

Suppress the remote saturation and consider the homogeneous classical Lagrangian before projection to the memory observable. In proper four-volume the scalar time term for a given memory level becomes
$$
 \tfrac12(u^\mu\partial_\mu\sigma-n\lambda)^2 +n^2\epsilon\lambda,
 \qquad \lambda=a c_j w(V).
$$
Here $u,n,V$ are the local material fields of [the velocity calculation](README.md). In the $\tau$ action per initial volume this is $(\sigma'-\lambda)^2/2+\epsilon\lambda$, with momentum $P=\sigma'-\lambda$ and Hamiltonian $P^2/2+\lambda(P-\epsilon)$. The controlled term requires a calibrated energy offset and velocity interaction. Neither coefficient refers to $K$. It is not a boundary convention for the scalar action because $\lambda$ varies. The pulse controller supplies the kinetic compensation. In particular the extra cost of a freely displaced scalar cannot simply be discarded to obtain this law.

For fixed levels this term can be written with first derivatives only. A possible local continuation giving a strict speed margin replaces the usual spatial scalar term $-\frac12(g^{\mu\nu}+u^\mu u^\nu)\partial_\mu\sigma\partial_\nu\sigma$ by half its value. This is an extra medium assumption, invisible on comoving homogeneous configurations. At zero drive and zero strength the principal scalar speed is then $1/\sqrt2$. The elastic forms of [Sound](../../R64/Sound/README.md) with $C_j=0$ and permanent stiffness $1/256$ have strict positive subluminal margins by the isotropic formula. The scalar and label blocks decouple at this background. For small parameters the positive kinetic and spatial forms persist and the directional pencil stays positive at speeds $\pm1$, uniformly by compactness. Indeed in each polarization the scalar quadratic in speed has positive leading coefficient, negative constant and hence two real roots bracketing zero inside $(-1,1)$. A putative complex characteristic with a complex null vector would satisfy the same real quadratic after taking its Hermitian inner product. The angle field blocks have their original null characteristics, since their coefficients involve $\sigma$ without derivatives and no material labels. This is a frozen principal-symbol observation near the homogeneous classical paths. It does not imply local generation of a coherent controlling register across the torus or quantize the excluded modes.

## 2. Construct the pulse without the unknown

Let $D$ denote the undriven flat unbiased radicand including the free reference band. Use the deterministic comparison of [R65 §2](../../R65/Coupled/README.md) for that problem **on the actual lattice**. Symmetry gives $x=p=0$ for its shape variables and its $P$ is the prescribed $\epsilon$. Write $d(V)$ for its radicand and
$$
 R=V\sqrt{3d},\quad b=V^{4/3},\quad d\tau=dV/R,\quad \tau(1)=0,\quad L=[4(V-1)(2-V)]^4.
$$
For a useful additional cancellation use a signed excursion

```math
 c=\frac{\int b\tau L(V-1)\,d\tau}{\int b\tau L\,d\tau},\qquad
 z=8L(V-1-c),\quad w=R\,\partial_V z,\quad
 Z=\int b z^2\,d\tau,\qquad a^2=\frac{4\pi h}{3\epsilon^2 Z}.
```

The integrals run from launch to doubling and $L(V-1)$ denotes multiplication by $V-1$. The center lies in $(0,1)$ and $`\int b\tau z\,d\tau=0`$. On the deterministic reference path $\sigma=\epsilon\tau$, this removes the cross term in $(\epsilon\tau+s_j)^2-(\epsilon\tau)^2$ after integration. The operator estimate below does not need that cancellation.

The known comparison includes the vacuum energy and evolution of the band. Bounds in [the earlier estimates](../../R65/Coupled/Control.md) give a uniform upper and positive lower bound on $R$ and $Z$, and bounded profile derivatives. In particular $a=O(\sqrt\epsilon)$. The profile vanishes at both ends together with its first two derivatives. A small systematic timing error need not preserve the exact return. The size-dependent pulse is a genuine calibration input.

For the bounded extensions use separate smooth saturations of $\sigma$ and $x$, and a sum of independent smooth kinetic terms $T(p)+t(P)$. Each equals the original near zero. Choose $|t'(P)|\le C|P|$ and bounded $t''$. Put $A=\mathrm{sat}(P)-\epsilon$, using a fixed smooth bounded function equal to $P$ near zero. The drive is $\lambda A$. The operators $D$ and $A$ commute. The reference $D$ is independent of $\sigma$. Its curvature correction away from the flat law uses $f_K(\mathrm{sat}(\sigma))$ with fixed smooth saturation. All operators thus obey the uniform graph-domain assumptions of the parent proof. These extensions are part of this quantization.

## 3. Two estimates that keep the clock from spoiling the phase

Write $\Phi=\Phi_0(V)$ and suppress $V$. The following hold uniformly throughout the evolution:

```math
 \|(D-d)\Phi\|=O(\sqrt h),\quad
 \|(D-d)A\Phi\|=O(h),\quad
 \|A^r\Phi\|=O(h^{r/2})\quad(r=1,2).
```

The first is the [collective bound](../../R65/Coupled/Control.md). For the second, start that same evolution with the normalized vector proportional to $A\Phi_0(1)$. Since $A$ commutes with every frozen generator, it remains proportional to $A\Phi$. Its initial homogeneous fluctuations about the same center are $O(\sqrt h)$ by Gaussian moments and one momentum derivative, and $`\|A\Phi\|`$ is asymptotic to $\sqrt{h/2}$. The collective proof only requires these initial fluctuation bounds, which also proves the weighted estimate. The last pair follow by conservation of the momentum distribution.

We also use

```math
 \|\sigma\Phi\|\le C(\epsilon+\sqrt h),\qquad
 \|\sigma^2\Phi\|\le C(\epsilon^2+h).
```

For the latter, in the momentum representation the scalar-dependent part of the flat generator in each fiber is a positive root of $`D_*(V)+t(P)`$ times the clock prefactor, with $`D_*`$ independent of $P$. The first and second operator derivatives are bounded in norm by $C|P|$ and $C$. Differentiate the frozen unitary products as functions of $P$. Their first and second derivatives are bounded by $C|P|/h$ and $C/h+C P^2/h^2$ by the product rule, using the sum of interval lengths. Apply $ih\partial_P$ and $-h^2\partial_P^2$ to the product of this propagator and the initial Gaussian in $P$. Gaussian moments give both stated bounds. Strong convergence and weak lower semicontinuity preserve them at the mesh limit.

## 4. Conjugation and the phase

Use the time-dependent translation $U_j=\exp[-i s_j A/h]$, $s_j=a c_j z$. This is the identity at both ends. In the transformed frame $\psi_j=U_j\widetilde\psi_j$ the radicand is $D+\Delta$ with

```math
 \Delta=\lambda A+Q,\quad
 Q=\tfrac12\epsilon^2 b_1 U_j^*(f_K^2-1)U_j
            +\beta\epsilon^4 B_0 x_1 ,
```

where saturation is understood and $B_0$ is defined in the velocity note. The transformed generator has in addition $-s_j' A$, with prime here denoting $d/dV$. Although $U_j$ is a *bounded-generator* translation, its action on $\Phi$ agrees with the ordinary displacement by $s_j$ up to all algebraic orders in $h$. In momentum space their difference acts only on Gaussian tails. To evaluate the scalar correction on $\Phi$ it suffices to use this fact on the input to $f_K^2-1$ and on a scalar multiple of $\Phi$; no tail bound on the scattered output is needed.

More explicitly let $L(\sigma)=f_K(\mathrm{sat}(\sigma))^2-1$ and $q=-K\epsilon^2 b s_j^2/2$. For the ordinary translation $T$, $`\|(L-L(s_j))T\Phi\|\le C(|s_j|\|\sigma\Phi\|+\|\sigma^2\Phi\|)`$ by Taylor expansion and $L'(s_j)=O(|s_j|)$. Moreover $L(s_j)=-K s_j^2+O(s_j^4)$. Since $`\|(b_1-b)\Phi\|=O(\sqrt h)`$ by concentration about $x=0$, we obtain

```math
 \|Q\|=O(\epsilon^2),\qquad
 \|(Q-q)\Phi\|=O(\epsilon^{7/2}).
```

The bias is bounded by $O(\epsilon^4)$ and requires no calibration. All these orders use $h=\epsilon^3/(2\pi)^3$.

To pass through the **noncommuting root**, let $G=(D+u)^{-1}$, $G_j=(D+\Delta+u)^{-1}$, $r=(d+u)^{-1}$, $u\ge0$. The gaps are uniform for sufficiently small $\epsilon$. First,

```math
 \|\Delta G\Phi-r(\lambda A+q)\Phi\|\le C r\epsilon^{7/2}.
```

Indeed the right resolvent correction is $-r\Delta G(D-d)\Phi$, bounded by $Cr^2(a h+\epsilon^2\sqrt h)$ since $A$ commutes with $G,D$. Then replace $Q\Phi$ by $q\Phi$. On the left use

```math
 \|(D+\Delta-d)\Phi\|=O(\sqrt h),\qquad
 \|(D+\Delta-d)A\Phi\|=O(h+a h+\epsilon^2\sqrt h)
```

and $G_j-r=-r G_j(D+\Delta-d)$. These imply

```math
 \|G_j\Delta G\Phi-r^2(\lambda A+q)\Phi\|
 \le C r^2\epsilon^{7/2}.
```

Integration against $\sqrt u/\pi$ and the clock prefactor as in [the root identity](../../R65/Coupled/Control.md) replaces the generator difference by $(\lambda A+q)/R$ on $\Phi$, with norm error $O(\epsilon^{7/2})$. The term $\lambda A/R$ cancels $s_j' A$ exactly. Hence the transformed solution differs from $\Phi$ times its scalar phase by $O(\epsilon^{7/2}/h)=O(\sqrt\epsilon)$ by unitarity. The same derivation can be made on frozen meshes using the exact integrated increment of $s_j$ and passing to the limit at fixed $h$. All extra quadrature errors then disappear. The accumulated angle at return is

```math
 -\int_1^2 q/(h R)\,dV=K j \epsilon^2 a^2 Z/(2h)=2\pi K j/3.
```

Since the translations are the identity there, this proves the claim. The small controlled excursion probes the second derivative of the target metric at zero. The undriven scalar would have moved only $O(\epsilon)$, whereas this one moves $O(\sqrt\epsilon)$ with branch-independent energy at $P=\epsilon$ in the flat law.

## 5. A sharp pulse criterion in the one-winding regime

Allow three bounded real profiles $w_j$, with common strength $a=O(\sqrt\epsilon)$, in place of $c_jw$. Assume smooth profiles and uniform bounds as above. They may depend on the preparation, but not on the unknown law. Define

```math
 z_j(V)=\int_1^V w_j/R\,dV,\quad
 s_j=a z_j,\quad
 \theta_j=\frac{\epsilon^2}{2h}\int_1^2 b s_j^2\,\frac{dV}{R}.
```

The same proof gives the final block $e^{iK\theta_j}U_j(2)\Phi_0$ up to $O(\sqrt\epsilon)$, without assuming that $s_j(2)=0$. The off-diagonal entries of the memory after tracing out the rest are
$$
 \rho_{jl}=\tfrac13 e^{iK(\theta_j-\theta_l)}
 \exp\left[-\frac{(s_j(2)-s_l(2))^2}{4h}\right]+O(\sqrt\epsilon) .
$$
This uses conservation of the initial Gaussian momentum distribution and its characteristic function, with negligible tails from saturation. Diagonal entries are $1/3$.

Three equiprobable laws can therefore be distinguished with error tending to zero by measurement of this memory alone **if and only if**
$$
 \max_{j,l}|s_j(2)-s_l(2)|=o(\sqrt h),\qquad
 \left|\sum_j e^{i\theta_j}\right|\longrightarrow0 .
$$
Indeed, on every convergent subsequence of the reduced states and measurement effects, perfect success requires three mutually orthogonal supports in dimension three. All states must be pure, so every exponential attenuation factor must tend to one. Orthogonality of the flat and positive labels then forces the second condition. Conversely every accumulation point of three unit complex numbers summing to zero is a rotated equilateral triple: each pair has real inner product $-1/2$ by squaring the sum of the other two. Their squares sum to zero too. The three ideal label vectors thus have Gram matrices tending to identity. Orthonormalizing by the inverse square root gives a measurement with vanishing error. Only known profiles enter these vectors.

Two implications are useful. If $a=o(\sqrt\epsilon)$, every angle tends to zero at one winding, so the memories approach a common state and the best average success tends to chance. If $a$ is proportional to $\sqrt\epsilon$, the scale in §2, a differential endpoint error of order $\epsilon$ in the integrated *profile* can already prevent perfect discrimination. The common endpoint is immaterial. This tradeoff is specific to the stated momentum controls, occupation and readout.

## 6. What this does and does not close

This example evades a **shape-only** interaction assumption. The extra control is differential access to scalar momentum with a common offset known to the accuracy required by phase evolution. For instance a misprogrammed offset $\epsilon+\delta$ introduces a direct energy perturbation $-\lambda\delta$. An integrated absolute bound $o(h)$ on any such generator error suffices by unitarity. Extra phase cancellations may relax this. No automatic clock or offset accuracy is implied. The equalities also depend on excluding fluctuations of the controlled angle itself and on the prescribed kinetic law.

The reduced proof includes a finite-density band of free quantum waves and their effect on the homogeneous constraint. It does not solve local gravitational constraints or implement a global memory by local communication during doubling. Replacing a common controlling level by independent local cells is a different calculation. One would then need their spatially varying phases, readout time and gravitational response. The [separate local experiment](README.md) is deliberately weaker.

The [replay](results.txt) checks the scalar-band background, the phase calibration on cubic shells, the approach to the three predicted phases by integrating the unexpanded potential on the reference trajectories and the power counts. In particular the maximum absolute reference phase residual over the two nonzero shifts and both curved laws falls from approximately $0.02457$ at $\epsilon=1/8$ to $0.00589$ at $1/32$. The residual compares

```math
 -\frac{\epsilon^2}{2h}\int b\,[f_K(\epsilon\tau+s_j)^2-f_K(\epsilon\tau)^2]\,d\tau
```

with $2\pi K j/3$. These numbers check only the scalar potential on the reference path. They do not bound the error of the final quantum read. The replay counts the integer shells by convolving the polynomial of one-dimensional squared frequencies, checks the distance to integer coefficients, and solves the coupled reference clock and moment equations for each occupied radius. All these numerical checks use floating point. The Lean file records algebraic steps, not the functional analysis.
