# A pulse sign that a local curvature measurement can read

Consider two identical packets launched on a spatial torus. One is a reference. The second carries a plus or minus sign in its initial velocity. Their initial supports are disjoint. Both preparations give **the same spatial metric, extrinsic curvature and stress tensor everywhere on the launch slice**. At a station between them, the sign of the spacetime Ricci scalar later distinguishes the two.

| Readout | Same signs | Opposite signs |
|---|---:|---:|
| Initial data in the station's blank interval | identical | identical |
| Ricci scalar at first overlap | $< -0.27$ | $> +0.015$ |
| Later local clock-rate observable $A/t$, all $t\ge100$ | $<0.091$ | $>0.105$ |

These are strict bounds in the units below. The first read tolerates absolute curvature error $0.01$ and a finite window in space and time. For a **single scalar** alternative the same matter carries the pulses and supplies a clock. That changes what can be held identical at launch.

This is an exact classical example assuming the Einstein and massless wave equations. The sign is initial information in a physical field. The result constructs neither a device for choosing the initial data nor the measuring apparatus. It tests how a record gravitates once those equations and preparations are given.

## 1. Full local dynamics

Use $8\pi G=1$, zero cosmological constant, signature $(-,+,+,+)$ and unit coordinate periods in $x,y,z$. Lengths are in units of the initial torus edge, times in its light crossing time, and curvature in the inverse squared length unit. Use the action density

$$
\sqrt{-g}\left[\frac{R}{2}-\frac12\sum_I \nabla_\mu\phi^I\nabla^\mu\phi^I\right].
$$

Let $t\ge1$ be the area of each $y,z$ symmetry orbit in the corresponding area unit. Set

$$
ds^2=e^{2A(t,x)}(-dt^2+dx^2)+t(dy^2+dz^2).
$$

The scalar equations and the two first order metric equations are

$$
\phi_{tt}+\frac1t\phi_t-\phi_{xx}=0,\qquad
A_t=\frac t2\sum_I[(\phi^I_t)^2+(\phi^I_x)^2]-\frac1{4t},
\qquad A_x=t\sum_I\phi^I_t\phi^I_x .
$$

The wave equation follows from $\sqrt{-g}=te^{2A}$. It gives $\partial_x A_t=\partial_t A_x$ and

$$
A_{tt}-A_{xx}=\frac12\sum_I[(\phi^I_x)^2-(\phi^I_t)^2]+\frac1{4t^2}.
$$

The possibly nonzero Ricci entries computed from the metric are

$$
R_{tt}=-A_{tt}+A_{xx}+\frac1{2t^2}+\frac{A_t}{t},\quad
R_{xx}=A_{tt}-A_{xx}+\frac{A_t}{t},\quad R_{tx}=\frac{A_x}{t}.
$$

Substitution gives $R_{\mu\nu}=\sum_I\partial_\mu\phi^I\partial_\nu\phi^I$ in every component. The wave equations give $\nabla^\mu T_{\mu\nu}=0$ and conserved shift currents $\nabla^\mu\phi^I$. At $t=1$ take all fields and $A$ zero. One can integrate $A_t$ at each $x$ once the waves are known. The momentum equation then holds at every time by compatibility. In particular the period integral of $t\sum_I\phi^I_t\phi^I_x$ stays zero. The equations require no prescribed time-dependent source or instantaneous spatial average. The linear wave problem below and this quadrature define a regular solution on every finite interval $1\le t\le T$.

### Flat slices, nonuniform momentum

On each slice, $d\xi=e^A dx$ is proper longitudinal distance and the intrinsic metric is flat. The physical period in $\xi$ need not stay fixed. Put $n=e^{-A}\partial_t$, $e_{\hat x}=e^{-A}\partial_x$. Use the expansion tensor $\Theta=\tfrac12\mathcal L_n g_{\rm spatial}$ so the ADM convention here is $K=-\Theta$. Its longitudinal and transverse rates are

$$
\Theta_{\hat x}=e^{-A}A_t,\qquad H_\perp=\Theta_{\hat y}=\Theta_{\hat z}=e^{-A}/(2t).
$$

With $q_I=n\phi^I$, $g_I=e_{\hat x}\phi^I$, the local energy and momentum constraints read

$$
\rho=\frac12\sum_I(q_I^2+g_I^2)=2H_\perp\Theta_{\hat x}+H_\perp^2,\qquad
T_{n\hat x}=\sum_I q_Ig_I=-2\partial_\xi H_\perp .
$$

