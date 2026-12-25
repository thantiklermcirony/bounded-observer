# When two signals measure one spacetime

**Bounded Observer · R173 · Main paper · Daniel John Murray**

[Overview](README.md) · [Route algebra](Routes.lean) · [Phase response](Phase.lean) · [Energy law](Shell.lean) · [Finite motion](Motion.lean) · [Replay](rays.py) · [Output](rays.txt)

## Abstract

Consider a laboratory that moves uniformly through a region supporting several wave types. Its lengths and tick rate can change with motion. Compare phases only after the signal has returned to the same instrument. We give sufficient conditions under which agreement between moving and resting experiments forces **one quadratic energy–momentum law** for all accessible branches. A pair of different signals cancels an unknown change in the length of the apparatus. At finite speed two independent return measurements fix the clock factor and the moving spatial form. A synchronization then exists for which the interval is Lorentzian.

A single family of waves can pass *all* the closed phase tests with an exactly Galilean dispersion and suitably changing rods and clocks. A medium carried along with the apparatus gives an even wider loophole. Conservation of momentum and restoration of an internal state do not supply the phase tests.

## 1. Physical inputs

Start with a finite-dimensional real translation space $V$, its dual $`V^*`$, a time coordinate and a homogeneous patch. A covector $p$ acts on a displacement $z$ by $p(z)$. Do not identify a wave covector with an arrow using a preselected spatial metric. Use $\hbar=1$ so angular frequency and energy share units.

* Each free wave branch has a real twice continuously differentiable dispersion $E(p)$ on the tested patch and group velocity $v=dE_p\in V$. Use regular rays with positive flight durations and smoothly selectable stationary phases. For opposite-leg tests we use reciprocal branches $E(-p)=E(p)$. We assume coherent conversion for the routes used. A branch means one possible propagation law, not a claim about a fundamental particle.
* In one common laboratory chart, a steadily moving instrument of velocity $w$ has endpoints separated by $L(w)x$ at equal chart times. Its source of rest frequency $\omega$ advances at rate $\omega r(w)$ per chart time. The response is shared over the tested frequencies and branches. At rest $L=I$, $r=1$. Along $w=s u$, the first derivatives of both vanish at zero. This even response to first order is a physical restriction. Write $r''(0)=-G(u,u)$, with $G$ the symmetric bilinear negative Hessian of the clock rate at rest. Its scale and directional dependence are initially unknown.
* The ray law in the exterior does not itself depend on the motion of this equipment. Following wave phase along a translating endpoint gives
$$
 E(p_s)-s p_s(u)=\omega r(su),\qquad
 v_s-su=L(su)x/t_s .
$$
These are the moving boundary condition and group arrival equation. They use a common chart. No transformation law relating laboratory time to remote moving clocks has been imposed.
* Measure the unwrapped propagation phase $p_s(L(su)x)$. This is the spatial phase at equal chart time after factoring out the common comoving temporal phase. On a closed, stationary-frequency route local endpoint conventions cancel. For example, repeat a geometrically similar route at two lengths while maintaining the same converting devices. Subtract and divide by the length difference to remove length-independent phase shifts. Strain, history, orientation and any length-dependent delay or medium response must be checked separately. We use the resulting propagation phases, with no assumption that an arbitrary real device permits that subtraction.

The critical empirical hypothesis is a **null result**. Under uniform motion the specified closed phases agree with their rest values to the orders indicated below. A zero derivative with respect to motion is distinct from a zero phase. A preferred frame, a moving medium, independent source clocks or a feedback correction could change the test. Boundedness of the instrument does not predict a null result by itself.

## 2. First-order closed routes recover a linear map

Keep the source frequency fixed. For a leg with $p=p_0$, $x=t v$ and $`q=p'_0`$, differentiate the Doppler equation. It gives $q(v)=p(u)$. Thus the first derivative of phase is $t p(u)$. A closed path is a list of legs with $\sum t_i v_i=0$. Require its derivative to vanish for every motion direction $u$. Equivalently,

$$
 \sum_i t_i v_i=0\quad\Longrightarrow\quad\sum_i t_i p_i=0.
$$

This is also the weighted cancellation that suppresses the leading [recoil displacement](Carriage.md) on a calibrated equal-energy route. That connection needs a separate momentum account.

Use signed lists of durations as a calculation device. Let $X$ send a list to its net displacement and $Y$ to its phase slope covector. Choose reference legs whose velocities span $V$ and a linear assembly $J$ with $XJ=I$. Require enough actual routes to write every signed zero-displacement test as a difference of two accessible closed routes. For example, if arbitrary concatenations are possible and reference velocities positively span, split a signed dependence into its positive and negative lists. They end at the same displacement. Add the same return to both.

