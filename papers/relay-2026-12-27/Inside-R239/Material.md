# The price of measuring area

**Daniel John Murray · The Bounded Observer · R239 · Stress test and failed repair**

[Overview](README.md) · [Two carriers](Forms.md) · [Symbolic and numerical checks](shear.py) · [Results](shear.txt)

## 1 · A second independent intervention

Allow the same transverse area to stretch in two different ways,

$$
 ds^2=e^{2\sigma}(dt^2-dz^2)-t^{1+h}dx^2-t^{1-h}dw^2 .
$$

The scalar longitudinal equation is unchanged. On the matched clock $y=\log t$ its two turns still pass exactly. The Einstein solution of Rigidity changes only by adding $h^2/4$ to the logarithmic coefficient $A$. In contrast, a Maxwell potential along $x$ has weight $t^{-h}$ and one along $w$ has weight $t^h$. An arbitrary fixed polarization with a nonzero component along either axis cannot pass unchanged at nonzero $h$. This is a failure of the unmodified waveforms, without a conclusion about the recoverability of encoded messages.

At launch $t=1$ define the response as $\partial_t(\theta_{s,t}+s\theta_{s,z})/p_s$ where $p_s=\theta_{s,t}\ne0$ and the initial data are null. Use field strength components for the Maxwell reading. A free clock has initial speed $\lambda$. All entries refer to a common prepared frame.

| Carrier | Response | What removes it |
|---|---|---|
| Scalar with kinetic factor $e^{-y}$ | $\lambda-1$ | Matched material clock |
| Maxwell along $x$ | $h$ | Equal stretch |
| Maxwell along $w$ | $-h$ | Equal stretch |
| Scalar on the area-sensitive material below | $0$ | Cancellation for all these rates, with a stability problem |

These initial data can be compared with the same initial metric and extrinsic curvature at fixed $(\lambda,h)$ using equal initial null stress. Subsequent transverse stresses can force the shape to depart from the power law. The launch comparison does not hold it fixed thereafter.

## 2 · Which response would pass both tests?

Give the comoving material two independent advected scalar labels $X^1=x,X^2=w$ and define

$$
 M^{IJ}=-\nabla X^I\cdot\nabla X^J,\qquad b=\sqrt{\det M}.
$$

Work where this matrix is positive definite. Add $\sum_I j^a\eta_I\partial_aX^I$ to the material density as in [Forms](Forms.md). Keep the free clock. Use two scalar channels with kinetic term per proper volume

```math
 \mathcal L_{\rm sig}=\tfrac12\sum_s f_s^2 b\,\nabla\theta_s\cdot\nabla\theta_s .
```

For an arbitrary transverse metric block $-\gamma$ with $\det\gamma=t^2$ and aligned labels, $M=\gamma^{-1}$ and $b=1/t$. The reduced weights are one. On the null solutions the variation of $b$ with respect to metric and labels is multiplied by null contractions and contributes zero. Thus $\eta_I=0$ is consistent. So is the real internal sector of the receiver. The same two propagating turns, local copy and stress solve all the equations on the displayed power-law metrics for any clock rate, with $A=e+B\lambda^2/2+(h^2-1)/4$. Choose a late enough copy for the clock used.

There is even a limited uniqueness statement. In the scalar class with response $H(y,M)>0$, require the weight $H/\sqrt{\det M}$ to be constant along all local tests that freely vary the clock and the transverse shape rates at a given area while the area expands. Subtracting two such derivatives removes the common expansion. All clock and fixed-determinant shape derivatives must vanish. The residual area derivative must vanish too. On a connected tested domain $H$ is proportional to $\sqrt{\det M}$. This uses arbitrary matrix shapes and their tangent directions, beyond just the displayed diagonal family. It also presupposes a material area standard.

## 3 · A hidden faster mode

The exact solution is insufficient. Test disturbances about a point where the medium is at rest, using local orthonormal axes. Freeze background coefficients for the principal part and normalize the two labels to unit gradients by a constant change of label units at that event. Write $b_0$ for the physical background weight. The null gradients are $`K_s(dt-s\,dz)`$. Use material displacement $\xi$ and put

```math
 R=\sqrt{2e}\,n\xi,\qquad v_s=f_s\sqrt{b_0}\,\delta\theta_s,\qquad
 g_s=\frac{f_s\sqrt{b_0}K_s}{\sqrt{2e}\,n},\qquad D_s=\partial_t+s\partial_z .
```

