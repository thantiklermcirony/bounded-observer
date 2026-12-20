# What a receiver gives back to the field

[Metric constraints](TensorBody.md) · [Radial energy](RadialEnergy.md) · [Mixed timing signal](MixedSignal.md) · [Reference](Reference.md) · [Checks](Reciprocal.py) · [Output](Reciprocal.txt)

Can a receiver feel a wave without being able to send one back? In the radial model, the same combination of energy and stresses that measures the incident signal also forces the coupled field. The formula includes an integral over enclosed energy. Forgetting this term can even turn a nonlocal reading into a purely local one.

**[P] Reciprocity under prescribed stress histories.** In the quadratic radial theory of [RadialEnergy](RadialEnergy.md), vary a conserved exterior test stress against the physical metric **before** solving the constraints. Its source in the reduced equations is the adjoint of the incident metric read, with explicit density (5) below. Radial light has no local term but enters the enclosed energy. A pressure distribution connecting the two annuli can attain the bounds on signal and variance in [MixedSignal](MixedSignal.md) with a different implementation.

This is an exterior source calculation to first order about zero apparatus loading. We give both the general stress rule and a classical material action realizing a specific smooth control on the background. Quantum coherence of the switch and a rest configuration including its full gravitational loading remain open.

## 1. Which energy is conserved?

Take the static background, coordinates and conventions of [TensorBody](TensorBody.md). Write

$$
 F=e^{-2\Lambda},\quad L=e^{\nu+\Lambda},\quad dV=4\pi r^2dr,\quad
 S=\varphi',\quad K=4\pi G(1-\sigma),\quad a_T=1-\sigma,\quad KS=a_T\beta h'.
$$

Use a spherical stress or the rotational average for its coupling to the spherical mode only. Multiply its physical orthonormal components by $e^{4s}$ to obtain the Einstein-frame energy $E$, **outward** flux $J$, radial pressure $P$ and each tangential pressure $Q$. Define $\tau=-E+P+2Q$. These may be signed differences. Assume smooth histories supported on an annulus $r_0\le r\le r_1$ with $r_0>R$, initially working with no spatial boundary terms. Section 4 treats shells.

Physical stress conservation becomes $`\nabla_\mu T^\mu{}_\alpha=\tau\partial_\alpha s`$ in the Einstein metric. This follows by substituting $\widetilde g=e^{2s}g$ in the divergence and using $`T^\mu{}_\alpha=e^{4s}\widetilde T^\mu{}_\alpha`$. In components,

$$
 \partial_t(L r^2 E)+\partial_r(e^{2\nu}r^2 J)=0,\qquad
 e^{\Lambda-\nu}\dot J+P'+\nu'(E+P)+2(P-Q)/r=\tau s'. \tag{1}
$$

In particular $`E_{<}(r)=\int_0^r L E\,dV`$ obeys $\dot E_{<}(r)=-4\pi r^2 e^{2\nu}J$. A difference that vanishes before launch has zero total signed energy on every slice. Energy transferred off a tag must appear somewhere else.

For a field variation $f$, fractional lapse $n=\delta\nu$ and radial stretch $\ell=\delta\Lambda$, include also $\chi=e^{-\nu-\Lambda}\delta g_{tr}$ and angular stretch $p_\Omega=\delta g_{\theta\theta}/(2r^2)$. The physical metric variation of the action is half its contraction with the stress in physical volume. Its linear functional is

```math
 B_T=\int dt\,dV\,L[-E n+J\chi+P\ell+2Q p_\Omega+\beta\tau f]. \tag{2}
```

This sign convention gives a negative proper-time action for a resting mass. Under a pure change of coordinates the original contraction integrates to a boundary term by conservation. Assume those boundary terms cancel between histories or the gauge transformation vanishes at the endpoints. An unbalanced endpoint needs a separate contribution. In polar areal gauge $\chi=p_\Omega=0$. Equation (1) will recover the omitted shift equation.

## 2. Solve the constraints with the test present

Write $U=(f,x,y)$ as in RadialEnergy. Include a small amplitude $\epsilon$ multiplying the receiver stress. At quadratic order in perturbations and loading the relevant action is the unconstrained second variation plus $\epsilon B_T$ and terms independent of the wave. The test stress is fixed at the background for this coefficient. Its changes induced by the wave would first enter at order $\epsilon U^2$ in the action. If a loaded receiver is part of the background one must redo this expansion.

