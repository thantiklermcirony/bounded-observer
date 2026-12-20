# What two clocks outside the moving surface can read

[Guide](Clocks-That-Weigh.pdf) · [Action and stability](MetricBody.md) · [Background phase](Background.md) · [Pressure source](PressurePort.md) · [Proof checks](MetricBody.lean) · [Arithmetic](TwoShell.py) · [Output](TwoShell.txt)

Choose a sign before the run and load a radial mode of a small body. Let clocks at two radii run for the same interval of reference time. The first shell receives a signal. The second is still beyond the wavefront. Can the difference in elapsed time reveal the sign?

**[P] A conditional prediction.** In the quadratic radial dynamics of [MetricBody](MetricBody.md), a specified loading gives a field integral between 0.80 and 0.94 in magnitude. The variance in the coupled ground representation is below 0.18. For an ideal energy comparison the sign score exceeds 0.75. A proposed 256-trial screen is included. There are no recorded trials.

The mechanism uses **one coupling to the material metric**. Motion, compression, clock energy and reaction are in the second variation of a common action. The response is a conformal scalar and has the wrong bending of light. The test compares that explicitly strong rival against zero sign correlation. It does not purport to distinguish small corrections still allowed by solar measurements.

## 1. Prepare an acoustic and internal mode together

Keep $R=1/10$, $\lambda=10^{-15}$ and the notation of MetricBody. Put $\Omega=2\pi$. For a normalized density $W$ take the convolution of six spherical shells of radius $1/120$ from [Mass](Mass.md). Its support ends at $1/20$. In reference coordinates define

```math
 P=\sqrt{\pi}\,\Omega^2 W/2,\quad X=\nabla P/\Omega^2,\quad
 D_*=\nabla\cdot X=\Delta P/\Omega^2 .
```

Choose a smooth radial $Y$ equal to $10^9$ out to radius $1/20$, tapering to zero by $3/50$, with $0\le Y\le10^9$. On the support of $P$ set

```math
 \kappa=(P+D_*/2)/Y,\qquad
 m^2=\Omega^2+\kappa D_*/Y .
```

Outside set $\kappa=0$, $m^2=\Omega^2$. The profile bounds in Mass give $|P|<1.4\cdot10^6$, $|X|<1.8\cdot10^6$ and $`|D_*|<7.5\cdot10^8`$. In particular $|\kappa|<0.4$ and $`38<m^2<41`$ as required. Derivatives in the weak equations are sufficient.

For sign $z=\pm1$ take initial data from the following **comparison path** with all velocities zero at time zero,
$$
 x_0=zX\cos(\Omega t)/\lambda,\qquad
 y_0=zY\cos(\Omega t)/\lambda .
$$
The flat strain pressure is $-D_0/2+\kappa y_0=zP\cos(\Omega t)/\lambda$, $D_0=\nabla\cdot x_0$. Its gradient accelerates the body exactly as required by $\ddot x_0$. Likewise $\ddot y_0=-m^2 y_0+\kappa D_0$. Both hold when the perturbation of the metric in the material equation is set to zero. The two parts of the source are not arbitrary prescribed time functions. They solve a free material mode, and the discrepancy from the full interacting solution will be bounded.

The trace contribution of this motion in the scalar equation is

```math
 -3\lambda b_0=z(3P+D_*)\cos(\Omega t),\qquad b_0=D_0/6-\kappa y_0 .
```

Here $b_0$ excludes the change of local metric. The term $`D_*`$ accounts for moved mass. Keeping pressure alone would give a wrong answer.

Use $L=\partial_t^2-\Delta$. Take
$$
 \phi_0=-z P\cos(\Omega t)/\Omega^2+\psi_0,\qquad
 L\psi_0=2zP\cos(\Omega t),\qquad \psi_0(0)=\dot\psi_0(0)=0 .
$$
The compact first term contributes $`z(P+D_*)\cos(\Omega t)`$ to $L\phi_0$. Thus $\phi_0$ solves the comparison field equation exactly. Its nonzero initial profile is a specified compact preparation and is counted in the energy. Only the outgoing part reaches the clocks.

