# A signal from inside a clock medium

[Guide](A-Signal-From-Inside.pdf) · [Shared phase](SharedClock.md) · [Material bound](RadialMatter.md) · [Receiver](PressurePort.md) · [Proofs](LocalSignal.lean) · [Checks](LocalSignal.py) · [Output](LocalSignal.txt)

Give each small part of a ball its own oscillator. Displace them before the run. The clocks make a stress, the stress launches a wave, and that wave pushes back on the clocks. Two shells outside the ball take a difference reading. Can they tell which way the clocks were displaced?

**[P] Yes in the following linear quantum medium.** The equations have positive energy and finite signal speed. They fix the strengths of the clocks, a bound on their departure from free motion and the noise of the receiving mode. The exterior mean sign score exceeds 0.70 in a specified calibration. We give a 256-trial proposal. No experiment has been run.

This tackles a different physical issue from [FreeCenter](FreeCenter.md). That paper conserves the total momentum of a translating body with a spatially extended two-state switch. Here the clocks interact locally through the field and the supporting medium has fixed position. Combining these properties in one physical body remains open. The stored oscillator energy can be large. We specify a material response and a linear scalar test field. We have no derivation of this constitutive law from ordinary particles or of universal gravity from it.

## 1. A field and a collection of local clocks

Use $c=\hbar=1$, length in one light travel time, and energies in inverse periods. Use the scalar normalization of [LiveTest](LiveTest.md). Let $\phi$ denote the scalar amplitude, $y$ the real local oscillator coordinate and $\lambda(x)$ a fixed radial response of compact support with $0\le\lambda\le l<1$. Write
$$
 b=(1-\lambda^2)^{1/2},\qquad A=b^{-2},\qquad Q=\lambda y,\qquad \psi=\phi+Q .
$$
Use the time-independent Lagrangian density
$$
 {\cal L}=\tfrac12\left(A\dot\phi^2+\dot y^2-|\nabla(\phi+\lambda y)|^2-\omega^2 y^2\right). \tag{1}
$$
The derivative in (1) acts on the whole product. The mixed term in the potential is $`-\int \phi\,\Delta Q`$. Thus the direct source is the pressure charge $-\Delta Q/\sqrt{4\pi}$ of [PressurePort](PressurePort.md), including its sign. The gradient square adds a material energy. The change of inertia $A-1$ is another part of the device and is kept throughout the calculation. No time pulse is inserted into (1).

The equations and a local conserved energy current are

```math
 A\ddot\phi=\Delta\psi,\qquad
 \ddot y+\omega^2y=\lambda\Delta\psi,\qquad
 e=\tfrac12(A\dot\phi^2+\dot y^2+|\nabla\psi|^2+\omega^2y^2),\quad
 j=-\dot\psi\,\nabla\psi .
```

Direct differentiation gives $\partial_t e+\nabla\cdot j=0$. Since $1/A+\lambda^2=1$, Cauchy–Schwarz gives $\dot\psi^2\le A\dot\phi^2+\dot y^2$, so $|j|\le e$. Integration on backward cones shows that differences with zero data there vanish. This argument includes spatially varying $\lambda$.

**What causality costs in this family.** Hold the potential in (1) fixed and allow general positive $A$. The nonzero squared characteristic speed at frozen coefficients is $1/A+\lambda^2$, the eigenvalue of a rank-one matrix on the normalized coordinates $(\sqrt A\phi,y)$. Simply adding the pressure to the vacuum inertia gives a speed above one whenever $\lambda\ne0$. The least admissible correction within this ansatz obeys $A(1-\lambda^2)=1$. A different kinetic mixing or material action needs its own test. At fixed initial stress $Q_i$, the potential energy density $e_i=\omega^2 Q_i^2/(2\lambda^2)$ already requires
$$
 e_i(A-1)\ge A\omega^2 Q_i^2/2