Thus the ADM momentum density is $j_{\hat x}=-T_{n\hat x}$. In notation with $X_x=-H_\perp$, the last equation for one field is $qg=2\partial_\xi X_x$. The longitudinal pressure is $\rho$, the transverse pressures are $\frac12\sum_I(q_I^2-g_I^2)$. Their difference is $\sum_I g_I^2$. All rates, fluxes and pressures here refer to the areal normal frame.

## 2. A blank station and two incoming waves

Use two fields, a clock $U=\ln t$ and a record field $w$. The clock itself contributes to gravity. Set

```math
h(x)=(1-25x^2)_+^4\quad(-1/2\le x\le1/2),
\qquad H_\sigma(x)=h(x)+\sigma h(x-1/2),
\quad w_t(1,x)=H_\sigma(x),
```

where $h$ is extended periodically, the subscript $+$ takes the positive part and $\sigma=\pm1$. The bumps are $C^3$ and their supports are disjoint. At launch $w_x=0$ and $H_\sigma^2$ is sign independent. Consequently $A_t$, all components of $\Theta$ and the full stress agree. The integrated shift charge of $w$ can differ. Equal stress does not specify all the conserved matter data.

The station at $x=1/4$ lies between the two supports. Reflection about it leaves $w_+$ even and $w_-$ odd, and $A$ even in both cases. Its constant-coordinate worldline is a geodesic since $A_x=0$ there. Before $t=1.05$ neither wave can reach it. A causal curve obeys $|dx/dt|\le1$ and the wave formula below has the same domain of dependence. The clock has $-\nabla U\cdot\nabla U=e^{-2A}/t^2>0$ throughout.

### A finite bound on the first overlap

Put $`\psi=\sqrt t\,w`$. Then $\psi_{tt}-\psi_{xx}=-\psi/(4t^2)$, with zero initial displacement and initial velocity $H_\sigma$. For $\tau=t-1$ the integral equation is

```math
\psi(t,x)=\frac12\int_{x-\tau}^{x+\tau} H_\sigma(r)\,dr
-\frac18\int_1^t s^{-2}\int_{x-(t-s)}^{x+(t-s)}\psi(s,r)\,dr\,ds .
```

Iteration converges on short intervals since the second term has sup norm operator bound $D^2/8$ for duration $D$. Restarting with the evolved data covers every finite interval. The same argument applies to spatial derivatives up to the initial regularity, with time derivatives supplied by the integral and wave equations.

For $D=0.26$ the sup norm satisfies $M\le D/(1-D^2/8)<0.263$. The second term is smaller than $0.003$ in absolute value. Its first $t$ and $x$ derivatives are each bounded by $E=DM/4<0.018$. Write $H_L,H_R$ for the two endpoint velocities in the first integral. Consequently

```math
P=\sqrt t\,w_t=\tfrac12(H_R+H_L)+\delta_t-\psi/(2t),
\qquad
G=\sqrt t\,w_x=\tfrac12(H_R-H_L)+\delta_x,\qquad
|\delta_t|,|\delta_x|\le E .
```

For example at $x=1/8$, $t=9/8$, the endpoints are $1,0$, giving $P>0.35$ and $G<-0.48$. This proves nonzero momentum density and anisotropic pressure on an open set, with spatially varying momentum by the zero period integral.

Now take the whole window

$$
|x-1/4|\le0.005,\qquad |t-5/4|\le0.005 .
$$

Timing the read by $U=\ln(5/4)$ with absolute clock error $0.003$ suffices. Both endpoints lie within $0.01$ of a peak. Each magnitude lies between $(1-25(0.01)^2)^4$ and $1$, with signs $1,\sigma$. The bounds above give

| Branch | $P$ | $G$ |
|---|---:|---:|
| $+$ | $>0.84$ | $\lvert G\rvert<0.024$ |
| $-$ | $\lvert P\rvert<0.16$ | $\lvert G\rvert>0.97$ |

The Ricci scalar is $R=e^{-2A}(-t^{-2}-w_t^2+w_x^2)$. Hence

$$
Z=1+\frac{R}{-\nabla U\cdot\nabla U}=t(G^2-P^2)
$$

