# When the clock moves toward its echo

[Source and initial data](MixedSignal.md) · [Metric constraints](TensorBody.md) · [Radial dynamics](RadialEnergy.md) · [Arithmetic](Radar.py) · [Output](Radar.txt)

A falling clock sends a light pulse away from a spherical source. A second falling clock reflects it immediately. The sender counts its own ticks until the pulse returns. The two clocks never have to agree on the time.

**[P] A conditional prediction.** In the mixed model of [MixedSignal](MixedSignal.md) the loading with $z=+1$ increases the leading rate contribution by about $0.884$ in normalized units for negligible launch recoil. The sender moves towards the returning light. That changes the result by about $-1.095$. **The echo arrives early.** Only the sum is an invariant observable. The net timing effect survives finite recoil in the test-body model.

Let $z=\pm1$ be the source sign, $\sigma$ the scalar share of weak Newton attraction and $\beta_N=\sqrt{4\pi G}$. Let $\delta\tau$ be the first variation of proper time between launch and return, per unit loading of the signed displacement in MixedSignal. For every launch recoil speed $0\le u\le 1/10$ and the calibrated experiment below,

```math
 \boxed{-\frac{z\,\delta\tau}{\beta_N}=\sigma C(\sigma,u),\qquad
                0.17560<C(\sigma,u)<0.211573.} \tag{1}
```

For $\sigma>0$ at $u=0$ the coefficient differs from $3/(8\sqrt\pi)$ by less than $10^{-6}$. The endpoint $\sigma=0$ gives exactly zero spherical exterior response in this linear model. The coefficient can depend weakly on $\sigma$ through the background and the actual evolution. The bounds are uniform.