$$
at nonzero coupling. Reducing the loading of the field while holding the signal fixed has a cost.

## 2. Solve with the reaction of the field included

Rotate the kinetic coordinates pointwise to
$$
 \psi=\phi+\lambda y,\qquad u=-\lambda\phi/b+b y,\qquad y=\lambda\psi+b u .
$$
The kinetic term becomes $\dot\psi^2+\dot u^2$ inside the half factor. Only $\psi$ has a gradient term. In these variables the potential quadratic form and equations are

```math
 \langle X,VX\rangle=\int\big(|\nabla\psi|^2+\omega^2|\lambda\psi+b u|^2\big)\,d^3x,\quad X=(\psi,u),
```

$$
 (\partial_t^2-\Delta)\psi=-\omega^2 Q,\qquad
 \ddot u=-\omega^2 b y. \tag{2}
$$
This is a wave and a local oscillator coupled by bounded multiplication. On the whole space $V$ is a bounded symmetric perturbation of $\mathrm{diag}(-\Delta,0)$, positive with no square-integrable zero eigenvector. Spectral evolution or the convergent finite-time integral iteration of (2) gives the solution. The rotation eliminates any need for boundary prescriptions for gradients of a discontinuous $\lambda$. With a step, use the energy domain $\psi\in H^1,\ u\in L^2$. Smooth tapers also work.

**Preparation.** Put $\omega=2\pi$ and $l=10^{-4}$. Set $\lambda=l$ through radius $d=1/20$, tapering to zero by $3/50$. Use the normalized six-shell profile $W$ of [Mass](Mass.md) with outer radius $d$. For the two classical sign choices $z=\pm1$ prepare
$$
 \psi_i=\dot\psi_i=\dot u_i=0,\qquad
 Q_i=-z\sqrt\pi W,\qquad u_i=Q_i/(l b)
$$
where $u_i$ is zero off the support. Then $\phi_i=-Q_i$ is an initial local contact field. The emitted wave has no incoming mean. The device was loaded before zero, including this field. Subtracting the initial constant charge, the reference change would be $z\sqrt\pi W(1-\cos\omega t)$ if the oscillators moved freely. This is precisely the mean charge scale of the unit derivative port driven by $\sin^2(\pi t)$. There is no common unknown qubit state. Both preparations are displacements under the **same Hamiltonian**.

The energy above the reference, including the initial field profile, is

```math
 E_i=\omega^2\pi\|W\|_2^2/(2l^2)<2.15\cdot10^{14}.
```

Here $`\|W\|_2^2\le\|W\|_\infty<4.3/d^3`$. The large number is in units of $\hbar/T_{\rm physical}$. It is not a bound on resting mass, construction or reset cost. The mean energy travels with the wave and the source cannot also return all its initial energy. No perfect return is imposed.

**Backreaction estimate.** Put $D(t)=Q(t)-Q_i\cos(\omega t)$. From the actual oscillator equation,
$$
 \ddot D+\omega^2D=\lambda^2 A\ddot\phi,\quad D(0)=\dot D(0)=0 .
$$
Integrate the cosine convolution for $\dot D$ by parts, using $\dot\phi(0)=0$. Energy conservation gives

```math
 \sup_{0\le t\le1}\|\dot D(t)\|_2
 \le \frac{l^2}{1-l^2}(1+\omega)\sqrt{2E_i}.
```

The detector samples different source times at different points. For **every** measurable $0\le t(x)\le1$, integrate $\dot D$ from zero and apply spatial Cauchy–Schwarz on the ball of volume $V_b=4\pi(3/50)^3/3$. This gives

```math
 \frac1{\sqrt\pi}\int |D(t(x),x)|\,d^3x
 \le \sqrt{V_b}\|W\|_2\frac{l\omega(1+\omega)}{1-l^2}<0.028 . \tag{3}
```