is below $-0.8$ for plus and above $1.1$ for minus. Throughout the flight $A_t=(P^2+G^2)/2+1/(4t)<1.43$, using $|P|\le1+E+M/2$, $|G|\le1+E$. Thus $e^{-2A}/t^2\ge(1-2A)/t^2>0.15$. This proves the raw curvature bounds in the opening table. Opposite velocities cancel at the center for minus, producing a spatial gradient. For plus the gradients cancel and the time derivatives reinforce. The Ricci scalar sees precisely this difference.

The probe errors here and below are deterministic tolerances on the **stated observables**. They do not include a dynamical model of a probe, detector noise or its backreaction.

## 3. A lasting signal in the local clock rate

The two conserved charges are $\mu_+=\mu=512/1575$ and $\mu_-=0$, obtained by integrating $H_\sigma$ over one period. The common squared norm is $`Q=\int H_\sigma^2\,dx=131072/546975`$. All integrals below run over the unit coordinate period. Because $`(t\int w_t\,dx)'=0`$, write

```math
w=\mu_\sigma\ln t+t^{-1/2}u,\qquad \int u\,dx=0 .
```

The same transformed wave equation holds for $u$. Its energy obeys

$$
\mathcal E=\int \left(u_t^2+u_x^2+\frac{u^2}{4t^2}\right)dx,\qquad
\mathcal E(1)=e_\sigma=Q-\mu_\sigma^2,\qquad
\mathcal E'=-\int\frac{u^2}{2t^3}dx .
$$

Integration by parts gives the derivative. The smallest nonzero Fourier frequency is $2\pi$, so $\int u^2\le\int u_x^2/(4\pi^2)$. Integrating the energy loss using $\mathcal E\le e_\sigma$ gives $\mathcal E\ge(1-1/144)e_\sigma$ since $\pi>3$. By Cauchy and $2ab\le a^2+b^2$, $|\int u_tu|\le \mathcal E/(4\pi)$. It follows that

```math
W=t\int(w_t^2+w_x^2)dx
=\frac{\mu_\sigma^2}{t}+\mathcal E-\frac1t\int u_tu\,dx,\qquad
0.9e_\sigma\le W-\frac{\mu_\sigma^2}{t}\le1.1e_\sigma .
```

The clock field and the zero mode of $w$ give only logarithmic contributions to the coordinate mean $\bar A$,

$$
\bar A=\left(\frac14+\frac{\mu_\sigma^2}2\right)\ln t
+\frac12\int_1^t\left[W(s)-\frac{\mu_\sigma^2}s\right]ds .
$$

The total variation around a period is at least twice the oscillation. Therefore $`|A-\bar A|\le\frac12\int |A_x|\,dx\le W/4`$ by the momentum equation. For every $t\ge100$, $\ln(t)/t<0.05$ and $W/(4t)<0.001$. Pointwise, at **every** station,

$$
\frac{A_+}t < 0.05(1/4+\mu^2/2)+0.55(Q-\mu^2)+0.001<0.091,
$$

$$
\frac{A_-}t > 0.45(0.99)Q-0.001>0.105 .
$$

The station needs no spatial average to use these inequalities. It can form $t=e^U$ and $A=-\ln(t\sqrt{-\nabla U\cdot\nabla U})$ locally. An absolute error at most $0.006$ in $A/t$ permits the threshold $0.098$. The underlying rate can become exponentially small, so this is not a uniform tolerance on an unprocessed sensor. The record field itself satisfies $|w-\mu_\sigma\ln t|\le\sqrt{Q/t}$ by integrating $u_x$ from a zero of the mean-free continuous $u$. These late distinctions exploit the different conserved charges. They give no guarantee for encodings constrained to have identical charges.

## 4. One field, the same initial stress and even the same charge

For a stricter first-read comparison omit $U$, use $w$ alone, and replace $H_\sigma$ by

```math
H_\sigma^{\rm bal}(x)=h(x)+\sigma\,[h(x-1/2)-4h_c(x)],
\qquad h_c(x)=(1-400r^2)_+^4,
```

where $r$ is signed distance to $3/4$ on the unit circle. This last bump is a single compressed copy at $3/4$, with one quarter the original integral. All three interiors are disjoint. Squaring removes the sign, and the integral of the bracket vanishes. Thus the complete initial geometry, stress and total scalar shift charge are identical. This comparison changes the sign of two pulses jointly. It does not realize a switch acting solely on the sender at $1/2$.