Subtract $JXr$ from any list $r$. The difference has zero travel, so $Yr=YJXr$. Define $A_\omega=YJ$. Then

$$
 \boxed{p=A_\omega v}
$$

for every accessible carrier at frequency $\omega$. Conversely this rule passes the first-order test. If each of the two closed slopes in the subtraction is bounded by $\epsilon$ in an analysis norm, the discrepancy on that particular reconstruction is at most $2\epsilon$. This does not grant a scale-independent error budget for longer paths. [Routes.lean](Routes.lean) verifies the argument, including the need for two physical routes. No negative physical duration is used.

For $N$ labelled rays of rank $d$, a set of closed comparisons spanning the signed kernel needs $N-d$ independent vector equations. A strictly positive relation containing all rays allows a basis of that size using only positive relations. Include that relation, and add enough of it to each other basis vector. Without it the paired-return procedure can take more trials. Each vector slope needs independent boost directions to resolve. Finitely many readings constrain only the chosen rays.

### Why the map is symmetric

Here are sufficient coverage conditions for a spatial dimension of at least three. One regular smooth closed strictly convex wave surface at this frequency with complete directional access suffices if its momenta span and the gradient does not vanish. Normal directions cover all rays. More generally require $A_\omega$ injective, and for any two covectors $q_1,q_2$ an accessible velocity $v$ which both annihilate, with both corresponding tangent derivatives accessible. A full surface supplies injectivity since the momenta span and the spaces have equal dimension.

Vary $p$ on its fixed-frequency surface. For any tangent $q$, $q(v)=0$ and differentiation gives $q=A_\omega H q$, with $H=d^2E_p$ acting from covectors to vectors. Thus $A_\omega^{-1}q=H q$. Take two such tangents at the same ray. Since $H$ is symmetric, $q_1(A_\omega^{-1}q_2)=q_2(A_\omega^{-1}q_1)$. The coverage condition now gives symmetry of the inverse, hence of $A_\omega$. This is the tangent test in [Routes.symmetric](Routes.lean). The derivative is a limit of fixed-frequency comparisons. A finite set of rays alone does not establish it.

Alternatively, for a smooth regular closed surface bounding a body of positive volume, the vector $A_\omega^{-1}p$ is normal to its boundary. In any auxiliary coordinate chart the integral of $`n_i(A_\omega^{-1}p)_j-n_j(A_\omega^{-1}p)_i`$ over that surface is zero. By the divergence theorem it is also the volume times the antisymmetric difference of the two matrix entries. This written argument covers dimension two. The auxiliary coordinates specify no physical metric.

## 3. Two transverse returns remove the rod response

There is still a different unknown matrix $A_\omega$ at each frequency. The next measurement connects them.

Take a boost direction $u$ and a ray transverse in the precise sense $p(u)=0$. Put $A=A_\omega$, $`q=p'_0`$, $`b=p''_0`$. Since $q(v)=0$, the variation lies in the tangent space of the rest surface. Differentiating the group arrival equation gives $H q=u+\beta v$ for some scalar $\beta$ from the change in flight time. The preceding tangent result gives

$$
 q=A(u+\beta v)=A u+\beta p,\qquad q(u)=(A u)(u).
$$

Differentiating the Doppler equation again gives

$$
 b(v)+q(H q)=-\omega G(u,u)+2q(u),\qquad
 b(v)=(A u)(u)-\omega G(u,u).
$$

Let $`R=d^2 L(su)/ds^2|_0`$. The second derivative of the measured phase divided by the rest flight time is therefore

$$
 Y=(A u)(u)-\omega G(u,u)+p(R v).
$$

With reciprocal opposite legs, their first derivatives cancel and the two second derivatives are equal. Indeed the opposite momentum at $s$ is the negative of the first at $-s$ through second order, by the stationary equations and identical zeroth, first and second apparatus responses. Use a smooth, locally unique ray continuation. Thus $Y$ can be measured from the second derivative of the **whole round trip** divided by twice the rest flight time. The zero test needs no independent one-way travel time.

Now take two rays at the **same** $\omega$ along the same rod, with $v_2=\lambda v_1$, $\lambda>0$, $\lambda^2\ne1$. The first-order result forces $p_2=\lambda p_1$. The two measurements are

$$
 Y_1=D+c,\qquad Y_2=D+\lambda^2 c,\qquad
 D=(A u)(u)-\omega G(u,u),\qquad c=p_1(Rv_1).
$$

Consequently

$$
 D=\frac{\lambda^2Y_1-Y_2}{\lambda^2-1}.
$$