**Cost.** The initial displacement in the actual quadratic theory has energy $a(U_0(0),U_0(0))/2$, with $a$ from (3) in MetricBody. It is finite but large, below $10^{50}$ in inverse period units by direct substitution of the supremum bounds on a ball of volume less than one. This construction uses a macroscopically loaded mode, not the passive ground-to-first transition excluded in [RadialMatter](RadialMatter.md). Taking $\beta$ arbitrarily small with $\lambda$ fixed increases $\rho_c=\lambda^2/\beta^2$. Then the fractional initial strain and oscillator energy compared with rest energy can be made small. For instance $\beta=10^{-50}$ makes $\rho_c=10^{70}$ and $|D_0|/\sqrt{\rho_c}<10^{-11}$ at preparation. This scaling changes the physical period in Planck units. Small initial strain alone does not give a nonlinear error estimate.

## 2. Bound the change from gravity and surface motion

Write $\mathcal A$ for the positive radial stiffness associated with (3). Use the energy seminorm $`|V|_a=\|\sqrt{\mathcal A}V\|`$ and its dual. There is no radial kernel. For a test $V=(v,\xi,u)$ with $`|V|_a\le1`$, (4) and the trace estimates imply

```math
 \|\nabla v\|\le2,\quad\|v\|_{B_R},\|v\|_\partial\le2,\quad
 \|\nabla\cdot\xi\|,\|\xi\|,\|\xi_n\|_\partial\le2,\quad\|u\|\le1,\quad
 \|H_V\|\le 8\lambda ,
```

where $H_V=3(\lambda v+\xi\cdot\nabla s_0)$. The bounds also hold by density on the homogeneous energy completion.

Let $H_0=3(\lambda\phi_0+x_0\cdot\nabla s_0)$ in this note. Insert the comparison solution in the full equations and subtract the solved equations. The remaining forcing in weak form, up to an overall sign, is

```math
 \begin{aligned}
 {\cal R}(t)[V]={}&\int_{B_R} 3b_0\,\xi\cdot\nabla s_0+
 H_0(C\nabla\cdot\xi-\kappa u+C H_V)+4\lambda^2 w\phi_0 v\,d^3a\\
 &+\lambda\int_{\partial B_R}\phi_0\,\xi_n .
 \end{aligned} \tag{1}
```

The source $3\lambda b_0 v$ already belongs to the solved field equation. The comparison displacement and pressure vanish at the boundary, while $\phi_0$ there need not vanish. We retain the last term.

Here are loose uniform bounds for $`0\le t\le T_*=5/4`$, valid for each indicated quantity and its **first time derivative**,

```math
 \|\lambda b_0\|<10^{10},\quad
 \|\lambda x_0\|<10^8,\qquad
 \|\nabla\phi_0\|<10^8 .
```

For the wave part use the free energy estimate $`\|\nabla\psi_0\|\le2T_*\|P\|`$ and apply it again to $\dot\psi_0$ with initial velocity $2zP$ and driving force of norm at most $`2\Omega\|P\|`$. Add the compact term bounded by $`\|X\|`$ or $`\Omega\|X\|`$. All material $L^2$ bounds use support volume less than one. Radial integration controls the field norm on the ball and its trace by the gradient. Since $|\nabla s_0|\le\lambda^2/3$, we obtain $`\|H_0\|,\|\dot H_0\|\le 4\cdot10^8\lambda`$. Cauchy–Schwarz in (1) gives

```math
 \|\mathcal R(t)\|_{a^*},\ \|\dot{\mathcal R}(t)\|_{a^*}\le10^{11}\lambda=10^{-4}.
```

The error $E=U-U_0$ starts from zero displacement and velocity. For the equation $\ddot E+\mathcal A E=-\mathcal R$ integrate the sine propagator by parts in time. On any finite spectral interval away from zero, the three terms in $\sqrt{\mathcal A}E$ are, up to signs, $\mathcal A^{-1/2}\mathcal R(t)$, its initial counterpart propagated by the cosine, and the time integral of the cosine applied to $\mathcal A^{-1/2}\dot{\mathcal R}$. The dual bounds allow the cutoffs to be removed in norm. Consequently

```math
 |E(t)|_a\le(2+T_*)10^{-4}. \tag{2}
```