The new support lies at least $0.445$ from the read window in $x$, beyond its backward cones of duration at most $0.255$. By the integral equation the record field there agrees exactly with the original $w$, even though the new global initial sup norm is larger. The same holds along the vertical segments back to launch, so the previous upper bound on $A_t$ still holds there after removing the positive clock contribution. Thus $e^{-2A}/t>0.19$. In this case

$$
R=\frac{e^{-2A}}t(G^2-P^2),\qquad
R_+<-0.13,\qquad R_->0.17 .
$$

Here $t$ is read from the symmetry orbit area, without a second matter clock. Reflection within the domain of dependence gives $w_-(t,1/4)=0$ throughout the read. Hence at that station the normal momentum $q=0$ exactly while $d_{\rm spatial}w\ne0$. This realizes the one-field state with a vanishing normal derivative and a nonzero spatial gradient on a compact Einstein solution. Away from the center the flux example at $(t,x)=(9/8,1/8)$ still applies. No late-time estimate from section 3 is needed or implied.

If smooth data are desired in this example, multiply each original bump on its defining interval by a smooth cutoff equal to one for $|x|\le0.1$ and zero for $|x|\ge0.2$, between zero and one elsewhere, with the same compression and translations as before. The endpoint estimates, disjoint supports, charge cancellation and reflection proof are unchanged. Use an even cutoff to preserve reflection.

## 5. One field can also carry the clock through the read

Return to the original two pulses. Omit $U$ and instead launch a single massless scalar

$$
\phi=4\ln t+w_\sigma .
$$

The metric now obeys the one-field equations of section 1. On the initial slice $A=0$ still, but the stress and the longitudinal expansion change at the sender since $(4+H_\sigma)^2$ depends on the sign. The reference and initially blank interval still agree. The gradient is timelike until at least $t=1.26$ because

```math
\sqrt t\,\phi_t\ge4/\sqrt{1.26}-1-E-M/2>2.4,
\qquad |\sqrt t\,\phi_x|\le1+E<1.018 .
```

Thus $\phi$ increases along every future timelike probe in this window. The stress in the areal normal frame generally has nonzero momentum and unequal pressures. In the rest frame of this timelike scalar it is isotropic. The one-field case therefore does not require intrinsic anisotropy in the matter rest frame.

Use a station remaining in $|x-1/4|\le0.005$ during the read. Holding fixed $x$ can require acceleration for this alternative. Trigger on $\phi=4\ln(5/4)$ with error at most $0.003$. The trigger occurs in $[1.22,1.255]$ for either bit.

* At $t=1.22$ the free integral covers at most one half of each bump. Therefore $|w|\le\mu/4+0.003$, and $4\ln(1.25/1.22)>\mu/4+0.006$.
* At $t=1.255$ the free integral for plus is nonnegative. For minus it vanishes at the center by reflection and has spatial derivative bounded by $1$. Hence $w\ge-0.005-0.003$ in either case, and $4\ln(1.255/1.25)>0.011$.

Both logarithm bounds follow from $\ln(b/a)\ge(b-a)/b$ for $b\ge a>0$. Throughout this enlarged window the endpoint magnitudes are at least $(1-25(0.035)^2)^4$. Thus for plus $P>0.73$ and $|G|<0.078$, while for minus $|P|<0.21$. A local combined read is

```math
L=\frac{\sqrt{-R}}{2H_\perp}=\sqrt{(4+\sqrt t\,P)^2-tG^2}.
```

The areal normal and transverse rate must be identified, for instance using the symmetry orbit area with $2H_\perp=\sqrt{-\nabla\ln t\cdot\nabla\ln t}$. A scalar clock reading alone does not give this rate. The bounds imply $L_+>4.79$, $L_-<4.24$. Threshold $4.5$ survives an error at most $0.25$ in $L$. Neither a forever timelike gradient nor the late two-field bounds have been assumed for this alternative.

## Reproduction and scope

Run `python check.py` with Python 3 and SymPy. [The check](check.py) constructs the Ricci tensor from the metric, substitutes both matter choices, and checks the numerical margins with rational inequalities. [The transcript](results.txt) rounds only the display. Existence, finite propagation and the late bounds use the analytic arguments above.

The example uses plane symmetry, classical fields, selected charges and a specified compact geometry. It demonstrates a local causal transfer from a relative matter sign to a geometric distinction within those assumptions. It does not select the gravity law, realize a finite measuring circuit, or establish a quantum measurement rule.
