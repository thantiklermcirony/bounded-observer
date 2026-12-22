[All studies](../../ORDER.md) · [Original source](../../collection/Material-Signal/Latch.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A moving material bit that can be copied and kept

[Chapter guide](README.md) · [Arithmetic and differential checks](../../collection/Material-Signal/latch.py) · [Saved output](../../collection/Material-Signal/latch.txt) · [Scalar experiment](Einstein.md) · [Finite patch problem](../Clock-Network/Patches.md)

**Can a recording device itself be made of gravitating matter with no instantaneous connection between its parts?** Here is one classical construction. A sound pulse changes a canonical momentum carried by a fluid element. A second internal interaction copies its sign and charges the local clock for the copy. After the respective gates, both momenta are transported exactly. Under a small-data condition the spacetime and the fluid worldlines continue for unlimited future proper time.

This is an alternative to the scalar experiment. It uses a positive cosmological constant, a specially prepared fluid and an internal clock calibrated to an expanding homogeneous solution. The two signs generally have **different** gravitational fields. All communication propagates through the local Einstein and matter equations. No external time-dependent drive, remote register, background pressure monitor or postselection is used.

## 1. Statement and interpretation

Take a spatial three-torus of coordinate period 32 in each direction. The signature is $(-,+,+,+)$ and the null speed is one. Use fixed dimensionless units. Write $G_{\mu\nu}+\Lambda g_{\mu\nu}=\kappa T_{\mu\nu}$ and choose $\Lambda=\kappa=\epsilon^2$. Let $a$ be a fluid particle's initial spatial label, $r=|a|$ in the chart about the source, $\sigma=\pm1$ the preparation and $\delta>0$ its magnitude.

For all sufficiently small **positive** $\epsilon$, then all $`0<\delta<\delta_*(\epsilon)`$, the construction below gives these results.

1. The preparation difference is initially supported in $r<1$. The two solutions agree outside the causal future of that region, in their common domain of dependence. The receiver is initially at rest, with zero record, in both preparations.
2. For every particle initially in $59/20\le r\le61/20$, the written momentum $z$ and its local copy $S$ satisfy
$$
 \sigma z>\delta/200,\qquad \sigma S>\delta/10000 .
$$
The first bound holds after the write, the second after the copy. Each subsequent reading of that momentum along the same particle has the same value. One particle's sign suffices. The shell is a tolerance region, with no need to aggregate its readings.
3. The stress includes the clock, the write mechanism and the copy. In the solution regime it obeys the dominant energy condition. All material characteristic speeds are strictly below the light speed. The data after both operations lie in a known future stability class of the Einstein–Euler equations.

There is no claimed numerical value for the allowed nonlinear perturbation radius. The finite numbers in the inequalities come from strict margins in the derivative at the reference state and continuity. The sign is a binary observable of a classical continuum. This is not a model of a finite-dimensional quantum detector.

## 2. A material law with an internal Hamiltonian

Let $u^\mu$ be the unit future velocity, $n>0$ the local number density and $D=u^\mu\nabla_\mu$. Three material labels $a^i$ are advected. Give every particle three canonical pairs, a clock $(\Theta,P)$, a writing rotor $(q,z)$ and a copying rotor $(R,S)$. The angles $q,R$ have period $2\pi$. Set
$$
 w=1/4,\qquad \beta=1/8,\qquad
 \rho=n^{1+w}F,\qquad
 F=\frac{1+P^2+z^2+S^2}{2}
 +\frac{\beta}{2}\eta(a)\chi(\Theta)[n-N(\Theta)-\sin q]^2
 +\frac{\beta}{2}\xi(\Theta)[z-\sin R]^2 .
$$
The known scalar function $N$ is specified in §3. The receiver susceptibility $\eta$ is smooth, between zero and one, equal to one on $2.7\le r\le3.3$ and zero outside $`2.6<r<3.4`$. It is part of the material preparation. Set

```math
 L(x)=\frac{j(x)}{j(x)+j(1-x)},\qquad
 j(x)=\begin{cases}\exp(-1/x)&x>0\\0&x\le0,\end{cases}
```

$$
 \chi(t)=L(20(t-4.9))L(20(5.1-t)),\qquad
 \xi(t)=\chi(t-0.5).
$$
The arguments of the gates are the local field $\Theta$. The same step gives explicit smooth spatial tapers.

Use the conserved vector density $`\mathcal J^\mu=\sqrt{-g}\,nu^\mu`$ as a variational variable with $n=\sqrt{-g_{\mu\nu}\mathcal J^\mu\mathcal J^\nu}/\sqrt{-g}$. A current action, in the tradition of [Brown's relativistic fluid actions](https://arxiv.org/abs/gr-qc/9304026), is

```math
 I_{\rm mat}=\int\!\left\{\mathcal J^\mu
 [\partial_\mu\phi+b_i\partial_\mu a^i+
 P\partial_\mu\Theta+z\partial_\mu q+S\partial_\mu R]
 -\sqrt{-g}\rho\right\}d^4x .
```

Add the Einstein–Hilbert action with $\Lambda$. Variations of $\phi,b_i$ give current conservation and $Da^i=0$. The remaining potentials satisfy $D b_i=-\rho_{,a^i}/n$. Each internal pair $(x,p_x)$ obeys
$$
 D x=n^w F_{,p_x},\qquad D p_x=-n^w F_{,x}.
$$
In particular
$$
 D\Theta=n^w P,\quad
 Dz=\beta n^w\eta\chi(n-N-\sin q)\cos q,\quad
 DS=\beta n^w\xi(z-\sin R)\cos R .
$$
The clock feels $DP=-n^w F_{,\Theta}$, including the derivative of $N$. The writing angle feels both $z$ and the copy term during the second operation. The copy does not change $z$ since that term is independent of $q$.

Varying the metric at fixed $\mathcal J$ gives
$$
 T_{\mu\nu}=(\rho+p)u_\mu u_\nu+p g_{\mu\nu},\qquad
 p=n\rho_{,n}-\rho=w\rho+\beta n^{2+w}\eta\chi(n-N-\sin q).
$$
In deriving this formula $\delta n=n(g_{\mu\nu}+u_\mu u_\nu)\delta g^{\mu\nu}/2$ for metric variations. The pressure term linear in the mismatch is essential. A passive readout that suppressed this term would not be the same fluid.

Contracting the internal equations with the derivatives of $F$ cancels the canonical-pair terms in $D\rho$, so $D\rho=-(\rho+p)\nabla_\mu u^\mu$. The current variation sets the one-form

```math
 \rho_{,n}u^\flat+d\phi+b_i\,da^i+P\,d\Theta+z\,dq+S\,dR
```

to zero. Its exterior derivative contracted with $u$ gives the remaining Euler equation $(\rho+p)D u_\mu+(\delta_\mu^\nu+u_\mu u^\nu)\partial_\nu p=0$. Indeed the label and internal derivatives contribute $-(d\rho-\rho_{,n}dn)/n$. Conversely start with this one-form zero, evolve the potentials by their transport equations and determine $D\phi$ by its contraction with $u$. The contracted exterior derivative and the contraction both vanish, so Lie transport preserves the condition. This supplies the potentials for the Euler solutions used below.

## 3. The reference clock and the local initial data

In the homogeneous reference set $a^i=x^i$ in comoving coordinates, $n(0)=1$, $\Theta(0)=0$, $P(0)=1$ and $q=z=R=S=0$. The spatial scale factor is one at launch. Define the calibration table on the gate interval by
$$
 \frac{dN}{d\Theta}=-3 N^{1-w}\sqrt{\frac{\Lambda+\kappa N^{1+w}}{3}},\qquad N(0)=1.
$$
For small $\epsilon$ the solution remains positive through $\Theta=6$. Extend it smoothly outside that interval where needed. In the reference expanding spacetime $Dn=-3H n$, $H^2=(\Lambda+\kappa n^{1+w})/3$ and $D\Theta=n^w$. Hence $n=N(\Theta)$, the write mismatch vanishes and the internal state above solves the equations. The table encodes the reference expansion law. No information from remote particles is consulted.

On the initial slice define the smooth radial seed

```math
 \psi(r)=-\frac{1+w}{2}r\,b(r),
```

where $b=1$ on $[1/4,5/6]$ and $b=0$ for $r\le1/8$ or $r\ge15/16$, with smooth transitions. Let $f=\sigma\kappa\delta\psi$, and use the sign convention $K=-\tfrac12\mathcal L_{\rm normal}h$ for extrinsic curvature. Take
$$
 h_{ij}=e^{2f}\delta_{ij},\quad K_{ij}=-H_0h_{ij},\quad H_0^2=(\Lambda+\kappa)/3,\quad
 u=\text{future normal},
$$
$$
 \rho_{\rm in}=1+\frac{e^{-2f}(-4\Delta f-2|\nabla f|^2)}{2\kappa},
 \qquad n_{\rm in}=\rho_{\rm in}^{1/(1+w)} .
$$
Use the same label and internal initial data as above and $\phi=b_i=0$ initially. The gates are closed. The momentum constraint holds since $H_0$ is constant and the fluid has zero spatial current. The scalar constraint is exactly $\mathcal R_h+6H_0^2=2\Lambda+2\kappa\rho_{\rm in}$. The density is positive for small $\delta$. Substitution of $f$ cancels the apparent division by zero in the data at $\epsilon=0$. All data differences lie in the source region. These are alternative admissible initial preparations. A device making them from one earlier state is not provided.

A variant can balance initial integrated resources if desired. Replace $\psi$ by $\psi(x)-\psi(x-16 e_1)$ using disjoint periodic copies. The metric and density data for the two signs are then exchanged by translation by half a period. Total proper volume, particle number and integrated initial rest energy agree. The dormant receiver susceptibility remains at the selected labels. The extra packet cannot affect the near receiver before the gates close by the causal gap and closeness to the flat reference over this finite interval. This version has two source regions.

## 4. Why the local evolution is causal

The derivative $c_s^2=p_{,n}/\rho_{,n}$ is taken at fixed labels and internal variables. On the homogeneous reference trajectory it is
$$
 c_s^2=w+\frac{\beta\eta\chi N^2}{1+w}\in[1/4,7/20] .
$$
On a neighbourhood of the trajectory on the finite operating interval, $n>0$, $\rho>|p|$, $\rho+p>0$, $\rho_{,n}>0$ and $`0<c_s^2<1`$. These are open conditions. We do not assume that this engineered equation of state is appropriate at arbitrary densities. After the gates it obeys $p=w\rho$ exactly at every positive density.

For clarity, the internal variables do not add spatial derivatives to the matter principal symbol. Use $p$ instead of $n$ as an independent variable since $p_{,n}>0$. Then
$$
 Dp+(\rho+p)c_s^2\nabla_\mu u^\mu
   =\sum_Y p_{,Y}DY ,
$$
where $Y$ runs through labels and internal variables, and all $DY$ are algebraic in the matter fields. In a comoving orthonormal frame the principal pair is
$$
 \frac{1}{(\rho+p)c_s^2}\partial_0 p+\partial_i u^i,\qquad
 (\rho+p)\partial_0 u_i+\partial_i p .
$$
This is symmetric with positive time matrix and speeds $0,\pm c_s$. The internal transport block has speed zero in the same frame. The time matrix stays positive for a timelike slicing normal since $c_s<1$. In wave coordinates the Einstein equations reduce to metric waves with algebraic matter source. Connection coefficients in the fluid equations are undifferentiated unknowns of the first-order metric reduction. Thus the combined principal system consists of the metric wave block and the symmetric fluid and transport blocks. Stress conservation and the initial constraints propagate the Einstein equations by the contracted Bianchi identity. In particular the gates change their neighbours only through local evolution. There is no instantaneous register shared by two points of the receiver.

We use the standard local existence, finite propagation and finite-interval stability results for smooth quasilinear symmetric hyperbolic systems. Here the reference trajectory is regular on $0\le t\le6$ for small $\epsilon$. Choose the wave gauge $\Box_g t=-3H_{\rm ref}(t)$ and $\Box_g x^i=0$, with unit initial lapse and zero shift. The fixed reference expansion rate makes $t$ cosmological time on the reference. This gauge source is common to the two signs and does not enter the material law.

For precision, take smooth inputs bounded at high order, for example $H^{12}$ for the first-order variables. On a compact subinterval with the coefficient bounds above, subtract two systems and estimate differences in $H^{11}$. Terms involving a coefficient difference multiply only first derivatives of a bounded $H^{12}$ solution. The symmetrized energy estimate and Gronwall give an $O(|\delta|)$ bound for the difference from the reference. Subtract the linearized evolution from the difference quotient. Taylor remainders are $O(|\delta|)$ in $H^{10}$ by product estimates, so the same estimate gives convergence there. These estimates hold on the whole finite reference interval by local continuation for close data. They apply continuously also in $\epsilon$ since the initial formulas are smooth after cancellation and the reference table uses the smooth positive-expansion branch for $\epsilon\ge0$. Sobolev embedding controls the readings and the induced fluid flow uniformly. The first variations of $z,S$ on transported particles equal their variations at the reference locations because the two background fields are identically zero.

## 5. A pulse whose feedback can be solved exactly at first order

Calculate the derivative with respect to the signed amplitude $\sigma\delta$ at zero, first at $\epsilon=0$. This is a flat comparison. The nonzero gravity solutions will follow by a strict margin. Write $d$ for the density variation, $v$ for the velocity variation and $Q$ for the writing angle variation. The metric variation vanishes in the comparison since $\kappa=0$ and its initial variation vanishes. Here $N=1$, $N'=0$, $\Theta=t$ on the reference, and the clock momentum variation is zero. Changing the gate argument does not change the linear source because its background mismatch vanishes. Up to the copy operation one obtains
$$
 \partial_t d+\nabla\cdot v=0,\qquad
 (1+w)\partial_t v+\nabla\big[w(1+w)d+\beta\eta\chi(d-Q)\big]=0,\qquad
 Q_{tt}=\beta\eta\chi(d-Q).
$$
The initial data for $d$ are $d(0)=-2\Delta\psi/(1+w)$ and $d_t(0)=0$. All the velocity and rotor variations start at zero. The pressure term proportional to $\beta$ remains in this calculation.

Before $t_0=4.9$ the density obeys the free sound equation of speed $1/2$. The seed makes $d(0,r)=2/r$ on the plateau. For $11/4\le r\le13/4$ at $t=t_0$ the outgoing radial argument $r-t_0/2$ ranges from $0.30$ to $0.80$ and the other argument $r+t_0/2$ is outside the pulse. The radial wave formula for $r d$ therefore gives
$$
 d(t_0,r)=1/r,\qquad d_t(t_0,r)=0.
$$
The region sees no periodic images. The full unit-speed backwards cones from the target shell up to $t_1=5.1$ lie over this annulus at gate entry. Throughout the cones $\eta=1$. Since $\Delta(1/r)=0$ there, an exact solution during the gate is
$$
 d=1/r,\qquad Q=U(t)/r,\qquad
 U''=\beta\chi(t)(1-U),\qquad U(t_0)=U'(t_0)=0 .
$$
In fact differentiating the continuity equation gives
$d_{tt}=w\Delta d+\beta\Delta[\eta\chi(d-Q)]/(1+w)$.
Both right-hand terms vanish in the cones. The velocity follows by integrating the pressure gradient, so continuity holds by its initial value. The pressure reaction **does** change that gradient. Its divergence vanishes in this chosen part of the wave. Local uniqueness gives the result independently of the surrounding flow.

Put $G=U'(t_1)$. The gate length is $`D_*=1/5`$ and $\int\chi=M=3/20$ by the reflection symmetry of $L$. Up to any first crossing of $U=1$ the acceleration is between zero and $\beta$, so $`0\le U\le\beta D_*^2/2=1/400`$. This rules out the crossing and gives $G>0$. A sharper bracket follows by defining

```math
 I=\int_{t_0}^{t_1}\chi(t)\int_{t_0}^{t}(t-s)\chi(s)\,ds\,dt
  =\int_{t_0}^{t_1} C(t)[M-C(t)]\,dt,\qquad C(t)=\int_{t_0}^t\chi(s)\,ds .
```

The identity follows by inserting a time between $s$ and $t$ and reversing the integrals. The part with measure $`C'(t)\,dt`$ equals $M^3/6$. The leftover measure has mass $`D_*-M`$ with integrand at most $M^2/4$. Consequently

```math
 \frac{M^3}{6}\le I\le\frac{M^3}{6}+\frac{(D_*-M)M^2}{4},\qquad
 \beta M-\beta^2 I\le G\le\beta M-\frac{399}{400}\beta^2 I .
```

The [rational checks](../../collection/Material-Signal/latch.txt) put $G$ between $38373/2048000$ and $7676409/409600000$. The first-order written value is $G/r$.

## 6. Paying for the copy

Once $\Theta>5.1$ the first latch satisfies $Dz=0$ as long as $P$ stays positive. During the copy use $\Theta$ itself as a local independent variable. Then
$$
 \frac{dR}{d\Theta}=\frac{S}{P},\qquad
 \frac{dS}{d\Theta}=\frac{\beta\xi(z-\sin R)\cos R}{P},\qquad
 \frac{dP}{d\Theta}=-\frac{\beta\xi'(z-\sin R)^2}{2P}.
$$
These exact equations involve no instantaneous measurement of spatial density or metric. They result from cancelling the same local factor $n^w$ in the material equations. The normalization of $P$ matters.

In the linear variation $P$ in the denominators is one, and $z$ has already acquired variation $G/r$. The copy equation is therefore the same forced oscillator as in §5 shifted in clock time and multiplied by $G/r$. Its momentum variation at exit is $G^2/r$. In particular the two flat derivative lower limits throughout the receiver are
$$
 \frac{G}{61/20}>\frac1{200},\qquad
 \frac{G^2}{61/20}>\frac1{10000}.
$$
By the finite-interval estimates of §4 both strict inequalities continue to hold for the derivatives at sufficiently small positive $\epsilon$. Choose any such $\epsilon$, then take sufficiently small $\delta>0$ for both signs. The two strict bounds of §1 follow for the **nonlinear coupled solutions** by the difference quotient, uniformly on the initial target shell. Positivity of $P$ and exit past $\Theta=5.6$ everywhere by $t=6$ follow by the same continuity from $\epsilon=\delta=0$. This use of a finite operating interval is important. An ordinary clock reading finite in an infinite future need not reach an arbitrarily late threshold.

The expression
$$
 P^2+S^2+\beta\xi(\Theta)(z-\sin R)^2
$$
is constant through the copy. Thus $P_{\rm before}^2-P_{\rm after}^2=S_{\rm after}^2$ given the initially zero $S$. This is an exact local transfer in the energy per particle divided by $n^w$, with the conventional factor $1/2$ in both kinetic terms. The actual energy per particle also changes by cosmological pressure work as $n$ varies. The clock has to lose a positive share to produce the charged copy. A common misconception would be to count the copy as a second independent observation. Both signs arise from the same input.

## 7. Why the latch lasts along the entire future flow

On a slice at $t=6$ all the gates have closed. With $P>0$ and $n>0$, the clock advances, and the gates cannot reopen. The remaining stress law is exactly $p=w\rho$ with $w=1/4$. The fields $P,z,S$ are advected and
$$
 F_{\rm out}=(1+P^2+z^2+S^2)/2,\qquad n=(\rho/F_{\rm out})^{1/(1+w)}.
$$
Thus any smooth post-operation Einstein–Euler development with positive density lifts back to the full material system. Indeed $`D\rho=-(1+w)\rho\,\nabla_\mu u^\mu`$ implies number conservation for this $n$. The angles and clock follow by integration along $u$, and $\Theta$ increases. The clock therefore stays outside both gates for the rest of the evolution.

Here we use an established global result, [Jared Speck, theorem 11.1 and remark 11.2.1](https://arxiv.org/pdf/1102.1501#page=66), for the Euler–Einstein equations on a three-torus with $\Lambda>0$ and constant $`0<c_s^2<1/3`$. It permits vorticity. The stability hypothesis is on the actual data **after** the operations. The temporary write-stage change of the sound speed would prevent applying that theorem to the entire history directly.

For each fixed positive $\epsilon$ above, the reference at the restart slice is an expanding spatially flat Friedmann–Lemaître–Robertson–Walker (FLRW) datum. Its pressure is positive. Absorb $\kappa$ into the fluid energy and pressure for the theorem's normalization. One may normalize the new reference scale factor and coordinate period simultaneously by a constant coordinate change and homothety. In detail, if the coordinate side is $L_0$ and the desired period $L_1$, take $B=a_{\rm FLRW}(6)L_0/L_1$ and $g'=B^{-2}g$ after the coordinate change. Use $u'=Bu$, $\Lambda'=B^2\Lambda$, $\rho'=B^2\kappa\rho$ and $p'=B^2\kappa p$. The transformed reference spatial metric is the identity and the equations have unit coupling. Change the extrinsic-curvature sign to the convention in the theorem. All rescalings are fixed for this $\epsilon$.

By §4 the induced spatial metric and extrinsic curvature, fluid pressure and spatial velocity tend in the required Sobolev norms to these data as $\delta\to0$, for example with index $N_{\rm Sob}=6$ in the stability theorem. The Einstein constraints hold throughout. Reinitialize the theorem's wave coordinates on this slice. Taking $`\delta_*(\epsilon)`$ smaller if necessary supplies the global smallness hypothesis. The resulting solution is future causally geodesically complete. The fluid curves are not in general geodesics. To see that they too have unlimited proper time, use the same theorem's uniform bound together with [the fluid estimates in §9.2](https://arxiv.org/pdf/1102.1501#page=50). The time component $u^0$ in those coordinates remains uniformly bounded above and bounded away from zero near one. Hence $\int^\infty dt/u^0=\infty$ along each trajectory. Smooth velocity and compact spatial slices allow the transported labels to be continued across every finite time. The passive internal equations are regular there. The argument requires no uniform lower bound on $`\delta_*(\epsilon)`$ as $\epsilon$ tends to zero.

It follows exactly that $\nabla_\mu(nzu^\mu)=\nabla_\mu(nSu^\mu)=0$ after the copy. The charge of each material cell, measured between any two sections of its world tube, is constant. There is no flux across a comoving side wall. This proves retention both per particle and for any initially finite receiver cell entirely inside the sign margin.

## 8. What could invalidate the interpretation?

* The record is protected by cyclic internal coordinates after the write. Adding a later torque on $q$ changes $z$, and a torque on $R$ changes $S$. Friction, heating, quantum noise and repeated backreacting interrogations have not been controlled.
* The same stability estimates make the physical density fall with expansion. With scale factor $a_{\rm FLRW}$ for the comparison solution, $n$ falls as $a_{\rm FLRW}^{-3}$ up to bounded positive factors. The energy per particle assigned to $S$ is $n^w S^2/2$ and tends to zero. Even the remaining clock advance is finite since $n^w$ is time-integrable in the accelerated future. Exact classical retention does not imply a fixed late-time readout power or an arbitrarily large number of future copies.
* The source, calibration table, clock alignment, susceptibility and initial momenta are supplied. Large data could shock or leave the causal equation-of-state regime. The proof does not derive an organism, a microscopic material or quantum gravity. It answers a more specific question about the consistency of local sign storage with the gravitational field sourced by the apparatus.
* [The script](../../collection/Material-Signal/latch.py) checks the geometric margins, gain bracket and a separate numerical integration of the reduced linear oscillator and nonlinear copy. The sample copy starts at $P=1$ to test the energy identity. The actual launch determines its own entry momentum. The check does not numerically integrate the Einstein system. The small-data and infinite-future steps are written arguments relying on the stated continuum results.
