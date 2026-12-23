# Energy of the read, including the edge of the switch

**R60 · A three-dimensional test-field calculation**  
[Overview](README.md) · [The original probe](../R59/Probe.md) · [Regularity estimates](Modes.md) · [One observer](Collect/README.md) · [Gravitational data](Constraint/README.md)

A rotation of two fields by the same angle everywhere can leave their total stress unchanged. A switch confined to a laboratory has an edge. At the edge the angle changes with position and the fields can carry energy away. How much energy is delivered to the fields in a late read, with their fluctuations included?

## 1. A comparison of two experiments

Use the smooth massless experiment of [R59](../R59/Writer.md), the [regular states](../R59/Regular.md) and its two background solutions. In unit-period coordinates
$$
 ds_{\rm spacetime}^2=a(t)^2(-dt^2+dx^2)+t(dy^2+dz^2),\qquad A=\log a .
$$
In the loop case $A=\alpha t+O(\log t)$ with $\alpha>0$. For winding $A=t^2/4+O(t)$. Let $\tau$ be the end of a late pulse and put

```math
 H=\log(\tau/T),\quad a_*=a(\tau),\quad T=1.16,\quad
 s=a_*(t-\tau),\qquad X=(a_*(x-x_*),\sqrt\tau(y-y_*),\sqrt\tau(z-z_*)).
```

On fixed charts the metric tends to the Minkowski metric in every fixed derivative norm. This follows from the exponential growth of $a$ and polynomial bounds on all derivatives of $A$, obtained by differentiating the radial equations in Writer. This is a local statement. The dependence on global expansion in the incoming field states remains.

Let $F=(M,B)$ be the memory and the independent probe. Compare the switched experiment with a second evolution of the **same incoming state** without the switch. The former uses
$$
 D_s F=\partial_sF-\theta p(s)h(X) J F,\qquad
 J(u,v)=(-v,u).
$$
Use the ordinary spatial derivatives and the background scalar action. Here $p,h$ are smooth with compact support in a fixed chart, $p$ is supported strictly between $-1/4$ and zero, and $\int p=1$. Use the two plateaus of [Probe §1](../R59/Probe.md) or any nonzero smooth compact shape. The gain $g$ is fixed and positive, $\theta=g/H$.

At $s=0$ form the **difference** of free stress expectations, switched minus unswitched, summed over $M,B$, with identical state-independent local renormalization. We use minimal coupling, signature $(-+++)$ and normal energy. Both states are Hadamard. Their free two-point difference is smooth and the expected stress difference $\Delta T$ is obtained by differentiating this difference. Outside a fixed enlarged proper region it vanishes by domain of dependence. Define $\Delta E$ as its integral against two copies of the unit normal with proper volume. At $s=0$ this is precisely $`\int\Delta T_{ss}\,d^3X`$.

## 2. Result

Use the flat retarded solution with zero data before the pulse

```math
 (\partial_s^2-\Delta)W=p'(s)h(X),\qquad
 E_h=\tfrac12\int_{\mathbb R^3}\big(W_s^2+|\nabla W|^2\big)(0,X)\,d^3X .
```

Write $T^{\rm flat}[W]$ for the ordinary massless scalar stress of that solution. Denote by $P_i$ the integrated field momenta in the free phase after the writer, before this pulse. The constant
$$
 C_P=\langle P_M^2\rangle+\langle P_B^2\rangle
$$
is a **second moment**, including variances. For the R59 preparations the probe alone contributes $5\eta/8$. Both signs give the same $C_P$. With $C_\tau=C_P+\eta A(\tau)/(\pi\tau H^2)$ the result is
$$
 \boxed{\quad
 \frac{\Delta T}{g^2 C_\tau}\ \longrightarrow\ T^{\rm flat}[W],\qquad
 \frac{\Delta E}{g^2 C_\tau}\ \longrightarrow\ E_h .
 \quad}
$$
Stress convergence holds uniformly on the final slice in the laboratory chart and on fixed compact subsets in all fixed orders of spatial derivatives. The statement concerns expected stress. It does not make stress fluctuations vanish.

| Background | Extra energy left in the measured fields | Single late decision using the original two cubes |
|---|---|---|
| Contractible loop | $\Delta E\to g^2 C_P E_h$ | At $g=1$ the limiting error is below $10^{-6}$ for the R59 example. |
| Winding | $`\Delta E\sim g^2 \eta E_h\,\tau/(4\pi H^2)`$ | Limiting success is $1/2$ even with arbitrary local tests. |

In the second row the cost of **this** protocol diverges while the attainable information disappears. One can turn the detector off for zero cost and the same limiting success. There is no general assertion that an uninformative detector must be expensive.

## 3. A reduction to two classical solutions

At the input slice $s=-1/3$ use symmetric two-point Cauchy data with the mean product included. The [local comparison lemma](Modes.md) provides a reference and the following decomposition in the causal input of the switch and final region.

```math
 \Gamma=\Gamma_{\rm ref}+
 \sum_{i=M,B} d_i\, {\bf e}_i\otimes {\bf e}_i + R,\qquad
 d_i=\left\langle(Q_i+H P_i)^2\right\rangle+
            \frac{\eta A(\tau)}{2\pi\tau}.
```