These are ideal point clocks and a null pulse in a prescribed linear response of a constrained gravitational system. The momentum transfers at launch, reflection and absorption obey local conservation. The devices and pulse do not source their own fields in this approximation. Equation (1) gives a derivative, with no claim about resolving the effect in a real apparatus. For related plane-wave timing calculations see [Błaut, sections 3 and 4](https://arxiv.org/pdf/1901.09956). Here the radial falloff matters even in the flat comparison.

## 1. Specify the experiment before choosing a sign

Use $c=1$, the period units and the $j=0$ body of [TensorBody](TensorBody.md), $R=0.1$, $k=10^{-32}$. Use the signed material data of [MixedSignal, sections 1–2](MixedSignal.md), multiplied by a small loading parameter. The initial scalar perturbation and velocity vanish. Derivatives are taken at zero loading. No extra central mass is introduced. The preparation includes a fixed timing relation between the start of material motion and launch. The unknown sign is not sent to the launcher.

Use the static optical coordinate $x$, with $x(1)=1$, $dr/dx=c_0=e^{\nu-\Lambda}$. The unperturbed radial metric in physical units is $e^{2A}(-dt^2+dx^2)$ with $A=\nu+s$, $s=\beta\varphi$, $`\beta=\sqrt\sigma\,\beta_N`$. Launch from rest at $r=1$ on the initial slice. The wave has yet to arrive. Immediately afterwards the sender is in free fall with $dx/dt=-u$. Write $X(t)$ for its background trajectory. Set

```math
 T_*=\tfrac54,\qquad T=T_* /(1+u),\qquad
 t_m=\tfrac12[T+X(T)-1].
```

Choose the freely falling reflector to cross the outgoing ray $x=1+t$ at $t_m$ in the unloaded experiment. For example give it zero velocity there and integrate its geodesic back to launch. Then the return ray $x=1+2t_m-t$ reaches $X(T)$ exactly at $T$. This prescription uses the background as a calibration. No coordinate time is read out during the signed experiment.

The sender's background speed obeys $\dot v=-(1-v^2)A_x$, $v=\dot X$. On $r\ge0.8$ we have
$$
 |A|, |A_x|, |1-c_0|, |dc_0/dr|< k,\qquad |A_{xx}|<2k .
$$
Indeed $h',\nu'+s'\le 0.35 kR/r^2$ and $|\nu'-\Lambda'|\le kR/r^2$ in [TensorBody](TensorBody.md), with primes denoting $r$ derivatives. Both $h'$ and $\nu'$ are constant fluxes divided by $r^2 c_0$ outside. Thus $|v+u|<2k$ and $|X(t)-(1-ut)|<3k$ up to $T$. Both trajectories stay in this region. The outgoing leg and the reflector before reflection are outside the wavefront from $r=R$ by finite propagation, as shown also by the exterior equation below. The exterior lapse there is unchanged. Thus the turning event has zero variation.

**Kinematics of a pulse.** In the initial rest frame a sender of mass $M$ emits outward local energy $E=Mu/(1+u)$, leaving four-momentum $(M-E,-E)$ with invariant mass $M\sqrt{(1-u)/(1+u)}$. Assume the emitter carries a store for this mass change. At the reflector, in its instantaneous rest frame let $e$ be the actual incident energy. A freely recoiling reflector of rest mass $N$ can return energy $e'=eN/(N+2e)$ backwards. The remaining four-momentum $(N+e-e',e+e')$ has mass $N$. At reception the pulse adds its local four-momentum to the sender and increases its mass. For sender rest mass $m$ just before arrival and received energy $e_r$ in that frame, the new mass squared is $m^2+2me_r$. This last transfer occurs at the end of the interval. The pulse energy can change between events. All three balances are local. Test scaling allows all energies and masses to decrease together while keeping recoil speeds fixed. $u=0$ denotes the limit of negligible pulse energy compared with sender mass.

## 2. Follow both the light and the sender

For $\sigma>0$ divide all first variations by $\beta_N\sigma$, retaining the sign in the scalar solution $w=f/\sqrt\sigma$ of MixedSignal. Write $\epsilon$ for the loading times $\beta_N\sigma$. To first order the radial metric is $-e^{2l}dt^2+e^{2n}dx^2$ with

```math
 \begin{aligned}
 l&=A+\epsilon(P-D),\qquad n=A+\epsilon P,\\
 P&=(1+a_T r h')w,\qquad a_T=1-\sigma,\\
 D(t,r)&=2a_T\int_r^\infty [1+y(\nu'-\Lambda')] h'(y)w(t,y)\,dy .
 \end{aligned} \tag{2}
```

Here $P$ denotes a metric coefficient. We write $P_0$ for the source profile called $P$ in [TwoShell](TwoShell.md). Equation (2) follows from (6) and (10) of TensorBody, including the induced Einstein lapse and radial metric. Only $D$ affects the optical coordinate speed of a null ray.

Write $\eta$ for the variation of the sender position at fixed $t$ and $\rho=\mathrm{atanh}(e^{n-l}dx/dt)$ for its local rapidity. Put $H=1-v^2$, $B=e^A\sqrt H$, and $`Y=\partial_\epsilon\rho|_0-P`$. All unmarked functions on the trajectory are evaluated at $(t,X(t))$. The radial geodesic equation is $\dot\rho=-e^{l-n}l_x-e^{n-l}(dx/dt)n_t$, obtained directly by differentiating the unit velocity in the local orthonormal frame. Thus

```math
 \begin{aligned}
 \dot\eta &= H(Y+P)-vD,\\
 \dot Y &= -A_{xx}\eta -(1+v)(P_t+P_x)+D_x+A_xD ,
 \qquad \eta(0)=Y(0)=0 .
 \end{aligned} \tag{3}
```

The return ray satisfies $dx/dt=-1+\epsilon D$. Put $`I_D=\int_{t_m}^T D(t,1+2t_m-t)\,dt`$ using optical coordinates. The normalized arrival shift is $(I_D-\eta(T))/(1+v(T))$.

For the proper time integral the variation of the path at fixed endpoints in coordinate time gives the boundary term $-Bv\eta/H$ at reception, by stationarity on the background geodesic. The direct metric change contributes $`\int_0^T B(P-D/H)\,dt`$. Add $B(T)$ times the arrival shift. The two endpoint terms in $\eta$ give $-B(T)\eta(T)/H(T)$. Now $\dot B/B=\dot H/H=2v A_x$ along the background. Using (3) gives the exact linear response

```math
 \boxed{\frac{\delta\tau}{\beta_N\sigma}
 =\frac{B(T)}{1+v(T)}I_D
   -\int_0^T B\left(Y+\frac{D}{1+v}\right)dt .} \tag{4}
```

The direct term $P$ has cancelled. Its outgoing derivative in (3) remains. A plane profile $P(t-x)$ with $A=D=0$ gives zero in this geometry for every recoil speed if the reflector and outward leg are undisturbed. A spreading spherical wave has a different derivative. The observable is proper time between two intersections fixed by physical initial data and local emission and reflection rules. Changes of coordinates also transform the initial data and the endpoints.

## 3. Control the derivative that survived cancellation

The needed trace is on a moving timelike path. The estimate of the integrated field on fixed shells in MixedSignal would not by itself justify differentiating a wave at a point.

Write $q=r w$ and $q_0(t,r)=r g(t,r)$ for the flat comparison with zero initial wave in MixedSignal. There the scalar error $w-g$ has zero data and forcing less than $2\cdot10^{-7}$ in the scalar stiffness dual norm. The sine propagator from this dual norm to the kinetic Hilbert norm is bounded by one. For frequency $\omega$ the factor $1/\omega$ is already in the input norm. Hence at every $`t\le T_*`$,

```math
 \|w-g\|_{L^2(d^3x)}\le 2.5\cdot10^{-7},\qquad
 \|q-q_0\|_{L^2(dx)}<10^{-7}.
```

Here $d^3x$ is the reference volume $4\pi r^2dr$, while $dx=dr/c_0$ in the second norm. The kinetic weight in the first estimate before dropping it is exactly $1/c_0$. Also $`\|\partial_r q_0\|_{L^2(dr)}\le10^9/\sqrt{4\pi}`$ by radial integration by parts and the gradient bound in MixedSignal. Its support ends at $1.30$. Thus $`\|q\|_{L^2(dx)}\le B_0=10^9`$, using $`\|g\|_{L^2(d^3x)}\le 1.30\|\nabla g\|/\sqrt2`$.

In the exterior the linear scalar equation becomes

```math
 q_{tt}-q_{xx}+\mathcal V q=0,\qquad
 \mathcal V=\frac{c_0\,dc_0/dr}{r}
 -2a_T\sigma c_0^2[1+r(\nu'-\Lambda')] (h')^2 . \tag{5}
```

Indeed the Einstein-frame radial wave operator on $f$ gives
$f_{tt}-r^{-2}\partial_x(r^2 f_x)=c_0\varphi'\partial_x(\delta\nu-\delta\Lambda)$, because $r^2 c_0\varphi'$ is constant there. Insert (2). This local equation and zero initial exterior data give the front statement in section 1. On $r\ge0.8$, $|\mathcal V|< k$.

Let $J=q_t+q_x$. On that exterior region an incoming characteristic only sees larger radii in the past, so

```math
 J(t,x)=-\int_0^t(\mathcal V q)(p,x+t-p)\,dp,\qquad
 \|J(t,\cdot)\|_{L^2(dx)}\le T kB_0.
```

The norm here is restricted to $r\ge0.8$. On the moving sender $1\pm v\ge0.89$. Cauchy–Schwarz after changing variable from $t$ to $X(t)+t-p$ therefore gives $`\int_0^T|J(t,X(t))|dt\le\sqrt{T/0.89}\,T k B_0`$. Along outgoing rays use

```math
 q(t,X(t))=q(T,X(t)+T-t)-\int_t^T J(p,X(t)+p-t)\,dp.
```

Changing variable now with Jacobian $1-v$, the second term has time $L^1$ norm at most $`\sqrt{T/0.89}\,T^2 kB_0`$. In the first term replacing $q$ with $q_0$ costs below $1.5\cdot10^{-7}$ in that norm. Its radius differs from $1+T-(1+u)t$ by less than $10k$ using $dr/dx=c_0$ and the trajectory bound. This replacement costs less than $20k B_0$. To see it, integrate $|\partial_r q_0|$ over the interval of radius $10k$ about the target, interchange the integrations and use the derivative bound and support above. The target sweeps at speed $1+u$. Since the comparison is outgoing outside its source,

```math
 \int_0^T |q(t,X(t))-g((1+u)t,1)|dt <2\cdot10^{-7}. \tag{6}
```

This use of the terminal slice controls the moving trace without a uniform derivative estimate for $w-g$. It also justifies the formulas by limits of regular solutions. On smooth data the characteristic equations are pointwise identities. The displayed estimates control the linear readout on the energy solution, including the term $J$ in (3).

Write $a=(1+u)t$, $r_0=1-ut$, $\alpha=\sqrt{1-u^2}$. Norms $`\|\cdot\|_1`$ here integrate absolute values along the sender up to $T$.

From (2) and the spatial norm of $q$, $\sup_{r\ge0.8}|D|<10 kB_0$ by Cauchy–Schwarz with weight $r^{-3}$. The path norm of $q$ is at most $2B_0$ by the terminal slice. Thus $`\|P\|_1<5B_0`$ and $`\|D_x\|_1<10 kB_0`$ by differentiation of the lower limit.

Put $L_0=1+a_T r h'$. Then

```math
 P_t+P_x=L_0 J/r + [(L_0)_x/r-L_0c_0/r^2]q .
```

We have $`|L_0-1|<k`$, $`|(L_0)_x|<2k`$ using the flux identity. Equation (6), $|r(X)-r_0|<5k$ and $r,r_0>0.8$ give

```math
 \left\|P_t+P_x+\frac{g(a,1)}{r_0^2}\right\|_1<4\cdot10^{-7}.
```

The trace replacement costs at most $2\cdot10^{-7}/0.8^2$. All the factors proportional to $k$ here together cost below $10^{12}k$.

Set $\dot Y_0=(1-u)g(a,1)/r_0^2$, $Y_0(0)=0$. By (3), $|Y|\le 2\cdot10^{10}$ and $|\eta|\le 4\cdot10^{10}$. For example impose these bounds up to a first exit. The $L^1$ norm of $P_t+P_x$ is below $5B_0$. The first bound improves to $2(5B_0)+10^{-15}$ and the second to $2T\cdot10^{10}+5B_0+10^{-15}$. Consequently $`\|\dot Y-\dot Y_0\|_1<5\cdot10^{-7}`$, using $1+v\le1.11$. In (4) replacing $B$ by $\alpha$ costs at most $5k T\sup|Y|$. The terms in $D$ together cost less than $100 k B_0$.

Integration of (4) and the change of variable to $a$ now yield

```math
 \left|\frac{\delta\tau}{\beta_N\sigma}
  +\alpha(1-u)\int_0^{T_*}
       \frac{(T_*-a)g(a,1)}{[1+u(1-a)]^2}\,da\right| <10^{-6}. \tag{7}
```

This small error controls the specified linearized mixed background, the motion, constraints and scalar comparison. Finite loading and experimental systematics require separate error estimates.

## 4. Why the surviving integral has one sign

Retain the startup transient. For $\Omega=2\pi$, the comparison wave has source $z(3P_0+\Delta P_0/\Omega^2)\cos(\Omega t)$ and zero data. Here $`P_0=\sqrt\pi\,\Omega^2 W/2`$ with $W$ a nonnegative normalized spherical density supported in radius $1/20$. Define the sign-corrected primitive $`F(a)=z\int_0^a g(p,1)\,dp`$. With $d=|\mathbf e-\mathbf y|$, $|\mathbf e|=1$, the retarded solution gives

```math
 F(a)=\int\frac{P_0(\mathbf y)}{4\pi d}
 \left[\frac{2\sin(\Omega(a-d))}{\Omega}\,{\bf 1}_{a\ge d}
           +\frac{\delta(a-d)}{\Omega^2}\right]d^3y. \tag{8}
```

To verify this, integrate the retarded cosine in time and move the spatial Laplacian onto the radial kernel. Away from $d=0$, $\Delta[K(a-d)/d]=K''(a-d)/d$. The derivative jump of the truncated sine supplies the delta term. This term would be missed by discarding the turn-on wave. On $`0\le a\le T_*`$, $F$ vanishes before $0.95$ and is nonnegative, since $0\le a-d\le 0.30$ wherever the truncated sine contributes.

Integration to $`T_*`$ gives

```math
 \int_0^{T_*}F(a)\,da
 =\int\frac{P_0(\mathbf y)}{4\pi d\,\Omega^2}
              [3-2\cos(\Omega(T_*-d))]\,d^3y
 =\frac{3}{8\sqrt\pi}.
```

For a shell of radius $p$ the angular average of $K(d)/d$ is $`\int_{1-p}^{1+p}K(d)\,dd/(2p)`$. The cosine term vanishes by oddness about $d=1$ for this choice of return. Only normalization and spherical symmetry enter the last equality. The error estimate (6) still uses the particular source of MixedSignal.

Integrate (7) by parts. The negative of the sign-corrected leading reading is the integral of $F$ against the weight

```math
 \frac{\alpha(1-u)}{L^2}\left(1-\frac{2u(T_*-a)}{L}\right),
 \qquad L=1+u(1-a).
```

For $0.95\le a\le1.25$, $1-u/4\le L\le1+u/20$. The weight is at most one by $1-u\le(1-u/4)^2$. It exceeds $0.83$ by substituting $\alpha>0.994$, $L\le1.005$, $L\ge0.975$, $`2u(T_*-a)\le0.06`$. Equations (7)–(8) prove (1). At $\sigma=0$ the material perturbation produces no exterior metric change by (6) of TensorBody, and no direct scalar coupling remains.

For negligible recoil the nominal fixed-coordinate rate integral at radius one is $`F(T_*)=\sqrt\pi\,\mathrm{sinc}^6(\Omega/120)/2`$ using the six-shell density of TwoShell and $\mathrm{sinc}(x)=\sin(x)/x$. At leading order the displacement shortens the coordinate interval by this entire contribution plus $3/(8\sqrt\pi)$. In a different coordinate system the split can differ. The normalized effect in (1) refers to a **full round trip**. A radar distance defined as half the elapsed proper time carries half the response.

## 5. A ratio without a known signal strength

In two runs change the unloaded reflection geometry so that the effective time $(1+u)T$ is first $U_1=7/6$ and then $U_2=5/4$. Keep the source and clock calibration fixed. The proof above works with $`T_*`$ replaced by any $U\in[1.06,1.25]$ in the protocol and comparison integral. All upper bounds on duration still apply. The sine term in (8) stays nonnegative and the whole startup front has reached radius one. The angular average now gives a cosine term. For the six-shell density the leading coefficient at zero recoil is

$$
 C_0(U)=\frac{3-2 S\cos(\Omega(U-1))}{8\sqrt\pi},
 \qquad S=\mathrm{sinc}^6(\Omega/120).
$$

Indeed the shell average at radius $p$ multiplies the cosine by $\mathrm{sinc}(\Omega p)$. Averaging again over $W$ gives its radial Fourier transform at $\Omega$. Each of the six convolved uniform shells contributes one factor $\mathrm{sinc}(\Omega/120)$. The positive weight proof gives $`0.83 C_0(U)-10^{-6}<C(\sigma,u;U)<C_0(U)+10^{-6}`$.

For a nonzero scalar fraction, divide the earlier odd timing slope by the later one. At negligible recoil, understood as the $u=0$ limit, the full mixed ratio obeys

$$
 \boxed{0.66757<\frac{\delta\tau_1}{\delta\tau_2}<0.66759.}
$$

The leading ratio is $1-S/3$. Both $\beta_N\sigma$ and a common multiplicative gain cancel. A looser check survives independently varying recoil speeds up to $0.1$ and effective times anywhere in $[U_i-0.001,U_i]$. Since $0\le C_0'(U)\le\sqrt\pi/2$ here, that ratio lies between $0.55$ and $0.81$. The one-sided intervals keep the later return within the duration covered by MixedSignal. At zero coupling there is no ratio. Dividing two tiny signals does not repair inadequate sensitivity or remove additive errors.

## 6. Checks and limits

[Radar.py](Radar.py) checks rational margins and mass balances, and numerically propagates the flat comparison independently of the positivity argument. It uses the axial projection of the six-shell source to integrate the full retarded charge, differentiates the causal convolution including its boundary term and integrates the coordinate acceleration directly. For a check in the same coordinate frame the acceleration per unit perturbation in the flat comparison is

```math
 (1-u^2)\left[\frac{(1+u)\,\partial_a g(a,1)}{r_0}
                    +\frac{g(a,1)}{r_0^2}\right].
```

The script also drops the spreading factor and checks cancellation for a longitudinal plane profile. See the [two resolutions](Radar.txt). The numerical agreement checks the signs and the control calculation. The enclosure in (1) comes from the inequalities.

A proposed test would alternate the two material displacements, compare the sender's own return intervals, and estimate the odd slope by approaching zero loading at fixed recoil. An absolute comparison requires an independently calibrated scalar fraction, timing, source motion and receiver. The ratio in section 5 needs no calibration of the nonzero fraction itself. The predicted slope is negative for positive fraction and is bounded by (1). An incompatible slope after bounding all uncertainties would reject that joint model. At zero fraction the prediction is zero, so this test supplies no universal lower bound on an observable effect. For the conditional weak-source cap $\sigma\le1/80000$ of [MixedSignal, section 5](MixedSignal.md), the normalized magnitude is below $2.65\cdot10^{-6}$. The actual time variation has the extra factor $\beta_N$.

A short freely propagating pulse differs from a reference stored in a closed apparatus throughout the run. At nonzero recoil light transports energy over a macroscopic distance in the chosen units and leaves changed masses and momenta at the endpoints. The [sealed-cell bound](Sealed.md) assumes different histories. This paper supplies no quantum state of the pulse, model of an internal switch, readout noise analysis, finite receiver self-gravity or microscopic clock. It establishes a classical relational measurement in an assumed theory. No experimental outcomes are used.