This estimate is for the displacement away from an interacting comparison, not a bound on the relative force error near a zero of the force. It includes the wave returning to the free surface.

## 3. An elapsed-time comparison

Use normalized uniform volume densities $f_1,f_2$ on radii $[0.96,1.04]$ and $[1.64,1.72]$, and put $f=f_1-f_2$. For clocks at rest in the specified field coordinates,

```math
 d\tau=e^{s_0(r)}(1+\beta\phi)\,dt
```

to first order. Calibrate the rate at each reference radius by $e^{-s_0(r)}$. The common static lapse is known. Subtract the reference and divide the integrated difference by $\beta$ to obtain

```math
 Y_{\rm obs}=\int_0^{T_*}\int f(x)\phi(t,x)\,d^3x\,dt .
```

This uses supplied start and end times in background coordinates. It does not explain how to build an absolute time standard from finite internal records.

For the comparison solution the outer shell remains before first arrival. On the inner shell, $`T_*>r+1/20`$. The retarded time integral of $\cos(\Omega t)$ is a sine divided by $\Omega$. The radial Green function average cancels the inverse distance exactly as in [LocalSignal, section 3](LocalSignal.md), giving

```math
 z\int_0^{T_*}\phi_0(t,r)\,dt=
 \frac{\sqrt{\pi}}{2r}\widehat W(\Omega)\sin(\Omega(T_*-r)).
```

Here $\widehat W(\Omega)=\mathrm{sinc}^6(\Omega/120)\ge1-(\Omega/20)^2/6$ using radial symmetry and support. The sine is at least $1-(0.04\Omega)^2/2$. Hence the signed shell average lies between 0.81 and 0.93. None of the preparation contact field is sampled.

For $F=(f,0,0)$ the quadratic bound (4) gives
$$
 \langle F,\mathcal A^{-1}F\rangle
 \le\frac{100}{99}\langle f,(-\Delta)^{-1}f\rangle<\frac{389}{9900}.