The estimates use $`\sqrt{V_b}\|W\|_2<6`$ and $\omega(1+\omega)<46$. They control the integrated signal error, not pointwise derivatives of the pressure. The argument can be read on smooth data followed by the energy limit. The integrated time derivative controls the tilted evaluations in that limit.

## 3. Two shells and one bounded reading

Take any nonnegative time weight $h$ of unit integral supported in $[1.49,1.51]$. Use two normalized uniform volume densities $f_1,f_2$ on the spherical shells
$$
 0.96\le R\le1.04,\qquad 1.64\le R\le1.72 .
$$
Set $f=f_1-f_2$ and $`Y=\int h(t) f(x)\phi(t,x)\,dt\,d^3x`$. The receiver is outside the clock medium where $\phi=\psi$. The outer shell has no sign-dependent mean at these times by finite propagation. On the inner shell radial symmetry gives the exact exterior retarded identity

```math
 4\pi R\,\psi(t,R)=-\omega^2\int Q(t-R+n\cdot x,x)\,d^3x,\qquad |n|=1 .
```

To see it, integrate the retarded Green function over angles at each source radius $`r<R`$. The substitution from angle to distance cancels the inverse distance and leaves the uniform delay interval $[R-r,R+r]$. All source times in the integral are between zero and one. On the support of $Q_i$ they lie in $[0.40,0.60]$.

Let $\mu=-z\langle Y\rangle_z$ in the displaced states below. The free part has a common sign because $-\cos(\omega t_{\rm source})\ge1-(\omega/10)^2/2$. Equation (3) changes its normalized strength by at most 0.028. Hence
$$
 4<\frac{\pi^{3/2}}{1.04}\left(1-\frac{(2\pi)^2}{200}-0.028\right)
 \le\mu\le\frac{\pi^{3/2}}{0.96}(1+0.028)<6 . \tag{4}
$$
This bound includes every normalized positive temporal weight within the window. It uses no far-field approximation and no abrupt termination of the source. The independent radial simulation in [LocalSignal.py](LocalSignal.py) uses a step at the outer edge of the medium. The signed point readings at radius one and time 1.5 are 5.55349 and 5.55318 at the two mesh sizes. Those values illustrate (4), without entering its proof.

## 4. Quantize the whole linear medium

Take the Gaussian ground representation of the coupled canonical system with stiffness $V$. One-particle frequency is $\sqrt V$. The position variance in a real test vector $F$ is $\langle F,V^{-1/2}F\rangle/2$. This follows by the spectral theorem from the oscillator variance $1/(2\omega_{\rm mode})$. It suffices to start with finite spectral cutoffs, remove them on finite-variance tests and use the corresponding Weyl observables. For $F=(f,0)$ the static form is exactly
$$
 \langle F,V^{-1}F\rangle=\langle f,(-\Delta)^{-1} f\rangle .
$$
Use the supremum of $2\langle F,X\rangle-\langle X,VX\rangle$ and minimize the spring energy at each fixed $\psi$ by $u=-\lambda\psi/b$. This is a form identity even in the absence of a bounded inverse. No zero mode contributes. The right side is finite for our shells. Our initial position displacement has finite norm and potential energy, hence finite $`\|V^{1/4}X_i\|`$ by Cauchy–Schwarz. Its Weyl displacement of the ground state exists. It can be specified by the local momentum smear of $u$ on the preparation surface. This is a common correlated vacuum, not a product of independent bare oscillators. Preparation is an assumption.

The two displaced states follow (2) in their means exactly. Their covariance remains the stationary one. The field commutator is a scalar multiple of the identity, with the same wave response and causal support as (2). Thus coupling to this medium need not erase the reaction of the receiver or insert a nonlocal clock operator. Normal ordering with respect to the coupled vacuum makes the energy expectation difference from the vacuum equal to the classical energy of the displacement.

For the specified uniform shell averages,

