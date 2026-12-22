[All studies](../../ORDER.md) · [Original source](../../collection/Winding/Clock.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How a timing error measures a change in the flow

[Overview](README.md) · [Physical field](Kinetic.md) · [Realization and failure](Switch.md) · [Gravity](Gravity.md) · [Survey](Survey.md)

**Start with the answer we want.** An observer uses a physical record of a past change to predict how long a comparable future change will take. Ask what evolution would make that procedure exact, what a discrepancy measures, and which measurements would let an observer test the result. No spatial coordinates are needed for the first step.

## 1. The exact error

Let $V(t)>0$ be the infinitesimal material volume carried by a smooth flow, with time $t$ along the flow. Suppose $\dot V>0$ on the interval in question. A conserved amount in that volume has density proportional to $1/V$. Take a hand whose unwrapped coordinate satisfies $\dot z=p=P/V$, for fixed nonzero $P$. Proportionality of the clock rate to density is a choice. An example is an angle with kinetic term $V\dot z^2/2$ and shift symmetry. In a conserved current one may also define $z$ as the integrated density along each flow line, which requires a physical integrator if it is to be stored.

Write $L=\sqrt V$, $L_0=L(t_0)$, and $t_\pm(u)$ for the times with $L=L_0e^{\pm u}$. The factor $e^{2s}$ is the same volume growth on either side of the present. The stored estimate and later elapsed time are

$$
 M=\frac{z(t_0)-z(t_-(s))}{p(t_0)},\qquad T=t_+(s)-t_0.
$$

**Why use this estimate?** Restrict the reader to one displacement $r$ and one current rate $p$ of the same sign. Require the estimate $E$ to be independent of affine hand calibration and covariant under time units. Thus $E(\lambda r,\lambda p)=E(r,p)$ and $E(r,p/k)=kE(r,p)$ for positive $\lambda,k$ after orienting the hand. The first rule reduces it to $f(r/p)$, the second gives $f(kx)=kf(x)$, and calibration on arbitrarily short intervals fixes $f(1)=1$. This selects $M$. The width labels the experiment. If the reader also uses the width as an independent input, an arbitrary dimensionless multiplier depending on width survives those two rules. Another clock, a stored table or a different record can change the inference.

Dividing past motion by the **present** rate weights earlier, faster motion more heavily. Changing integration variable to $u$ gives

```math
 M=\int_0^s\frac{L_0e^u}{\dot L(t_-(u))}\,du,\qquad
 T=\int_0^s\frac{L_0e^u}{\dot L(t_+(u))}\,du .
```

For three times differentiable $z$, define the Schwarzian derivative

```math
 S_z=\{z,t\}=\frac{\dddot z}{\dot z}-\frac32\left(\frac{\ddot z}{\dot z}\right)^2
 =-\dot\theta-\frac12\theta^2=-2\frac{\ddot L}{L},\qquad \theta=\dot V/V.
```

Integrate the derivative of $1/\dot L$ between paired times. This gives the central identity

```math
 \boxed{T-M=\frac12\int_0^s L_0e^u\!
 \int_{t_-(u)}^{t_+(u)}\frac{S_z(t)L(t)}{\dot L(t)^2}\,dt\,du.}
```

Everything multiplying $S_z$ is positive. If $\sqrt V$ accelerates throughout, the record overestimates the next duration. If it decelerates throughout, the record underestimates it. A change of sign allows cancellation. The identity describes a discrepancy after the future is observed. It supplies no oracle for the future.

**Converse.** Exact equality for every centre and admissible width on a connected expanding interval implies $\dot L(t_-)=\dot L(t_+)$ by differentiating in $s$. Any two times are paired about their geometric midpoint in $L$. Thus $\dot L$ is constant. Conversely an affine $L$ makes the integrands equal. Equivalently,

```math
 T=M\ \text{at all scales}
 \quad\Longleftrightarrow\quad V(t)=B(t-t_*)^2\ (t>t_*, B>0)
 \quad\Longleftrightarrow\quad S_z=0 .
```

In this case $`z=z_*-\mathrm{const}/(t-t_*)`$. An expanding flow with a nonconstant fractional linear hand in proper time gives the same result. The square root was forced by the weighting in this estimator. For a different law $p\propto V^{-\beta}$ with $\beta>0$, replace $V$ by $V^\beta$ throughout. The inferred scaling changes. Boundedness alone does not select the kinetic term or the estimator.

## 2. Test the same number with four readings

At four equally spaced proper times $t,t+h,t+2h,t+3h$ record $z_i$. For sufficiently smooth monotone readings,

$$
 \mathcal X=\frac{(z_2-z_0)(z_3-z_1)}{(z_1-z_0)(z_3-z_2)}
       =4-2 S_z(t)h^2+O(h^3).
$$

Substitution of the Taylor expansion through third order gives the coefficient. Equivalently remove the value, slope and second derivative by a fractional linear map at the first point. The normalized reading is then $\delta+S_z(t)\delta^3/6+O(\delta^4)$. The four factors from the map's denominators cancel exactly in the ratio. A single finite ratio of four proves nothing about other intervals. This invariance applies to the cross ratio. The finite estimate $M$ itself is invariant under affine changes of the hand, not arbitrary fractional linear changes.

Equal proper-time steps need an independent reference. Replacing time by $\tau$ changes the result by the chain rule $`\{z,\tau\}=\{z,t\}(dt/d\tau)^2+\{t,\tau\}`$. Repeated measurements with finite resolution must also control the growth of noise when dividing by $h^2$. See [Teplinsky on cross-ratio distortion](https://arxiv.org/abs/0710.2629) and [Ben Achour and Livine on Möbius symmetry in cosmology](https://arxiv.org/abs/2004.05841) for related established mathematics.

## 3. Specialize to homogeneous expansion

Put $V\propto a^3$, $x=\log(a/a_{\rm ref})$, $H=\dot a/a>0$, $F=1/H$ and $s=3d/2$. Then

```math
 M(x,d)=\int_0^d e^{3u}F(x-u)\,du,\qquad T(x,d)=\int_0^d F(x+u)\,du.
```

Differentiating in $d$ gives $F(x+d)=e^{3d}F(x-d)$ if equality holds identically. Thus $`F(x)=F_*e^{3x/2}`$. [Mirror.lean](../../collection/Winding/Mirror.lean) checks this direction and its converse for continuous positive $F$ on the real line, including the link to the conserved hand. The midpoint argument in §1 covers intervals.

This is the familiar pressureless expansion **scaling**. The result alone cannot tell which substances made it. For a doubling of $a$, the next duration is $2^{3/2}$ times the previous duration in this limit. A hand slowed by expansion supplies just that factor. A real hand with kinetic energy proportional to $a^{-6}$ can itself perturb the scaling.

**Why one window is dangerous.** At a chosen $d$ take $F=e^{3x/2}(1+\epsilon\cos\omega x)$. The difference vanishes for all centres if $`\int_0^d e^{3u/2}\sin(\omega u)\,du=0`$. This integral is positive at $\omega d=\pi$ and negative at $2\pi$, so a root exists. Small nonzero $\epsilon$ even allows strictly increasing $F$. A single width can hide a nonzero local signal.

**When two centres suffice.** Suppose $H^2=\sum_j c_j e^{-n_j x}$ with positive coefficients in a finite sum. With weights proportional to these terms, $(\log F)'=\langle n\rangle/2$ and $(\log F)''=-\mathrm{Var}(n)/2$. If two exponents differ, the slope is strictly decreasing. At fixed $d>0$ the derivative of $\log(T/M)$ is the later weighted mean of that slope minus the earlier weighted mean. It is strictly negative. Thus equality at two distinct centres for the same width forces a pure power and then $n=3$ by direct substitution.

For the [numerical reference](../../collection/Winding/proof.py), put $y=e^{-x}$ and $H^2=D^2=A+C y^3+R y^4$. At $d=\log 2$, $T/M=1$ exactly once, with centre $`13.525<y<13.55`$. This bracket uses the initial $Y=2y$ in [the calculation](../../collection/Winding/proof.txt). Locally,

$$
 S_z=-3\dot H-\tfrac92 H^2=\tfrac32 R y^4-\tfrac92 A.
$$

**The entire $C y^3$ term cancels.** The durations still depend on $C$. Radiation and a constant expansion term enter with opposite signs. The instantaneous zero need not be the centre where the integrated error vanishes. In a general homogeneous isotropic metric, assuming the Einstein equation with curvature index $k$ and total isotropic pressure $P_{\rm tot}$ excluding $\Lambda$,

$$
 S_z=12\pi G P_{\rm tot}-\tfrac32\Lambda+\frac{3k}{2a^2}.
$$

Substitute the two Friedmann equations to obtain this formula. It assumes the gravitational law. In the [actual field](Kinetic.md) the gradient pressure must be included once. At the specified coupling and $k=1$ it combines with the curvature term to leave $3\cos^2 q/(2a^2)$ plus the other terms. The rapidly oscillating pressure can be large even when $H/D$ is very close to one. The reference formula for $S_z$ is not a pointwise bound for that field.

## 4. From a single physical field to different observers

Use the traceless current $A^0_\mu=-i X^\dagger\partial_\mu X$ of the [matrix field](Kinetic.md). The field equation gives $\nabla^\mu A^0_\mu=0$. For a **constant** traceless Hermitian matrix $B$ take $j^\mu=\tau(B(A^0)^\mu)$. Where this is future timelike put $p=\sqrt{-j^2}$, $u=j/p$. Conservation gives $\dot p=-\theta p$ along $u$, with $\theta=\nabla_\mu u^\mu$. A reading $z$ with $\dot z=p$ obeys §1 for an infinitesimal volume carried by this flow, whenever it is expanding. The derivative identity for $S_z$ needs no expansion sign. No global gradient representation is required.

Commuting the two derivatives of $u$ gives
$\dot\theta=\nabla_\mu a^\mu-(\nabla_\mu u^\nu)(\nabla_\nu u^\mu)-\mathrm{Ric}(u,u)$
for acceleration $a^\mu=u^\nu\nabla_\nu u^\mu$. Splitting the projected derivative into its trace, symmetric traceless shear and antisymmetric rotation gives the Raychaudhuri equation. Hence

$$
 \boxed{\mathrm{Ric}(u,u)=S_z+\theta^2/6
 -\sigma_{ab}\sigma^{ab}+\omega_{ab}\omega^{ab}+\nabla_\mu a^\mu.}
$$

The squares use full contractions. The last term is the spacetime divergence. Independent measurements of neighboring flow lines are essential. A timing error alone cannot separate these contributions.

**Why a single field can supply all directions algebraically.** At an event consider the Gram matrix $K_{\mu\nu}=\tau(A^0_\mu A^0_\nu)$. In the winding solution its time entry is $`\dot q^2+\sin^2 q\,\dot r^2`$, the mixed entries vanish, and the spatial block is $`\sin^2 q\,\gamma`$. When both blocks have full rank, set $B=(K^{-1})^{\mu\nu}u_\nu A^0_\mu$ **at that event** and then hold it fixed on a neighborhood. This gives the desired covector there and a conserved projection nearby. It does not require replacing one gravitating field with another. It does require a metric, access to field components and calibrated units. The construction proves availability of mathematical projections, not simultaneous physical readout of all of them.

**Check the actual winding hand.** For constant $r$, $\dot q>0$ and a fixed spatial point $x_0$, choose $B=iJ(x_0)$. Let $f=-\tau(J(x_0)J(x))=\cos d_\gamma(x_0,x)$. Then $j^0=\dot q f$ and $`j^i=-\sin q\cos q\,\nabla_\gamma^i f/a^2`$. Since $\Delta_\gamma f=-3f$ the spatial divergence balances the torque on $q$. At $x_0$ the flow is comoving, yet its neighbors give $\theta=3(H+b)$ with $b=\sin q\cos q/(a^2\dot q)$. Thus $q$ at the point reads this projected flow. For the **cosmic** volume use

```math
 -3\dot H-\tfrac92 H^2=\{q,t\}+3\dot b+9Hb+\tfrac92 b^2.
```

Even at the summit $b=0$ its derivative can survive. In the branch with $P_r\ne0$ the constant projection $\mathrm{diag}(I_2,-I_2)$ instead gives the homogeneous rate $`|\sin^2 q\,\dot r|`$ after orienting its sign. This last rate requires integration and generally differs from $\dot r$. The opposite block rotations in [the control](Kinetic.md) also give a free homogeneous angular hand. The [switch](Switch.md) quantifies the small finite-window error for the torqued hand, without substituting a homogeneous current for it.

**How many comparisons?** In an orthonormal frame, for $u=(1,v)/\sqrt{1-|v|^2}$ multiply each curvature reading by $1-|v|^2$. The result is quadratic in three velocity components. Use $v=0$, the six $\pm h e_i$ and three $h(e_i+e_j)$ for $`i<j`$, with $`0<h<1/\sqrt2`$. Sums and differences isolate all ten coefficients. Keeping only differences from rest loses precisely a multiple of the metric. [Focus.lean](../../collection/Winding/Focus.lean) checks the reconstruction, the derivative identity and the algebraic correction given Raychaudhuri. The Ricci tensor is only the trace part of curvature. Free tidal information in the Weyl tensor is not recovered. [The gravity argument](Gravity.md) asks what law would relate these readings to independently measured matter.

## 5. A quantum consistency check

For an isolated quantum rotor in a supplied classical volume, take $\widehat H(t)=\widehat L^2/(2\kappa V(t))$ with fixed angular momentum operator. The Hamiltonians commute. On every angular momentum eigenstate, and hence on the whole rotor space,

```math
 U(t_0,t_-)=\exp\!\left[-\frac{i}{\hbar}\widehat H(t_0)M\right],\qquad
 M=\int_{t_-}^{t_0}V(t_0)/V(t)\,dt .
```

The same number is the elapsed time that would reproduce the past unitary at the **frozen present** Hamiltonian. Under the matching law this number equals a future proper duration. The actual future unitary uses its own changing Hamiltonian. Periodic phases can alias, and an energy eigenstate alone gives no readable relative phase. See the earlier [rotor analysis](../Return-Field/Rotor.md). This is a consistency check for one sector. The full winding field, metric and reader have not been jointly quantized.
