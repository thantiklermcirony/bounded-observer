[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R108/Gravity/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# A returning signal that gravitates without changing the metric between answers

[R108](../README.md) · [Calculation](../../../../papers/observation-2026-12-24/Inside-R108/Gravity/check.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R108/Gravity/results.txt)

**One exact classical example.** Two finite electromagnetic pulses approach a thin sheet from opposite sides in an expanding universe. The sheet carries a sign. A choice made in the initial left pulse determines whether its returning polarization reveals that sign. The electromagnetic energy is positive, contributes to the local Einstein equations everywhere and changes the travel time. Yet **all four choices of query and sign give exactly the same metric**, including during the collision.

The example requires two Maxwell species, matched illumination from the far side, two compact transverse directions and an ideal nondissipative sheet with no stress of its own. The sheet sign is a prepared degree of freedom. The observer is a test worldline. This is a causal transfer of a label in a specified model. It does not construct a clock-controlled transmitter, a massive reflector or a memory that stores the result.

## 1. The spacetime and its two pulses

Use signature $(-,+,+,+)$ and $c=1$. Write $\kappa=8\pi G_{\rm N}$, equal to $4/3$ in the numerical units $6\pi G_{\rm N}=1$. Take time $T>0$, longitudinal position $x\in\mathbb R$ and transverse coordinates $y,z$ on a flat torus of coordinate area $\mathcal A$. A pulse occupies the entire transverse section and is compact in $x$. This makes its energy finite. It is a symmetry reduction in the two transverse directions.

Put the sheet at $x=L$, with $L>0$. At $T=T_0$ the packet centres are at $x=0,2L$. Their null coordinates are

$$
u=T-T_0-x,\qquad v=T-T_0+x-2L .
$$

Take a real pulse $f$ supported in $[-w,w]$, $`0<w<L/4`$, with $f(0)>0$ and $\int f=0$. We use the even profile

```math
f(s)=f_*\,(1-z^2)^4(1-11z^2),\qquad z=s/w,\quad |z|\le1
```

with zero outside. The polynomial is the derivative of $z(1-z^2)^5$. A potential can therefore vanish on both sides of the pulse. In particular no constant potential around a transverse cycle encodes the input in the empty region. Write

```math
I=\int f^2 ds=f_*^2 w C_2,\quad C_2=1310720/2909907,\qquad
\epsilon=\kappa T_0 I,\qquad
\Phi(s)=\kappa T_0\int_{-\infty}^s f(r)^2 dr .
```

The metric and the free minimally coupled massless scalar are

```math
\begin{aligned}
R&=\sqrt{T/T_0},\qquad
\Lambda=\Phi(u)+\Phi(v),\qquad B=\log R+\Lambda,\\
ds^2&=e^{2B}(-dT^2+dx^2)+R^2(dy^2+dz^2),\\
\phi&=\sqrt{3/(2\kappa)}\,\log(T/T_0) .
\end{aligned}
```

In the absence of the beams, proper time since the initial mark is $\tau_0(T)=2T_0[(T/T_0)^{3/2}-1]/3$. Thus $R^3=1+3\tau_0/(2T_0)$, the flat expanding stiff history. With the beams present, $0\le\Lambda\le2\epsilon$. The longitudinal distances and normal lapse change by the factor $e^\Lambda$. The scalar itself specifies the slicing used in this comparison.

## 2. A local scattering rule and a sign that can be read

For Maxwell species $a=1,2$, column $a$ of a two by two matrix specifies a transverse covector in the basis $(dy,dz)$. In each half-space choose matrices $P,Q$ and use

```math
F^a=\frac1{\sqrt2}\left[
 f(u)\,du\wedge P_a+f(v)\,dv\wedge Q_a\right].
```

Here $P_a,Q_a$ are the corresponding columns as covectors. Each potential is obtained by replacing $`f(s)\,ds`$ by its primitive $\int_{-\infty}^s f$ in this formula. The notation $P_l,Q_l,P_r,Q_r$ will distinguish the two sides. On the left, $P_l$ is incident and $Q_l$ returns. On the right, $Q_r$ is incident and $P_r$ returns.

Define the transverse quarter turn $J$ and incident values by

```math
J=\begin{pmatrix}0&-1\\1&0\end{pmatrix},\qquad
P_l=p\,\mathbf1,\qquad Q_r=\mathbf1,\qquad p=\pm1 .
```

The left pulse carries the query $p$. The right pulse is identical in every trial. The sign on the sheet is $b=\pm1$. Take the local boundary equations in the orientation $dT\wedge dy\wedge dz$ to be continuity of the tangential field and

$$
[F_{x\perp}]+2b J F_{T\perp}=0
$$

for each species, with the jump taken right minus left. The remaining normal electric and magnetic conditions are zero here. These are Hall-type boundary conditions. Their origin and mechanical cost are discussed below.

At the sheet $u=v$. Put $U=P_l+Q_l=P_r+Q_r$ by continuity. The jump equation gives

$$
(\mathbf1-bJ)U=P_l+Q_r,\qquad
Q_l=U-P_l,\qquad P_r=U-Q_r .
$$

It follows that

| Left input $p$ | Sheet $b$ | Left return $Q_l$ | Right return $P_r$ |
|---:|---:|---:|---:|
| $+1$ | $+1$ | $J$ | $J$ |
| $+1$ | $-1$ | $-J$ | $-J$ |
| $-1$ | either | $\mathbf1$ | $-\mathbf1$ |

For a positive query, the first returned field points along one of the two opposite $z$ directions, with sign set by the sheet. For a negative query it points along $y$ independently of the sheet. This is a relative polarization sign in a calibrated frame. For a positive query the two outgoing beams both carry the answer. The initially fixed right illumination carries no sign information. The sign convention for measuring the electric field must be held fixed across preparations.

**Where does the returning wave come from?** The two linear terms in $Q_l$ are

$$
Q_l=(\mathbf1-bJ)^{-1} bJ P_l+(\mathbf1-bJ)^{-1}Q_r .
$$

At $|b|=1$ each contribution has half the energy of one incident packet when considered separately at fixed metric. For the chosen inputs the two transverse contributions are orthogonal. There is a genuine reflected component and a transmitted component. The undisturbed right beam by itself does not encode $b$. Removing it would destroy the stress balance at the sheet and invalidate the metric used here.

No signal from the sheet can reach the left side before the incident pulses arrive there and the outgoing characteristic returns. For $T=T_0$, on the entire left half-space the coefficient of $Q_l$ vanishes because $v<-L$. On the right the coefficient of $P_r$ vanishes for the same reason applied to $u$. Neither incident field contains the answer. The compact primitives obey the same locality check.

### A classical sheet action

Take the bulk Maxwell actions $`-\int F_{\mu\nu}^a F_a^{\mu\nu}\sqrt{-g}\,d^4x/4`$ and add on the sheet

$$
S_\Sigma=\int_\Sigma\left[
 b\sum_a A^a\wedge dA^a + C\wedge db
\right].
$$

Here all forms are pulled back, $C$ is a two-form multiplier and $b$ is a real scalar. Work with classical, globally defined potentials and small gauge transformations. Variation of $C$ gives $db=0$, so a single action permits both signs as constant states. Variation of $b$ gives $dC=\sum_a A^a\wedge dA^a$. The latter expression is zero on our solution because each tangential potential and its time derivative are parallel. Set $C=0$. Under $A^a\mapsto A^a+d\lambda^a$ the change is an endpoint term if $C$ also shifts by $\sum_a\lambda^a dA^a$. No assertion about large gauge transformations or level quantization is needed for this classical sector.

The variation of the first term in $A$ at constant $b$ gives $2b JF_{T\perp}$. The metric factors in the Maxwell normal boundary term cancel, giving precisely the jump written above. The tangential potential is continuous since its primitive is multiplied by the same $U$ on either side. For comparison with planar electromagnetic scattering see [Marachevsky, *Casimir effect for Chern–Simons layers in the vacuum*](https://doi.org/10.4213/tmf9123).

The sheet action uses no metric, so there is no surface stress tensor. The matching must therefore balance momentum as well as power. Indeed the tangential field agrees and the two derivatives in the common $+x$ direction are opposite for $p=+1$ and equal for $p=-1$. Their squared norms agree in both cases. More explicitly, in the transverse sector the bulk action per coordinate area has Lagrangian $(|\partial_T A|^2-|\partial_x A|^2)/2$. A small normal displacement of the interface at fixed common boundary trace gives the jump of $|\partial_x A|^2/2$ up to orientation, because the tangential derivatives agree. This vanishes. The surface action at fixed pullback has no explicit displacement term. Equivalently the complete stress tensor below is continuous. There is no missing pressure impulse requiring a support force in this balanced example.

The sign is an ideal nondissipative surface degree of freedom, constant over the connected sheet. Its initial value is supplied. There is no write or reset mechanism here. Such a layer is a choice of matter law. A real sheet with mass, dispersive response or independently writable patches needs a different calculation.

## 3. Check the nonlinear field equations

**Maxwell.** The factors $`\sqrt{-g}\,g^{TT}g^{yy}=-1`$ and $`\sqrt{-g}\,g^{xx}g^{yy}=1`$ are constant, and likewise for $z$. The transverse equations are ordinary one-dimensional wave equations in $T,x$ on each side. The Gauss constraints hold by transverse independence. The surface terms have just been matched. The scalar equation reduces to $\partial_T(R^2\partial_T\phi)=0$.

**Stress.** Every matrix in the table is a member of $SO(2)$, including $-\mathbf1$. For any pair $P,Q$ of such matrices, $PQ^\top+QP^\top$ is a scalar multiple of the identity. When the two Maxwell stress tensors are added, the transverse interference tensor therefore cancels its trace term, pointwise even during overlap. Direct substitution gives

```math
T_{\rm EM}=\frac1{R^2}\left[f(u)^2\,du\otimes du+f(v)^2\,dv\otimes dv\right].
```

Neither the sign on the wall nor the query occurs in this expression. The fluxes at the wall are equal and opposite. A single linearly polarized Maxwell species in general leaves an uncancelled transverse stress. Its omission would spoil this ansatz.

**Einstein.** The nonzero candidates for Ricci components are

```math
\begin{aligned}
\mathrm{Ric}_{TT}&=-B_{TT}+B_{xx}+\frac1{2T^2}+\frac{B_T}{T},\\
\mathrm{Ric}_{xx}&=B_{TT}-B_{xx}+\frac{B_T}{T},\\
\mathrm{Ric}_{Tx}&=\frac{B_x}{T}.
\end{aligned}
```

The transverse components vanish because $R^2$ is affine in $T$. Since $\Lambda_{TT}=\Lambda_{xx}$, the first three expressions reduce to $3/(2T^2)+\Lambda_T/T$, $\Lambda_T/T$ and $\Lambda_x/T$. Finally

$$
\Lambda_T=\kappa T_0[f(u)^2+f(v)^2],\qquad
\Lambda_x=\kappa T_0[-f(u)^2+f(v)^2].
$$

These yield exactly $`\mathrm{Ric}_{\mu\nu}=\kappa(\partial_\mu\phi\,\partial_\nu\phi+T_{\mu\nu}^{\rm EM})`$. This verifies the constraints and evolution, including the resolved spatial momentum. The metric is smooth across the sheet. There is a jump in electromagnetic derivatives of the potential, with precisely the surface current required by the action. The fields solve the coupled problem in this piecewise classical, distributional sense. No energy average or small-signal expansion enters these identities.

Two commuting spatial directions have long been used to study gravitational backreaction. See [Szybka and Wyrębowski](https://arxiv.org/abs/1509.00346) for a different scalar and gravitational wave system. Here the cancellation uses the two transverse Maxwell polarizations in different species.

## 4. Energy, shear and travel time

The future unit normals to the scalar slices measure

$$
\rho_{\rm EM}=e^{-2B}R^{-2}[f(u)^2+f(v)^2],\qquad
\rho_\phi=\frac{3e^{-2B}}{4\kappa T^2},\qquad
\frac{\rho_{\rm EM}}{\rho_\phi}=\frac43 T\Lambda_T .
$$

The two transverse expansion rates are $H_\perp=e^{-B}/(2T)$ and the longitudinal rate is $H_\parallel=e^{-B}(1/(2T)+\Lambda_T)$. Thus

```math
\frac{H_\parallel-H_\perp}{H_\perp}
=2T\Lambda_T=\frac32\,\frac{\rho_{\rm EM}}{\rho_\phi}.
```

A small integrated pulse need not have a small effect on the instantaneous expansion. The profile has maximum modulus $`f_*`$, so over $T_0\le T\le T_0+3L$ the density ratio is bounded by $8(T_0+3L)\epsilon/(3w C_2)$. Both the width and the integrated energy matter.

### Exact energies of the separated packets

On the launch slice the integral of proper energy of either electromagnetic packet is

$$
E_{\rm in}=\frac{\mathcal A}{\kappa T_0}(1-e^{-\epsilon}).
$$

Indeed the spatial volume measure is $`e^B R^2\,dx\,dy\,dz`$. On the left packet the right pulse primitive is zero, so the integral per area reduces to $`\int e^{-\Phi(u)} f(u)^2\,du`$. On the left return after separation, $T\ge T_0+L+w$, the other primitive equals $\epsilon$ throughout its support. Thus

```math
E_{\rm out}(T)=E_{\rm in}\,e^{-\epsilon}/R(T).
```

The right packet obeys the same law. Energy is evaluated on each scalar slice. There is no time-translation symmetry assumed to conserve this energy. The additional factor $e^{-\epsilon}$ is the exact correction to the unloaded redshift law for this preparation. It is the same for every label.

### A receiver that is free to move

Place a test observer at $x=0$ at $T_0$, initially at rest relative to the scalar slices, with no transverse velocity. It sees the outgoing centre at its initial event. To avoid holding it in place against a gradient, let it follow a timelike geodesic. Define rapidity $\chi$ by $dx/dT=\tanh\chi$, $\chi(T_0)=0$. Directly from the metric,

$$
\frac{d\chi}{dT}=-\Lambda_x-\left(\frac1{2T}+\Lambda_T\right)\tanh\chi,
\qquad
\frac{d\tau}{dT}=\frac{R e^\Lambda}{\cosh\chi}.
$$

Take $0<\epsilon<1/16$ and $\delta=4\epsilon$. Along the orbit $|\Lambda_x|\le\Lambda_T$. The second term in the rapidity equation damps $|\chi|$. Up to a first exit from $|\chi|\le1/2$, both $du/dT$ and $dv/dT$ exceed $1/2$. Thus $`\int \Lambda_T\,dT\le4\epsilon`$ by changing variables separately in the two pulse terms. There can be no such exit, and $|\chi|\le\delta$.

The centre of the return arrives at the unique event with $v=0$ after launch. For $s_r=T_r-T_0$ the displacement satisfies $|x(T_r)|\le\delta s_r$, so

$$
\frac{2L}{1+\delta}\le s_r\le\frac{2L}{1-\delta}.
$$

This keeps the observer on the left of the sheet, outside the incident packet at reception. With $\tau_{\rm ref}=\tau_0(T_0+2L)$ denoting the time in the unloaded **expanding** solution, the exact duration $\tau_r$ obeys

```math
\frac{1}{\cosh\delta\,(1+\delta)^{3/2}}
\le\frac{\tau_r}{\tau_{\rm ref}}\le
\frac{e^{2\epsilon}}{(1-\delta)^{3/2}} .
```

For the endpoint factors, rescale the integration variable in $`\int_0^s\sqrt{1+t/T_0}\,dt`$. A rescaling of the upper limit by $c\ge1$ multiplies the integral by at most $c^{3/2}$. For $`0<c\le1`$ the corresponding inequality reverses. The remaining factors bound the lapse and rapidity.

The axes $R^{-1}\partial_y,R^{-1}\partial_z$ are parallel transported on this geodesic. At the return centre the ratio of the measured transverse field magnitude of either species to its outgoing central magnitude is

$$
\frac{|\mathbf E_r|}{|\mathbf E_0|}=
\frac{\exp(\chi(T_r)-\epsilon)}{R(T_r)^2}.
$$

The left-moving wave contracts with the observer's velocity through $dv/d\tau=e^{-B}e^\chi$. The initial right-moving wave contracts through $du/d\tau=e^{-B}$ at rest. The two half-pulse primitives cancel in the ratio. There is no polarization-dependent rotation of the detector frame.

### A finite timing tolerance

An exact arrival trigger is unnecessary if the pulse has a known positive central lobe. Suppose the sample is taken at a proper time within fractional error $\xi$ of the unloaded prediction. Monotonicity of $R$ gives the following bounds on the phase coordinate $v$ of the incoming pulse,

$$
(1-\delta)(1-\xi)e^{-2\epsilon}
\le \frac{v+2L}{2L}\le
(1+\delta)(1+\xi)\cosh\delta .
$$

Indeed $e^{2\epsilon}\tau_0(T)$ and $\tau_0(T)/\cosh\delta$ bound the actual elapsed time above and below. The integral defining $\tau_0$ grows at least linearly with its upper duration. Combine that with $|x|\le\delta(T-T_0)$. If these inequalities ensure $`|v|<w/10`$ and $\delta$ is small enough to exclude the incident pulse, then $`f(v)>0.85 f_*`$. Thus a local sign and axis test still gives the table. This is a classical statement about a field with specified phase convention. It does not budget detector noise.

### A version that does not require the carrier sign

The same action permits other constant $b$. For a positive query the return matrix is

```math
Q_l=\frac{1-b^2}{1+b^2}\,\mathbf1+\frac{2b}{1+b^2}\,J .
```

Take $b=\pm(\sqrt2-1)$. The two possible first-species directions are now $(\mathbf e_y+\mathbf e_z)/\sqrt2$ and $(\mathbf e_y-\mathbf e_z)/\sqrt2$. They are orthogonal. The reflected energy fraction of the linear scattering coefficient is $(1-1/\sqrt2)/2$ in either case. Both incident waves are still required. All the metric and timing estimates are unchanged.

Use the measured transverse electric components of **one species** at an event where the return is nonzero. The dimensionless reading

$$
S=\frac{2E_y E_z}{E_y^2+E_z^2}
$$

is $\mathrm{sgn}(b)$ for the first species and its negative for the second species for a positive query. It is zero for either species for a negative query. The carrier sign, common gain, cosmological redshift and longitudinal Doppler factor cancel. Calibrated axes and access to one species remain necessary. If the transverse vector error is at most 10% of its true norm, the normalized vector changes by at most 0.2 in norm. The reading is a unit-norm quadratic form on that vector, so its error is at most 0.4. Thresholds at $\pm1/2$ separate all three outcomes. This is a deterministic tolerance on the field estimate. No measurement noise law is assumed.

For equally likely sheet signs and a positive query, any observation whose law depends only on this metric, scalar and total stress has exactly the same distribution for both signs. Its optimal guessing probability is $1/2$. The polarization observation transmits one classical bit under the stated error tolerance. This separation holds even if the first observer has access to the entire metric history.

## 5. What the sizes mean

The [replay](../../../../papers/observation-2026-12-24/Inside-R108/Gravity/results.txt) checks a visibly loaded example, $T_0=1$, $L=0.25$, $w=0.04$, $\epsilon=0.001$. The free observer drifts to $x=0.000215886$ at the return centre. Its proper flight duration is about **1.00052808 times** the unloaded value. The field magnitude ratio is about **0.66603754**. The equal metric across the answer branches coexists with a nonzero metric correction from carrying the question.

For a comparison with the slow expansion scale in R107, set $A=10^{60}$, $T_0=3A/4$, $L=10^{43}$, $w=10^{41}$, $\mathcal A=w^2$ and $\mathcal A I=10^{-30}$. The unloaded volume ratio is $1+2\tau_0/A$. Then $\epsilon=10^{-52}$ and the ratio of electromagnetic to scalar energy density is below $4.5\times10^{-33}$ through the flight. The proper round trip is about $2\times10^{43}$, much shorter than $10^{-4}A$. With $\xi=10^{-4}$ the sample is safely in the central lobe. These scale comparisons use analytic inequalities. Ordinary double precision cannot resolve the small change in the metric at this second scale.

### Boundary of the result

* A compact pulse and an answering layer can be joined to the **local** nonlinear Einstein equations with finite beam energy and no change of geometry between labels. The observer can read the sign at a single event. The full initial matching, two species, sheet and wave profile are assumptions.
* The family does not demonstrate spontaneous synchronization or robust stability against unmatched beams. The second packet is an essential resource. There is no transverse localization inside the torus. A copy of this solution cut out and inserted in a much wider three-dimensional region would require a new constraint and evolution calculation.
* The metric is sourced by classical fields. No inference is made from the tiny large-scale backreaction to the reliability of a quantum measurement. Emission by a finite apparatus, a dynamical massive target, capture by a local register, decoherence and the stress of those components remain open.
* In particular this does not implement the spatially smeared three-reading Hamiltonian of R107, transport a quantum projector between points, or establish local dynamics for its bouncing alternative. It resolves a narrower question. The energy and momentum needed to carry a classical signal do not automatically distinguish the answers through gravity.

## Reproduction

Run **python check.py** with Python 3 and NumPy. Two pulse scales are checked. The code builds the two-form stress tensors directly, differentiates Christoffel symbols by complex steps and compares all Ricci components against the trace-reversed matter tensor at 200 points and label combinations per scale, including overlap. The interface jumps and 2,048 perturbed polarization readings are checked separately. It integrates the separated packet energy before and after interaction by Gaussian quadrature and the geodesic in a null parameter at two resolutions. The last scale comparison uses a conservative timing inequality. The numerical checks test selected cases of the written identities. They use no observational data.