If both vanish, $D=0$ whatever the rod curvature. For nonzero residuals the absolute bound is $(\lambda^2|Y_1|+|Y_2|)/|\lambda^2-1|$ when the scaling is exact. Near equal speeds the test becomes badly conditioned. The absolute calibration of $\lambda$ need not be known for the exact null inference if distinct speeds have been established.

Require such a pair for enough $u$ to determine a symmetric quadratic form. One choice in dimension $d$ is the $d$ basis directions and their pairwise sums. In the formal statement we supply the test for every nonzero direction. Polarizing and using symmetry gives

$$
 \boxed{A_\omega=\omega G,\qquad p=\omega Gv.}
$$

[Phase.lean](Phase.lean) checks the differentiation identities and cancellation. Its ray data take the tangent access, direction response and normalized second derivatives as inputs. The physical identification of those data from a reciprocal experiment is the argument just given.

## 4. The energy law

The same rest clock Hessian serves at all tested frequencies. Where the calibration rays span and $A_\omega$ is invertible, so is $G$. If the available rays in every direction obey $p(v)>0$ at positive energy, then $G$ is positive definite. This positivity is needed for the spacetime interpretation. It follows, for instance, for regular outward normals of closed convex surfaces surrounding zero.

Set $K=G^{-1}$. At every tested momentum $p$,

```math
 Kp=E(p)\,dE_p,\qquad
 d\big(E(p)^2-p(Kp)\big)=0 .
```

Therefore on each connected smooth patch covered by the tests,

$$
 \boxed{E_j(p)^2=p(Kp)+\mu_j.}
$$

The constants can differ by branch. If the patch extends continuously to rest at positive rest energy $m_j$, then $\mu_j=m_j^2$. If the energy tends to zero there, $\mu_j=0$. A patch separated from zero alone does not even fix the sign. [Shell.dispersion](Shell.lean) verifies constancy along differentiable paths under the tests. It takes a symmetric invertible clock form. The entrance argument for symmetry, invertibility and positivity is stated separately above.

This rules out many proposed energy laws conditional on the measurements. It does not force the number of branches, their rest energies or which conversions nature permits. Different group speeds at fixed energy are expected for different gaps. A common principal cone never requires two massive packets to arrive simultaneously.

### A physical return signal makes the comparison smaller

If one reference carrier already satisfies $Kp_0=\omega v_0$, arrange an unknown leg of unit duration with velocity $v$ and a calibrated return lasting $t>0$, with $v+t v_0=0$. The first derivative of the closed phase vanishes in all directions precisely when $p+t p_0=0$. Hence $Kp=\omega v$. [Relay.lean](Relay.lean) checks this and the error estimate

```math
 \|Kp-\omega v\|\le \|K\|\,\|p+t p_0\|+|\omega|\,\|v+t v_0\|.
```

Use only norms with a known calibration. An imperfect reference adds $`t\|Kp_0-\omega v_0\|`$. This route does not need a pair of transverse rays for every newly tested carrier. A coherent conversion between the reference and the new carrier with restored auxiliary records remains essential. A material that absorbs a charge, acquires momentum or carries distinguishing information requires a new analysis.

## 5. From finite motion to the interval

A second-order result near one reference state does not determine finite motion. Now test the actual round-trip phase at the velocity of interest. This is an additional measurement. Keep both sampled rays in the calibrated dispersion patch. For rest interval $x$, set

$$
 z=L(w)x,\quad g=G(x,x),\quad d=1-G(w,w)>0,
 \quad a=G(w,z),\quad b=G(z,z)>0,\quad n=\mu/\omega^2<1 .
$$

Here $d$ denotes a speed factor, not a dimension. Write $y=E/\omega>0$, $s=1/t>0$. At the moving stationary point $v=w+s z$, $p=E Gv$. Thus the normalized outgoing phase $h=p(z)/\omega$ obeys

$$
 y(d-sa)=r,\qquad y^2(d-2sa-s^2 b)=n,\qquad h=y(a+s b).
$$

Eliminating $s,y$ gives

$$
 d h-r a=y s(a^2+d b)>0,\qquad
 (d h-r a)^2=(r^2-d n)(a^2+d b).
$$

The opposite leg reverses $a$. Positivity selects the same square root. The squared mean of the normalized phases is

$$
 F_n=\left(\frac{h_++h_-}{2}\right)^2
 =\left(\frac{r^2}{d}-n\right)\left(b+\frac{a^2}{d}\right).
$$

At rest this is $(1-n)g$. Two different known ratios $n_1,n_2$ along one rod determine both factors. Put $H=b+a^2/d$ and $R=r^2/d$. Then

$$
 H=\frac{F_{n_1}-F_{n_2}}{n_2-n_1},\qquad R=F_{n_1}/H+n_1.
