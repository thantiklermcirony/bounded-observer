# The delayed crossing sources its own geometry

**Daniel John Murray · The Bounded Observer · R241 · Einstein system, finite pulses and a geometric cost**

[Guide](README.md) · [Constitutive proof](Determinant.md) · [Independent checks](crossing.py) · [Transcript](crossing.txt)

The detector needs two signals to carry their records through one another. If both polarizations share a delayed cone, the area cost changes. Only the directions of the messages can be hidden from gravity. The physical delay and the strength of the crossing leave a trace.

## 1 · The right coordinates to compare

Use $8\pi G=c=1$. Restrict to isotropic planar symmetry with longitudinal metric $`g=e^{2\sigma}du\,dv`$, $u=t-z$, $v=t+z$. Append $-A(dx^2+dw^2)$ with $A>0$. The transverse labels are $x,w$, so $b=1/A$. Add a canonical timelike scalar $Y$ as a clock to the action of [Determinant](Determinant.md). All signal derivatives are longitudinal. The area factor cancels from their action. The identity for rectangular matrix determinants gives

$$
 \sqrt{-\det g}\sqrt{\det(TI-C)}
 =T\sqrt{-\det\gamma},\qquad
 \gamma=g-d\psi\cdot d\psi/T .
$$

Here $g,\gamma$ refer to the longitudinal two by two tensors. The dot in the second equation sums over the two signal components. This is the familiar graph area form of the Nambu–Goto action. For background on flat worldsheet scattering see [Dubovsky, Flauger and Gorbenko](https://arxiv.org/abs/1205.6805). No critical dimension, quantum completion or quantization of this metric is inferred.

In null coordinates $\alpha,\beta$ for $\gamma$ the signal equation is simply $\psi_{\alpha\beta}=0$. Thus $\psi=F(\alpha)+G(\beta)$ for arbitrary vector profiles, subject to the coordinate equations below. Normalize the future coordinate vectors so $u_\alpha,v_\beta>0$. Write

$$
 \theta=v_\alpha/u_\alpha,\quad \phi=u_\beta/v_\beta,\quad
 p=\theta\phi,\quad
 J=u_\alpha v_\beta(1-p)>0 .
$$

Both slopes are nonnegative. The two null constraints and the induced metric give

$$
 e^{2\sigma}\theta u_\alpha^2=|F'|^2/T,\qquad
 e^{2\sigma}\phi v_\beta^2=|G'|^2/T,\qquad
 2\gamma_{\alpha\beta}=e^{2\sigma}u_\alpha v_\beta(1+p)-2 F'\cdot G'/T .
$$

The last expression is strictly positive by $1+p>2\sqrt p$. The two projected null directions $`du=\phi\,dv`$ and $`dv=\theta\,du`$ lie inside or on the longitudinal metric cone. In a locally balanced frame their equal and opposite speeds have magnitude

```math
 c_*=(1-\sqrt p)/(1+\sqrt p).
```

This frame exists for two nonzero slopes. At one zero slope use the limit for the intrinsic comparison.

In flat coordinates with incoming normalization, set $f=|F'|^2/T$ and $h=|G'|^2/T$. Then

$$
 u=\alpha+\int^\beta h,\qquad v=\beta+\int^\alpha f.
$$

As long as $fh<1$ the map is regular. A complete opposing packet delays the right-moving arrival coordinate by $`\int h\,d\beta`$, independent of the relative polarization angle. This is a comparison against the metric light path with the same launch, in the flat sheet. Gravity changes the coordinate map.

## 2 · The curved equations close on the two slopes

For the general map, $u_{\alpha\beta}=-2\sigma_u u_\alpha u_\beta$ and $v_{\alpha\beta}=-2\sigma_v v_\alpha v_\beta$. These are the longitudinal graph equations in conformal coordinates. Equivalently, differentiate the two null constraints and use the nonzero Jacobian, with continuous extension across blanks. In metric coordinates the equations become

$$
 (\partial_v+\phi\partial_u)\theta=2\theta(\phi\sigma_u-\sigma_v),\qquad
 (\partial_u+\theta\partial_v)\phi=2\phi(\theta\sigma_v-\sigma_u).
$$

Conversely, follow the two distinct characteristic families to obtain $\alpha,\beta$. The first transport law and its partner make $e^{2\sigma}\theta u_\alpha^2$ independent of $\beta$ and $e^{2\sigma}\phi v_\beta^2$ independent of $\alpha$. They fix the profile **norms**, leaving the internal directions free. The graph equation for each component then holds. Smooth profiles across zeros are supplied below.

Let $V=\sqrt{\det(TI-C)}$, $\Omega=\sigma+\log A/4$, and define

$$
 K=\frac{1+p}{1-p},\qquad
 N=\frac{T e^{2\sigma}\theta}{1-p},\qquad
 M=\frac{T e^{2\sigma}\phi}{1-p},\qquad
 B=\frac{e^{2\sigma}}2(a+TK).
$$

The trace-reversed longitudinal signal source with the rods included is

$$
 \frac{V}{A}\left[g\gamma^{-1}g-\tfrac12{\rm tr}(\gamma^{-1}g)g\right].
$$

Indeed $g\gamma^{-1}g=g+d\psi^{\mathsf T}(TI-C)^{-1}d\psi$ in matrix notation. Variation of $b$ supplies the transverse source. In the chosen coordinates the Ricci tensor required by matter is

```math
 R=dY^2+(N\,du^2+M\,dv^2)/A+(a+TK)(dx^2+dw^2).
```

The cancellation is exact. In particular $`V\,{\rm tr}(\gamma^{-1}g)/2=TK`$. The cross term $F'\cdot G'$ disappears from the **stress**, even though it usually changes $V$ and the scalar gradient matrix. The rod currents have only transverse components independent of $x,w$. Thus they are conserved. The reduced equations, including both Einstein constraints, are

```math
 \begin{aligned}
 A_{uv}&=B,\qquad \Omega_{uv}=-B/(4A)-Y_uY_v/2,\qquad
 Y_{uv}=-(A_uY_v+A_vY_u)/(2A),\\
 C_u&=A_{uu}-2\Omega_u A_u+A Y_u^2+N=0,\\
 C_v&=A_{vv}-2\Omega_v A_v+A Y_v^2+M=0 .
 \end{aligned}
```

For example $R_{xx}=2e^{-2\sigma} A_{uv}$ and $R_{uu}=(-A_{uu}+2\Omega_u A_u)/A$. The slope laws yield $N_v=-T e^{2\sigma}K_u/2$ and $M_u=-T e^{2\sigma}K_v/2$. Consequently $\partial_v C_u=\partial_u C_v=0$ by differentiation. These equations express a classical gravitational assumption. They do not derive Einstein gravity from memory.

## 3 · There really are finite crossings

Here is a short-duration existence argument. It permits large dimensionless loading away from the fold $p=1$. Fix smooth, disjoint incoming intensity profiles $N_0(-z/\epsilon),M_0(z/\epsilon)$ at $t=0$. Their arguments have compact support in a fixed positive interval, and each is the square of a smooth bump. Choose

```math
 \max N_0\,\max M_0 <T^2 .
```

Use $A=1,A_t=H>0,Y=0,Y_t=y_0>0$ initially. Set $N,M$ equal to the chosen intensities. Take $\Omega(0,0)=0$ and

$$
 \Omega_z=(M-N)/H,\qquad
 \Omega_t=(2B+y_0^2/2+N+M)/H .
$$

These are exactly the difference and sum of the two initial constraints, using $A_{tz}=A_{zz}=0$. Since the supports are disjoint, $p=0$, $\theta=N e^{-2\sigma}/T$ and $\phi=M e^{-2\sigma}/T$ initially. Use incoming $\alpha=u$ on the right pulse and $\beta=v$ on the left, wherever the other family is absent. At launch $|F'|^2=N$, $|G'|^2=M$. Choose smooth signed square roots and any smooth orientation on each bump.

Rescale both $t,z$ by $\epsilon$. Evolve $A,\Omega,Y$ and their **physical** first null derivatives using the mixed equations, together with $\theta,\phi$. The derivative variables travel at speeds $\pm1$. The fields evolve using their time derivatives. The slope speeds are $(1-\phi)/(1+\phi)$ and $(\theta-1)/(1+\theta)$. Thus the scaled system has diagonal transport with smooth coefficients and sources multiplied by $\epsilon$. At zero scale the metric fields are constant, the derivative variables transported independently, and the slopes follow the explicit flat map of §1 with $f=N_0/T$, $h=M_0/T$ in scaled coordinates. The map covers the crossing smoothly. It is a bounded displacement of the identity, locally invertible, and injective by the product bound on the two integral slopes.

For continuous dependence, freeze speeds and sources at a previous iterate and solve along characteristics. On a compact neighborhood of the reference solution, differentiating in scaled space gives the first derivative envelope bound $D'\le C(1+D)^2$ using a common upper comparison function for the iterates. Differentiating twice gives a linear bound for the highest derivative with the first bounded. These estimates give uniform short intervals. Undifferentiated differences contract there after shortening since a speed difference multiplies a bounded spatial derivative. Interpolation yields a classical limit. For continuation subtract the reference equations and their first derivatives, transporting the differences along the perturbed characteristics. While the solution stays in a fixed first-derivative neighborhood the sum of the two sup differences satisfies

```math
 d(\tau)\le d(0)+C\int_0^\tau (d(s)+\epsilon)\,ds .
```

The reference second derivatives are bounded. The initial difference is $O(\epsilon)$ in scaled variables including the physical derivative variables relative to their limiting profiles. Higher derivatives remain bounded by differentiating transport. The estimate and continuation cover any fixed scaled interval containing both packets and their exit, for sufficiently small positive $\epsilon$. The constraints propagate and consistency of the derivative variables follows by commuting null derivatives. $Y_t$ stays close to $y_0$ and $Y_z$ close to zero. Thus a timelike clock survives.

This construction scales pulse lengths with $\epsilon$. Circle radii for prescribed turn counts can be chosen accordingly. It gives no promise of arbitrary size at fixed microscopic constants. Sharp but finite ramps are fixed **before** making $\epsilon$ small.

## 4 · A geometric inequality specific to this repair

Take the rectangle in $\alpha,\beta$ containing the two profiles. Its image $\mathcal R$ usually has curved sides. Define

```math
 \mathcal E=\int_{\mathcal R}e^{2\sigma}du\,dv/2,\qquad
 \mathcal D=\int_{\mathcal R} A_{uv}du\,dv=\oint_{\partial\mathcal R} A_v\,dv .
```

The boundary is positively oriented. With curved sides this is a boundary integral of area changes. Four corner readings suffice on a rectangle of metric-null coordinates. The differential $`A_v\,dv`$ and both integrals are invariant under separate orientation-preserving null reparametrizations.

Write $d=e^{2\sigma}u_\alpha v_\beta$, $e=dp$. In signal coordinates the densities of $T\mathcal E$ and $\mathcal D-a\mathcal E$ are $X=T(d-e)/2$ and $H=T(d+e)/2$. The product of the two signal path densities is $L=|F'||G'|=T\sqrt{de}$. Pointwise,

```math
 H^2=X^2+L^2,\qquad
 c_*=\frac{\sqrt d-\sqrt e}{\sqrt d+\sqrt e}.
```

Integration and the triangle inequality for these two numbers give

$$
 \boxed{(\mathcal D-a\mathcal E)^2\ \ge\ (T\mathcal E)^2+(\ell_F\ell_G)^2},
 \qquad \ell_F=\int |F'|,\quad\ell_G=\int |G'| .
$$

No flat spatial geometry is assumed here. Equality requires constant $L/X$ almost everywhere. If the balanced speed must stay at least $`0<v<1`$, the pointwise identity further gives

$$
 T\mathcal E\ge\frac{2v}{1-v^2}\ell_F\ell_G,\qquad
 \mathcal D\ge\frac{1+v^2+2av/T}{1-v^2}\ell_F\ell_G .
$$

These coefficients are sharp in the short-duration family. Choose flat reference plateaus with $\sqrt p$ slightly below $(1-v)/(1+v)$, round the ends over an arbitrarily small fraction, and use §3 with sufficiently small $\epsilon$ so the strict speed margin holds. The coordinate Jacobian varies continuously by transport of the characteristic derivatives. The normalized integrals approach the plateau ratios. Taking the speed margin to zero last gives the infima. With no prescribed minimum speed, $T\mathcal E/(\ell_F\ell_G)$ can tend to zero. The positive floor in R240 depended on its undelayed law.

## 5 · A receiver can miss something essential

A receiver at fixed $z$ sees both profiles in order under a speed restriction. Indeed $d\alpha/dt=(1-\phi)/(u_\alpha(1-p))$ and $d\beta/dt=(1-\theta)/(v_\beta(1-p))$ when both slopes are below one. More generally the same observer can see reversals if either exceeds one. Use matched incoming peaks strictly below one to enforce the monotone case. Put the station where both packets have time to clear it. The two signals can wind separate circles in either direction. Their signed orientations do not change the metric solution.

For $n$ full turns per side, radii $r_F,r_G$ and fixed axes, $\ell_F\ell_G=4\pi^2 r_F r_G n^2$. The matrix of all cross comparisons of signs determines the signs up to a common reversal. Hence $2n-1$ distinguishable binary storage units are necessary and sufficient for zero error with no residual side information. The sufficiency here is logical encoding. Reading the individual turns still needs timing or event markers to distinguish them in the register. No quantum memory or readout cost follows from the area inequality.

[Lean](Record.lean) checks the pointwise density identity and speed bound. [The script](crossing.py) checks the stress, transport, constraints and examples. The differential-geometric and existence arguments above are analytical.