$$
This is the dual norm squared by the variational formula with linear term $2\langle F,U\rangle$. As in LocalSignal the angular Newton kernel is $1/(4\pi\max(r,r'))$, so both negative cross terms tighten the bound. Specifically
$$
 \langle f,(-\Delta)^{-1}f\rangle
 \le\frac{1/0.96+1/1.64-2/1.72}{4\pi}<0.0389 .
$$
Pairing $F$ with (2) and integrating in time costs less than 0.001. For the actual linear motion,
$$
 0.80<\mu=z\langle Y_{\rm obs}\rangle_z<0.94 . \tag{3}
$$

## 4. What the receiver weighs

Use the radial Gaussian ground representation of (3) in MetricBody. In this sector $\mathcal A$ is positive without a normalizable zero mode. The shell test has finite static form as just shown, and $`\|F\|^2<1.347`$ from the two volumes. The ground position covariance at fixed time is $\mathcal A^{-1/2}/2$. Cauchy–Schwarz in the spectral measure and the triangle inequality over time give

```math
 \mathrm{Var}\,Y_{\rm obs}
 \le\frac{T_*^2}{2}\|F\|\sqrt{\langle F,\mathcal A^{-1}F\rangle}<0.18 .
```

The initial position shift has finite norm and form energy, hence belongs to the domain of $\mathcal A^{1/4}$ and has a coherent preparation. Its covariance is the same as that of the undisturbed coupled ground state. Its means solve the full linear equations used above. This is quantization of the **coupled radial system**. We do not quantize a moving material boundary by replacing its position with a prescribed function.

Here is a model of the read. Use the two sign branches $Z=\pm1$ of a coherent comparison register prepared in an equal superposition independently of the body and field and a positive rest energy density per coordinate volume

```math
 {\cal E}_Z(x)=e^{-s_0(x)}[h_0(x)+a Z f(x)]/\beta,\qquad
 h_0\ge a|f|,\qquad a=0.7 .
```

The function $h_0$ is a common finite radial shell density in $L^1\cap L^2$, for instance $a|f|$. The branches transfer excitation between the shells and have the same reference energy $\int h_0/\beta$ because $\int f=0$. Local tags with prearranged common branch labels can be compared later as in [PressurePort](PressurePort.md). The positive offset cannot be dropped from the physical coupling. With the universal point-clock action $`-\int {\cal E}_Z d\tau\,d^3x`$ and the calibrated worldlines above, the leading interaction Hamiltonian is

```math
 \int h_0\phi\,d^3x+a Z\int f\phi\,d^3x .
```

The common part drives the quantum medium too. For a linear field with central commutator the time-ordered evolution for either branch is a displacement times a numerical phase. The difference of displacements is fixed by $2a f$. All phases from the offset, including its cross reaction with the branch drive, are independent of the **source sign**. They can be measured with the source unloaded and removed by one fixed reference rotation. The same is true for a known common classical displacement. This calibration has to be maintained rather than fitted separately to the two signs.

Choose the detector quadrature so multiplication of its binary output by $z$ gives a score $S$ with

```math
 \mathbb E S=e^{-2a^2\mathrm{Var}\,Y_{\rm obs}}\sin(2a\mu)>0.75 .
```

Indeed $1.12<2a\mu<1.316$, the sine exceeds 0.90 and the visibility exceeds $5/6$, by the alternating expansions through orders seven and three respectively. This comparison retains linear probe backreaction. It requires fixed detector locations, a phase reference, preparation of the register and a trusted endpoint operation. The body in MetricBody is free. The material supports of the **receiver** and their possible sign-dependent stresses have not been included. The source is treated to quadratic order and the detector only to first order in the field. In particular the omitted $\beta(h_0+aZf)\phi^2/2$ term could give different covariances on the two branches. Neither this effect nor the full nonlinear quantum dynamics is bounded.

## 5. A decision rule and its scope

For 256 independent trials, choose the source sign by a new fair random choice each time and keep it inaccessible to the receiver until comparison. Predeclare a fixed binary assignment for missing outcomes. Independence includes preparation, recorded failures and reset. Allow at most 0.03 absolute systematic bias of the mean score for either hypothesis, including all control errors. Compare the strong signal above to a receiver with zero correlation to the sign. The recorded means must then be above 0.72 or at most 0.03 respectively.

**Classify as positive at 176 or more matching signs.** This is equivalent to a sample score at least 0.375. A deviation of at least 0.345 is needed for either wrong classification. A bounded sign has centred log moment-generating function at most half the squared argument by integrating its tilted variance bound twice. Each error probability is therefore at most $\exp(-256\cdot0.345^2/2)<2.5\times10^{-7}$. These are probabilities given the models. The trial is a proposed design without observed counts.

**Which gravity comparison?** In a spherically symmetric Einstein exterior with vacuum between the source and probes and the same enclosed mass for both preparations, Birkhoff's theorem gives no changing exterior gravitational record of the radial motion. See [Mars on spherical vacuum solutions](https://homepage.univie.ac.at/piotr.chrusciel/SummerSchool2014/Marc_Mars_Introduction_to_GR_ESI.pdf#page=43). Equal reference energies and the absence of a changing monopole at first order are necessary parts of that comparison. The spherical vacuum theorem alone says nothing about the quantum state of a detector. The two hypotheses here specify the complete readings, including absence of other routes for the sign. Clouds of matter crossing the gap, nonradial motion, unknown communication and unequal supports can invalidate it. We do not equate the full nonlinear solutions of two different gravity theories.

A conformal field on its own fails the solar light test. A mixed tensor and scalar theory would change both the source dynamics and the normalization of the received phase. See [Background](Background.md) for a separate fixed-medium calculation at small scalar fraction. The count threshold here does not exclude an arbitrarily small scalar fraction.

**Limits.** This is one explicit way to obtain a measurable stress from a clock without prescribing an independent time-dependent charge. We chose the equation of state, fitted the local spring constants to a desired mode and supplied the ground state, read operations and metric dynamics. We cannot use the resulting agreement to infer those choices from bounded observation. The detector requires particularly large coherent energy differences, of order $1/\beta$ in period units. No actual material with the required coherence or calibration is demonstrated. [TwoShell.py](TwoShell.py) checks the conservative constants and an independent integral for the signed mean. [MetricBody.lean](MetricBody.lean) checks algebraic parts of the proof and of the decision. The continuum evolution, energy estimates and quantization are written arguments.