Here $R$ denotes a displacement, distinct from spacetime curvature. The transported perturbation of a transverse label is $-\xi^I$. Conservation gives $`\delta n=-n\,\mathrm{div}\,\xi`$ in the moving-label variation, and $`\delta b/b_0=-\mathrm{div}_\perp\xi`$. The free stiff-fluid principal action is $`(|\partial_tR|^2-(\mathrm{div}\,R)^2)/2`$. For example take the linear current changes $`\delta j^0=-n\,\mathrm{div}\,\xi`$ and $\delta\mathbf j=n\partial_t\xi$ in the local frame. They solve the linear constraints. The current term quadratic in changes is $-e[(\delta j^0)^2-|\delta\mathbf j|^2]$. The potential and multiplier terms enforce the constraints, and background first variations vanish.

The additional principal mixing is

```math
 -\sum_s g_s\,\mathrm{div}_\perp R\,D_s v_s ,
```

beside the ordinary wave terms for $v_s$. Terms quadratic in label changes alone from $b$ vanish since the background gradients are null. These modes may be taken within the real detector sector where the internal expectation values vanish identically. The metric wave operator is second order and matter stress contains only first derivatives. Away from its characteristic cone the metric equation does not remove the principal roots found here.

Consider a transverse wave moving in $x$, with longitudinal material displacement $R_x$ in the direction of this wave. Couple it to the normalized signal combination parallel to $(g_+,g_-)$. Set $g^2=\sum_s g_s^2>0$. At phase speed $c$ the determinant is

$$
 (c^2-1)^2-g^2 c^2 .
$$

The larger positive speed is $(\sqrt{4+g^2}+g)/2>1$ for $g>0$. The observer can transmit perfectly in the longitudinal solution while the extended medium fails the common-cone condition. The failure occurs for arbitrarily small nonzero signals.

## 4 · The simplest projection repair also fails

Vary the coefficient of a term invisible on the prepared solutions. Let $C_s^I=\nabla X^I\cdot\nabla\theta_s$ and add

```math
 \tfrac{\alpha}{2}\sum_s f_s^2 b\, C_s^{\mathsf T}M^{-1}C_s .
```

At $\alpha=1$ this removes the transverse part of the signal kinetic contraction. At first order the projected gradients vary as $-\nabla_\perp v_s-g_sD_sR_\perp$ in normalized units. The quadratic addition is $\alpha\sum_s|\nabla_\perp v_s+g_sD_sR_\perp|^2/2$. The determinant for the previous transverse test becomes

$$
 [(1+\alpha g^2)c^2-1][c^2-1+\alpha]-(1-\alpha)^2g^2c^2 .
$$

At $c=1$ this equals $(2\alpha-1)g^2$. For $\alpha<1/2$ and positive time kinetic coefficient it is negative there and positive at sufficiently large speed. A faster mode remains. A nonpositive time kinetic coefficient itself fails the strict positive kinetic requirement.

Now take a transverse material displacement depending only on $z,t$, with all signal perturbations zero. It has zero divergence and no forcing of a signal from transverse derivatives. The longitudinal momentum equation of the fluid is satisfied with zero longitudinal perturbation. The displaced label obeys

$$
 \omega^2+\alpha\sum_s g_s^2(\omega-sk_z)^2=0 .
$$

For any $\alpha>0$, real $k_z\ne0$ and at least one nonzero $g_s$, the left side is strictly positive for every real frequency. The two complex roots give a growing mode whose rate scales with wave number. For equal squared amplitudes the growth rate is $|k_z|g\sqrt{\alpha/(1+\alpha g^2)}$. This is a physical transverse velocity disturbance, with $\partial_t\xi_\perp\ne0$, not a static change of labels.

**No value of this projection coefficient gives both positive kinetic energy, real characteristic frequencies and propagation inside the metric cone** on these backgrounds. This rules out the tested family under those criteria. It leaves open media with independent shear stiffness, extra dynamical variables, restricted signals or different laws. The unmodified scalar model of [Rigidity](Rigidity.md) and the two separate Maxwell systems do not use this area response. They are subject to the distinct clock and shape limitations above.

The lesson concerns how to test a candidate. First change the clock, then change the shape at fixed area. Finally perturb away from the exact signalling solution. A calibration that succeeds at both initial tests can still fail the third.