Denote the two radial metric variables by $H=(n,\ell)$. Write their linear constraint solution $H_U+\epsilon H_T$. The incident solution $H_U$ is fixed by TensorBody (6) and (10), whose exterior formulas reduce to

```math
 \ell_U=KrSf,\qquad n_U'= \ell_U/(rF)+KrSf',\qquad
 n_U=\ell_U-2a_T\beta\int_r^\infty h'(u) f(u)/F(u)\,du . \tag{3}
```

We use $1+r(\nu'-\Lambda')=1/F$ outside the body. It follows by subtracting the two static radial metric equations. Also $r^2LFS$ is constant there. These formulas hold for trial displacements and scalar profiles, before imposing the wave evolution.

Hold $U$ fixed. The added mass aspect $q=\delta\mu_T$ solves $q'+(L'/L)q=Kr^2 E$, by the linearized Hamiltonian constraint. It vanishes inside the annulus's inner radius. The pressure equation adds $KrP/F$ to the lapse gradient. Thus on the exterior,

$$
 q=\frac{K}{4\pi L}E_{<},\qquad
 \ell_T=\frac{q}{rF},\qquad
 n_T'=\frac{\ell_T}{rF}+\frac{Kr}{F}P,\qquad n_T(\infty)=0 . \tag{4}
$$

Inside the body $\ell_T=0$ and $n_T$ is spatially constant. In particular $`\dot q=-Kr^2e^{\nu-\Lambda}J=Kr^2 T^r{}_t`$, the added momentum constraint. Regular centre and fixed time normalization exclude a free mass and a free constant in the lapse. The angular equation on solutions follows from the divergence identity with (1), as in RadialEnergy. At $K=0$ keep the flat Einstein metric fixed.

Let $B_T(U,H)$ stand for (2) in this gauge. At fixed $U$ the original quadratic action is stationary in $H$ at $H_U$. Its metric Hessian applied to $H_T$ is the negative of the metric part of $B_T$ by (4). Expansion at $H_U$ gives

$$
 S_{\rm red}
 =S_{\rm radial}(U)+\epsilon B_T(U,H_U)
                 +\tfrac12\epsilon^2 B_T(0,H_T)
$$

up to other terms independent of $U$. In particular the term linear in both histories has **no factor one half**. The last displayed term may matter for the reference phase. It is independent of the incident sign at this order.

## 3. Read and drive with the same function

Substitute (3) in (2) and exchange the radial integrations. The mixed action is $`\beta\int dt\,dV\,W f`$ per unit loading, with