```math
 \|f\|_2^2<3/2,\quad
 \langle f,(-\Delta)^{-1} f\rangle<1/12,\quad
 \mathrm{Var}\,Y\le\tfrac12\|f\|_2\sqrt{\langle f,(-\Delta)^{-1}f\rangle}<0.18 .
```

The norm bound uses the inverse shell volumes. The radial Newton kernel is $1/(4\pi\max(R,R'))$. With one positive and one negative shell, the outer self contribution is at most the cross integral before its factor of two. Drop the net negative terms and use $1/(4\pi\cdot0.96)$ for the inner shell. The final inequality follows by spectral Cauchy–Schwarz and the triangle inequality for the time average of translates with equal variance. These bounds use the noise in the **interacting** ground state.

## 5. Record, energy and sampling

Use the receiver of [PressurePort](PressurePort.md) with a degenerate tag initially along $+X$ and the perturbation $a Z h(t)\int f\phi$, $a=0.1$. Time ordering of the linear field only adds a common phase, since the commutator is central and $Z^2=1$. The two conditional evolutions therefore differ by a Weyl operator with argument $2aY$. Choose the output orientation so that multiplying the observed sign by $-z$ gives a score $S$ with

```math
 \mathbb E S=e^{-2a^2\mathrm{Var}\,Y}\sin(2a\mu)>0.70 . \tag{5}
```

Indeed $0.8<2a\mu<1.2$, $\sin(0.8)>0.71$, and the visibility exceeds 0.996. These are fixed settings. The detector need not measure an unbounded field. A local realization of the read operation at the effective field level is given in the companion note. The mean extra excitation energy of the combined medium and field from this read, averaged over both tag signs, is at most $`a^2\|f\|^2/2<0.0075`$. An instantaneous normalized kick shifts the canonical momentum by $\mp a f$. For a spread pulse sum the propagated kicks in the square root of the energy norm. The nonnegative weights integrate to one, and the cross term with the input cancels in the sign average. A controller and its reset must pay for the read.

The comparison hypothesis is zero correlation with the hidden preparation sign. It holds in a calibrated linear tensor-only response to the compact pressure port with no additional sign channel, as explained in [PressurePort](PressurePort.md). It would also hold for a disconnected receiver. It cannot be inferred from a name assigned to a theory.

**Proposed trial.** Choose $z$ fairly and independently each run. Provide no copy to the receiver. Compare the signs later. Require independent recorded trials including detector failures and resets of the coupled initial field, stable calibration and a total absolute bias of at most 0.05 on the sign score in each hypothesis. Fix a binary assignment for every missing observation within that budget. Use 256 trials and classify as a positive signal for sample mean at least 0.35. With possible recorded means at most 0.05 or at least 0.65, each wrong decision has probability bounded by
$$
 \exp\big(-256(0.30)^2/2\big)<10^{-5}.
$$
The estimate follows by integrating the tilted variance bound one twice for the log moment-generating function of a binary sign. It is conditional on the specified effect size and error model. A small scalar admixture could give an entirely different sample requirement.

**Audit.** [LocalSignal.lean](LocalSignal.lean) checks algebraic identities, the cone and energy inequalities and numerical implications, also used in the pressure and clock notes. The field construction, quantization and measurement identification are analytic arguments. [LocalSignal.py](LocalSignal.py) checks the rational margins and two finite meshes. The calculation assumes a reversible, lossless continuum, a background spatial metric, linear quantum mechanics, known preparation and receiver couplings. In particular the fixed susceptibility profile exchanges momentum with its supports. There is no demonstration that the same apparatus realizes the free translating model, the earlier two-state switch or the universal stress of gravity.

For context, coupled material oscillators and a propagating field are familiar in [Hopfield-type models](https://arxiv.org/abs/1411.7866). The value of making detector degrees of freedom local has been studied in [localized quantum field probes](https://arxiv.org/abs/2308.11698). The scalar action here is a specified test model with its own kinetic cost and observable bounds.