Here $Q_i$ is the spatial mean at $T$ in the free continuation, and the symbol $\mathbf e_i$ denotes a constant unit position of field $i$ with zero velocity. The remainder $R$ has all derivatives bounded on the fixed input set. The representation is a decomposition of a two-point function. Its summands need not be states. The reference has bounded switched-minus-free output stress of order $O(|\theta|)$. The same estimate for $R$ follows from smooth dependence of the finite-time Cauchy evolution. The factor $A/\tau$ is the accumulated transverse-constant contribution from nonzero longitudinal frequencies. The two-cube subtraction can reject common noise in a decision while the spatial variation of the switch still converts it to field gradients.

Evolve the two constant columns using the actual chart equation. Without the switch their stress is zero. With it their first derivatives at $s=0$ are

```math
 \theta J\mathbf e_i\,\partial W + O(\theta^2)+o(1)\theta .
```

Indeed the time part of the wave operator is $D_s(c D_s F)$ with $c=t/\tau$ after multiplication by the metric density, the transverse spatial coefficient is $`(a(t)/a_*)^2`$, and the longitudinal one is $c$. The derivative at $\theta=0$ therefore solves the free chart wave equation in divergence form with source $\partial_s(c p)h J\mathbf e_i$. Both coefficients tend to one with all derivatives. Differentiating the hyperbolic equations twice in $\theta$ and applying fixed-domain energy estimates in high Sobolev norms bounds the remainder uniformly. Initial constants may be cut off well outside the backward cone. Taking the observation after the pulse is essential because $D_s=\partial_s$ there.

Stress is quadratic in the final derivatives. The sum of the two constant-column contributions is
$$
 \theta^2(d_M+d_B)\big(T^{\rm flat}[W]+O(|\theta|)+o(1)\big).
$$
The input means, variances and mixed covariances of the uniform variables at $T$ are finite. Thus $d_M+d_B=H^2 C_\tau+O(H)$ with $C_\tau\ge5\eta/8>0$. The bounded remainder and reference give only $O(|\theta|)$ in the stress difference. This proves the limits including the winding case. For a fixed finite interval after the switch the same reasoning gives the corresponding propagated stress profile. It has zero flat divergence in the free phase, while the source does work during the pulse.

### Shape, angle and cost

In the convention $\widehat h(k)=\int h(X)e^{-ik\cdot X}d^3X$, the sine propagator and integration by parts give

```math
 E_h=\frac{1}{2(2\pi)^3}\int |k|^2 |\widehat p(|k|)|^2|\widehat h(k)|^2\,d^3k .
```

The energy is positive. A compactly supported nonzero $h$ cannot have Fourier transform identically zero in a neighborhood, and $\widehat p(0)=1$. For nonnegative $p$, $`E_h\le\|\nabla h\|_2^2/2`$. Inside a plateau wider than the pulse domain of dependence, $W=h$ and $W_s=0$ at the end. The outgoing energy is in the spatial transition and its causal neighborhood.

For the actual R59 unit cubes a simple geometric bound avoids any Fourier integration. At the center plane of the positive cube the response is one over its unit square. At longitudinal distance two on either side, for points of this square, the response vanishes by the compact support condition and speed one. Integrate $|\partial_{X_1} W|^2$ along both segments and use Cauchy–Schwarz. The energy is at least $1/2$ from that square and at least $1/2$ more from the disjoint negative square, so $E_h\ge1$. This numerical lower bound need not hold for a different switch.

## 4. Cost times uncertainty for this family

In the loop case the [two-cube read](../R59/Probe.md) leaves extra variance $v_{\rm add}=\eta I_D/(8g^2)$ above the intrinsic momentum variance. It follows that

```math
 \boxed{\qquad (\lim\Delta E)\,v_{\rm add}=C_P E_h\,\eta I_D/8 .\qquad}
```

Increasing gain trades quadratically against detector variance. This identity concerns a specified read, physical shape, preparation, variance normalization and order of limits. It is not a law for arbitrary measurement designs. It includes the contribution of the initial probe's momentum variance even though that common offset is canceled in the difference of its readings.

A stronger negative test uses a full exchange, $\theta=\pi/2$, whose ideal transferred average has no added probe noise. For fixed $\theta$ replace $\theta^2 E_h$ by the exact flat energy of the switched unit constant solution. Precisely, $\Delta E=(d_M+d_B)E_{\rm flat}(\theta)+O(1)$, since the two columns have the same energy by rotation symmetry. On the fixed chart the coefficient errors in any required derivative norm are bounded by a polynomial in $\tau$ divided by $`a_*`$. Their effect on the column energies stays negligible even multiplied by $O(H^2+\tau)$. Replacing the prefactor by $H^2 C_\tau$ incurs an additional $O(H)$ error from the initial covariance. On the two plateaus the solution differs from its value at infinity by a vector of length $2|\sin(\theta/2)|$. The same segment estimate bounds its energy below by $4\sin^2(\theta/2)$ in the cube design. In particular a full exchange costs at least $(2-o(1))H^2 C_\tau$ in this model.

## 5. What the comparison pays for

The result counts the excess free field energy remaining on the chosen final slice. It accounts for quantum fluctuations of both fields in the transition region. It does not count the initial preparation, the actuator generating the connection, its power during the switch, the work of a final pointer or its memory, or actual gravitational feedback of the quantum state. Energy in an expanding spacetime is slice dependent. Differences between otherwise identical trials avoid assigning an absolute global vacuum energy.

[Collection](Collect/README.md) examines a local route to the decision. [Gravitational constraints](Constraint/README.md) address what can be done with localized stress classically. A gravitational source would require a conserved total stress tensor **during** switching too. Inserting only the outgoing excess into an evolution before the switch would omit the source. This construction is a calculation of an output and its cost, not a derivation of the physical law selecting the apparatus.