$$

One gapped branch at two frequencies suffices here once its energy law has been separately established. If the readings equal their rest values, $H=g$ and $R=1$. The positive rate is $r=\sqrt d$. With this rate, one test at each remaining direction fixes the corresponding $H$. In three spatial dimensions seven scalar returns suffice at this speed, six spanning the symmetric form and one repeated with another $n$. This count excludes the prerequisites used to calibrate the dispersion, speed and ratios. Equal absolute errors $\epsilon$ in $F$ give an error at most $2\epsilon/|n_2-n_1|$ in $H$. The [interactive demonstration](index.html) exhibits this sensitivity.

Increments in the original chart have spatial part $`w\,dt+Lx`$. Define the moving time increment

```math
 d\tau=r\,dt-G(w,Lx)/r .
```

The second term sets the relative clock offsets at separated points. Direct expansion using the two readings gives

```math
 \boxed{dt^2-G(w\,dt+Lx,w\,dt+Lx)=d\tau^2-G(x,x).}
```

[Motion.interval](Motion.lean) checks the scalar identity for every time increment on a tested displacement. Polarization extends it to the measured spatial basis. In a frame aligned with the motion a representative $L$ shortens the parallel component by $\sqrt d$ and preserves transverse lengths. A rotation in the rest metric remains free. Explicitly $`Lx=x-w\,G(w,x)/(1+\sqrt d)`$ works. This synchronization makes one-way phases agree as well, since the remaining linear phase is $\omega a/r$. Closed readings cannot uniquely choose a synchronization. No common temporal ordering of separated spacelike events was measured.

## 6. Tests that almost work

**A whole nonlinear family evades first order.** Let $e=\sqrt{\mu+p(Kp)}$, $E=f(e)$ for the same increasing $f$ on all species. Then $p=(e/f'(e))Gv$ at each fixed frequency. Every first-order measurement above passes. The transverse test requires $e/f'(e)=f(e)$ for this choice of clock curvature. This gives $f(e)^2=e^2+\mathrm{constant}$. The [numerical solver](rays.py) uses $f(e)=e+0.03e^3$, applies a common additional rod deformation and recovers ratios near 0.7893, 0.7009 and 0.5951 instead of one. It solves the group and Doppler equations directly, including 180 oblique finite-motion examples.

**One branch can pass all orders.** Consider a wave with $E=m_0+p(Kp)/(2M)$, $m_0,M>0$, and choose

$$
 r=1-M G(w,w)/(2m_0)>0,\qquad L=r^{-1/2}I,\qquad G=K^{-1}.
$$

Here $G$ in this example first labels the kinetic reference form. The inferred clock Hessian is $(M/m_0)G$. The moving surface is centered at $M Gw$ with squared radius $2Mr(\omega-m_0)$ in the dual form. The rod expansion cancels the change of radius. The center contributes a linear endpoint phase that cancels around every closed route at fixed frequency. This is an exact countermodel even with a continuum of frequencies. It lacks two distinct transverse responses at a common frequency. A null clock test with too little coverage can be perfectly reproducible and still infer the wrong mechanics.

**The laboratory can carry its own medium.** If instead the dispersion law in the chart changes with the equipment as $`E_w(p)=p(w)+r(w)E_0(L(w)^*p)`$, every comoving stationary phase reduces to the rest experiment for any $E_0$. The derivative of this law gives the corresponding transformed group direction. This evades even multiple species. It violates the autonomous exterior assumption in §1. A repeat in a common free propagation region with independent moving endpoints is essential. In a real resonator, walls and dielectric materials require a separate model.

**What is established.** These are implications among measurements and model assumptions. The account starts with translation, wave phase, coherence, a common source response, smooth rays and access. No graph limit, quantum field dynamics or gravity has been inferred from a memory bound. Nor has a common Lorentz law been assumed to compute $E$. In particular the logic does not run from a completed clock alone to all of physics.

## Context and related tests

The relation between closed-path timing and one-way synchronization is discussed by [Minguzzi and Macdonald](https://arxiv.org/abs/gr-qc/0211091). Our input is a phase response with unknown dispersions. [Hertzberg and Sandora](https://arxiv.org/abs/1704.05071) obtain special-relativistic dispersion by a separate soft-graviton argument. [Michimura and colleagues](https://arxiv.org/abs/1303.6709) test directional frequency shifts in an asymmetric resonator. Such a measurement constrains a specific apparatus. It does not by itself implement the two-signal vacuum conditions. See [rotation data](Rotation.md), [rest balance for fields](Bulk.md) and [moving matter](Matter.md). No priority claim or new physical measurement is made here.