$$
 \boxed{W=L[\tau+a_T r h'(P-E)]
      +\frac{2a_T h'}{4\pi r^2 F}E_{<}.} \tag{5}
$$

At $\sigma=0$ the prefactor $\beta$ vanishes. For $\sigma=1$ only the trace remains. In the general case the second term vanishes outside the outer radius whenever the history has zero total signed energy. The integral is a consequence of solving the radial constraint on a slice. It is not a freely selectable communication channel.

**Check by direct variation.** Vary the scalar by $v$ in the full field equation with the metric change (4). The direct source and metric terms in the action derivative give

```math
 \int L[\beta\tau v + FS(\ell_T v'+n_T'v)]\,dV .
```

Indeed the static scalar gradient contributes $-LF S(n_T-\ell_T)v'$. Integrating its lapse part by parts cancels the interior lapse times the static scalar source by the background equation. There is no jump of the static flux at the free surface. The pressure and displacement equations have no added force in the ball because the only metric change there rescales the lapse uniformly on each slice and the background is static and stationary. In the exterior, (4) gives

$$
 \ell_T'=\frac{Kr}{F}E-\frac{\ell_T}{rF},\quad
 n_T'-\ell_T'=\frac{Kr}{F}(P-E)+\frac{2\ell_T}{rF}.
$$

Integrating the remaining radial derivative by parts yields exactly $`\beta\int Wv\,dV`$. Thus the force obtained by perturbing the metric equations agrees with the force inferred from the receiver's action. No assumption equating two independent couplings has been added after reduction. Universal coupling to the physical metric was an input at (2).

For an unforced solution $U$ and the response $V$ per unit test loading, symmetry of the radial stiffness gives the boundary identity

```math
 \left[m(U,\dot V)-m(\dot U,V)\right]_{t_a}^{t_b}
      =\beta\int_{t_a}^{t_b}dt\int W f_U\,dV .
```

Here $m$ is the kinetic inner product and $f_U$ is the scalar component of $U$. Differentiate the bracket and apply the two equations of motion. With zero starting data for $V$, the same measured number is encoded in the final wave response. This is reciprocity of the action and its source. Switching the order of emission and reception in a retarded experiment still changes which events can influence others.

## 4. Static stores, moving light and a bound on noise

Use $R=0.1$, $k=10^{-32}$ and the ground representation of the positive radial operator of RadialEnergy, allowing a coherent displacement. The following variances are for $W$ itself, **excluding** the scalar coupling $\beta$ and any further scale multiplying the stress. They are conditional on this quantization and state.

For radial measures (5) is defined by integrating $E,P,Q$ against radial tests, and using the cumulative signed energy in the ordinary volume term. The mixed action extends to thin shells away from zero by the radial bound $`|v(r)|\le\|\nabla v\|/\sqrt{4\pi r}`$. Uniformly bounded measures converging weakly on a compact annulus give the same limit against continuous tests. The cumulative term follows by exchanging integrals against the continuous antiderivative in (3). This does not settle every self-interaction of a singular apparatus. A self-phase involving products at jumps can require a thickness prescription.

A stationary spherical store has $P=J=0$ and $2Q/E=r(\nu'+s')/(1+rs')$ by (1). For Killing energy $D$ at radius $r$ the local term of $`W\,dV`$ is a point mass of weight

$$
 -D\left[\frac{1-r\nu'}{1+rs'}+a_T r h'\right]. \tag{6}
$$

It holds during each interval of stationarity. Launch and recovery need the other parts of (1). Radial light has $P=E$, $Q=0$ and $J=\pm E$, hence zero local term. Both still contribute to $E_{<}$.

Let $\omega$ be the positive square root of the evolution operator in kinetic coordinates. Write $b$ for the kinetic representative of a smear, so $`m(b,U)=\int W f_U\,dV`$. Its stiffness dual norm is $`\|\omega^{-1}b\|`$. The equal-time ground variance is $`\frac12\|\omega^{-1/2}b\|^2`$ by the oscillator covariance. The time-integrated variance on a stationary interval of length $d$ obeys

```math
 \frac12\left\|\int_0^d e^{it\omega}\omega^{-1/2} b\,dt\right\|^2
 \le d\|\omega^{-1} b\|^2 .
```

Apply $2\sin^2(d\omega/2)\le d\omega$ in the spectral integral as in [Reference](Reference.md). This time-integrated estimate extends by continuity to the stiffness dual alone, with spectral cutoffs at zero and infinity followed by completion. In particular a stationary shell with weight (6) has integrated standard deviation at most

```math
 \frac{\sqrt d\,(1+k)|D|}{\sqrt{0.99\cdot4\pi r}} .
```

Here the slope bounds of TensorBody give the mass estimate, and the radial trace bound and (3) of RadialEnergy give its stiffness dual norm. This makes no assertion of finite equal-time point variance. For several intervals one can add their standard deviations, without assuming independent noise.

**Cumulative term alone.** Suppose $`\int L|E|\,dV\le4D`$ with $D>0$, all radii at least $a=0.45$, and total duration at most $0.65$. Put $c=0.7 R\cdot4/0.998$. Since $h'\le0.35 k R/r^2$ and $F\ge0.998$, the cumulative density in (5) obeys $|W_c|\le c kD/(4\pi r^4)$ for $r\ge a$ and vanishes below. Its kinetic representative $b_c$ has

```math
 \|b_c\|\le\frac{c kD}{\sqrt{20\pi a^5}}<0.27kD,\qquad
 \|\omega^{-1}b_c\|\le\frac{2c kD}{3\sqrt{0.99\cdot4\pi a^3}}<0.18kD .
```

The first estimate integrates the squared density with inverse kinetic weight at most one. The second uses the radial trace inequality. By Cauchy–Schwarz its equal-time variance is bounded by $`\frac12\|b_c\|\|\omega^{-1}b_c\|`$. For any measurable time dependence of these histories the integrated standard deviation therefore satisfies

$$
 \boxed{\Delta_c\le0.65\sqrt{0.27\cdot0.18/2}\ kD<0.11 kD.} \tag{7}
$$

The argument uses the triangle inequality on one-particle amplitudes. No smoothness in time of the null beam front is needed. The same proof does not apply to an arbitrary moving delta function in the **local** term.

## 5. A conserved pressure distribution with the two-shell response

Can a force close to the desired one occur without varying the energy in each store by hand? Assume independently programmable stresses across a continuous spherical annulus. Let $f_1,f_2$ be the normalized densities on $[0.96,1.04]$ and $[1.64,1.72]$ of MixedSignal. Write $H=f_1-f_2$. During an interval $`0<t<T=5/4`$ use the following signed stress per unit amplitude,

```math
 E=J=0,\qquad P(r)=\frac{1}{4\pi r^3}\int_0^r H\,dV,\qquad
 2Q=\frac{H-P+r(\nu'-s')P}{1+rs'} .
```

Set it to zero outside the interval. The identity $rP'+3P=H$ verifies (1) exactly. The radial pressure is continuous and vanishes outside the two outer endpoints. The jumps of $Q$ need no surface impulse. Neither pressure is time differentiated in (1), so a common time mask is allowed distributionally. Conservation alone permits this prescribed switch. It does not explain how a material carries it out.

The signed stress can be the **half difference** of two positive histories. Take common static energy $E_0=f_1+f_2+P$ with zero radial pressure and flux, and tangential pressure $Q_0$ chosen by (6)'s balance equation. Add or subtract the signed stress. Since $P\ge0$, $|P|\le E_0$ and $`|Q_0|+|Q|\le(1+0.7k)E_0/2<E_0`$ where the density is positive. Both histories obey the dominant energy condition in this frame. Their total energy per amplitude is below $2.59$ since $L\le1$ and $`\int P\,dV\le\log(1.72/0.96)<0.59`$. The radial pressure between the two shells carries the comparison. This is a single extended distribution with support across the gap, outside the premises of [Sealed](Sealed.md).

For the signed part (5) gives

$$
 W=L\left[\frac{H+r\nu'P}{1+rs'}+a_T r h'P\right].
$$

Use $1-L\le0.53 k$, $r h',r\nu',rs'\le0.35k$ and $`\int |H|\,dV=2`$. Then

```math
 \int |W-H|\,dV \le [2(0.53+0.35)+0.70(0.59)]k <2.2k .
```

Consequently $`|\int(W-H)v\,dV|\le k\|\nabla v\|`$. The reference stiffness dual estimate for $H$ from MixedSignal gives $`\|\omega^{-1}b\|\le(\sqrt{0.0389}+k)/\sqrt{0.99}<0.2`$ for the true $W$. Thus the integrated variance $V_W$ is below $0.05$.

For the signed preparation $z$ of MixedSignal with no initial scalar disturbance, put $b_s=\sqrt\sigma$. Its section 3 gives $\int_0^T f_U dt=b_s(\int_0^T g dt+e_I)$ for $b_s>0$ with $`\|\nabla e_I\|<10^{-6}`$. The change from $H$ to $W$ in the pairing with the bracket costs less than $2\cdot10^9 k$. The error from $e_I$ against $H$ is less than $`\sqrt{0.0389}\,10^{-6}`$. Applying the comparison integral of section 4 there yields

```math
 \frac{z\beta}{\beta_N}\int_0^Tdt\int W f_U\,dV=\sigma M_W,\qquad
 0.8740<M_W<0.8742,\qquad \beta_N=\sqrt{4\pi G}.
```

At zero scalar coupling the left side vanishes identically. This number measures a pressure response. It recovers the same interval as the proper-time calculation with a different observable.

### A material law that switches itself on the background

We can implement a smooth version with local classical clocks. For a strict inertial margin double the common static energy and its supporting pressure, keeping the signed part unchanged. Write $E_c=2E_0$, $Q_c=2Q_0$. Use a material radius label $a$ on $[0.96,1.72]$, a trajectory $r(t,a)$, proper time $\lambda$ along that trajectory and internal canonical variables $(\theta,\eta)$ at each label. The physical principal stretches relative to the manufactured static configuration have logarithms $u,w$ in the radial and each tangential direction. On diagonal spherical metrics they read

```math
 u=\log\frac{e^{s+\Lambda}(t,r)\,\partial_a r}{e^{s(a)+\Lambda(a)}\sqrt{1-v^2}},
 \qquad w=\log\frac{e^s(t,r) r}{e^{s(a)}a},
 \qquad v=e^{\Lambda-\nu}\dot r .
```

The radial Lorentz factor comes from projecting the separation of neighbouring labels perpendicular to their four-velocity. Equivalently use proper separations in that rest frame before fixing gauge. The denominators and all functions of $a$ alone below are fixed at manufacture.

Choose a smooth mask $g_c(\theta)$ of period $4T$ between zero and one on $[0,T]$, zero on $[T,2T]$ and reversed in sign after $2T$. Where $E_c>0$ define

$$
 p=\frac{P}{E_c}g_c,\qquad q=\frac{Q_c+Q g_c}{E_c},\qquad
 c=e^{-\nu(a)-s(a)},\qquad C=(1+p)(1/2-p).
$$

Here $P,Q$ are the spatial profiles of the signed distribution. Omit labels of zero density. Take the positive constitutive energy and action

```math
 \mathcal H=(1+c\eta+c^2\eta^2)
     \exp[-p u-2q w+C u^2/2+w^2],\qquad
 S_{\rm app}=\int da\,dt\,4\pi a^2e^{\Lambda(a)-3s(a)}E_c
       \left[\eta\dot\theta-\dot\lambda\mathcal H\right].
```

This is one law with two initial phases. On the unperturbed metric set $r=a$, $\eta=0$, $\theta=t$ or $t+2T$. The canonical equations hold since $\dot\theta=\dot\lambda c=1$ and $\mathcal H_\theta=0$ there. At rest the action weight times $\dot\lambda$ is $4\pi a^2 L E_c$. The derivatives $\mathcal H_u=-p$ and $\mathcal H_w=-2q$ give exactly the radial and tangential stresses in (2). Both tangential metric directions contribute.

For a radial displacement $\xi$ the fractional proper-time change is $(\nu'+s')\xi$, the radial logarithmic change is $\xi'+(\Lambda'+s')\xi$, and the angular one is $(1/a+s')\xi$. The first variation divided by the slice weight $4\pi a^2 L$ therefore has the integrand

$$
 -E_c(\nu'+s')\xi+E_c p[\xi'+(\Lambda'+s')\xi]+2 E_c q(1/a+s')\xi .
$$

After integration by parts the equation is precisely the second of (1) at zero flux. The radial traction $E_c p$ is continuous and vanishes at both endpoints. Thus these are solutions in the weak sense even with the shell density jumps. The local clocks change the stresses without displacing the labels on the reference history. The phases have to be set in advance.

One check on this designed material is its radial characteristic speed in the bulk. Freeze coefficients in a local proper frame. A fractional extension $e$ changes $u$ by $e-e^2/2+v^2/2$ to quadratic order, keeping the principal terms. The proper-time factor changes by $-v^2/2$. Hence the kinetic coefficient is $1+p$ and the longitudinal coefficient is $\mathcal H_{uu}-\mathcal H_u=p^2+C+p=(1+p)/2$. The first is at least $1/2$. The clock equations have no spatial derivatives of their own when extension and velocity are independent first-order variables. Their principal block is zero, while gradients of clock variables can enter the momentum equation. The triangular principal system thus has speeds $0,\pm1/\sqrt2$. This calculation gives no global stability or angular mode theorem.

For an explicit smooth mask average $`1_{d<t<T-d}`$ over a nonnegative smooth probability density compactly supported in $`0<d<10^{-16}`$, then extend as above. The standard deviation bound survives averaging by the triangle inequality. The time-integral estimate for $e_I$ in MixedSignal section 3 holds at every earlier upper limit by the same forcing bound. Subtracting two endpoint integrals costs at most $2\cdot10^{-6}$ in gradient norm. Cutting off the comparison field at both ends costs at most $2\cdot10^{-16}\cdot10^9$ in that norm. Their sum paired with $W$ is below $5\cdot10^{-7}$ by the spatial gradient dual bound $\sqrt{0.0389}+k$. Thus the displayed interval for $M_W$ survives this switch. The construction supplies a classical reference trajectory and its stress. The fields away from that trajectory still require a loading and regularity analysis.

### A classical pointer that keeps the result

There is a useful alternative to inferring the read solely from a phase. Add a local angle and momentum $(\alpha,j)$ at each label in the same normalized units. Add $j\dot\alpha$ beside $\eta\dot\theta$, include $+j^2/2$ inside the first parenthesis of $\mathcal H$, and replace $g_c$ by $\sin(\alpha)g_c$ throughout the stress coefficients. Use initial $j=0$ and $\theta=t$ on the background. The unperturbed solutions have constant $\alpha$ since $\dot j=\dot\alpha=0$ at rest. The settings $\alpha=\pm\pi/2$ give the two previous stresses. The neutral setting $\alpha=0$ instead measures the wave.

Consider any differentiable family of driven histories about this neutral solution, at test loading. Keep the initial pointer data fixed. In $`\dot j=-\dot\lambda\,\partial_\alpha\mathcal H`$ the angle derivative vanishes at zero strain, independent of clock phase. Therefore

```math
 \delta\dot j=e^{\nu+s}g_c(t)(P\,\delta u+2Q\,\delta w)/E_c .
```

Terms involving a clock shift, a perturbed angle or the perturbed rate multiply zero at this order. In polar areal gauge the strains are

$$
 \delta u=\ell_U+\beta f+\xi'+(\Lambda'+s')\xi,\qquad
 \delta w=\beta f+(1/a+s')\xi .
$$

Form a weighted sum of the local changes after the mask has closed and before it restarts. The entire unknown displacement term integrates to zero at each time by the signed radial balance equation with $E=J=0$, including the boundary traction. What remains is

```math
 \boxed{
 \int 4\pi a^2 e^{\Lambda(a)-3s(a)} E_c\,\delta j_{\rm late}(a)\,da
 =\beta\int_0^T g_c(t)\,dt\int W f_U\,dV .}
```

The pressure term in this read is $P\ell_U$ and the scalar term is $\beta(P+2Q)f_U$. This proves the equality with (5) directly. Each momentum holds its change while the mask is off. The result allows independent motion of the material labels during the pulse. It assumes the initial clock phases, a differentiable response over the read interval and subsequent collection of the calibrated local records. It gives no cost bound on collecting them. Taking the response at zero test loading keeps the incident field on the unperturbed stellar background. The reverse drive follows by changing the angle setting, as in (5).

**Conditional quantum use.** Suppose a coherent pair of branches can apply these histories at amplitude $0.7/\beta_N$, including the common stress, with no other record of the branch. In the quadratic theory a common drive and sign-independent self-phases can be calibrated out. The Gaussian overlap argument of [Reference, section 1](Reference.md) then gives the calibrated sine score

$$
 e^{-0.98\sigma V_W}\sin(1.4\sigma M_W).
$$

This last inference assumes the controls, state, coherence and read. Conservation and the energy condition do not establish them. The coefficient at zero loading is exact under the assumptions above. At this large finite amplitude the quadratic truncation needs a separate physical error estimate.

## 6. Independent checks and remaining limits

[Reciprocal.py](Reciprocal.py) checks the numerical margins by rational inequalities and tests the mixed term on an analytic exterior with larger potentials so that the enclosed-energy correction is resolvable. In units $4\pi G=1$ take $M=0.04a_T$, $C=0.06$, $d^2=M^2+a_T\sigma C^2$. Use

$$
 \nu=-My,\qquad h=-Cy,\qquad
 r^{-1}=e^{-My}\sinh(dy)/d,\qquad
 \sqrt F=\cosh(dy)-M\sinh(dy)/d .
$$

Read $\sinh(dy)/d$ as $y$ at $d=0$. Differentiating gives $dr/dy=-r^2LF$, constant lapse and scalar fluxes and the radial equation $1+2r\nu'-Kr^2S^2=1/F$. This vacuum annulus tests the constraint algebra without a stellar integration. It is separate from the weak benchmark of sections 4–5.

An energy stream function with nonzero radial flux and time derivative of flux gives $E,J$ using (1). Specify $P$ independently and solve the second conservation equation for $Q$. The program evaluates (2) with the unsimplified lapse gradient, the direct scalar variation with the integrated mass constraint, and (5) using the analytic stream function. At $\sigma=1/2$ the three values agree within $10^{-10}$ on the finer grid. Dropping the cumulative term changes the value by about $0.00981$. The [output](Reciprocal.txt) records numerical diagnostics. These are synthetic tests, with no empirical measurements.

For an additional pressure-only test the code differences the nonlinear constitutive energy in pointer angle and strain. It adds a nonzero radial displacement and its derivative to the strains. The integrated result agrees with the predicted metric read to within $10^{-7}$ in the tested units. This checks the cancellation at one instant on smooth trial functions. It is not a simulation of the driven material over a whole cycle.

The calculation leaves the origin of the common metric coupling, stability of the loaded apparatus, a coherent local quantum read and angular radiation open. It derives the source that a proposed apparatus must produce and includes its linear reaction on the radial wave.
