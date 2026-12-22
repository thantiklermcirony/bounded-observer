[All studies](../../ORDER.md) · [Original source](../../collection/Return-Field/Repair.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# The same phase can carry a clock or behave like cold matter

[Guide](README.md) · [What failed](Sky.md) · [Particle test](Matter.md) · [Calculation](../../collection/Return-Field/repair.py) · [Output](../../collection/Return-Field/repair.txt)

**Hypothesis, with a worked example.** Keep the derivative cost selected by finite composition. Allow the determinant of the return to have a preferred value. This breaks a physical symmetry. In one closed universe the phase now supplies a component whose background density tracks the inverse volume within $`0.003\%`$ from $1+z=10600$ to the present. It gives enough time for a causal signal to cover the inferred ruler, while all thirteen late distance predictions stay within two quoted marginal errors. The phase reverses direction repeatedly. It cannot simultaneously be a global monotone clock.

Rapid scalar oscillations with a quadratic minimum behaving like dust are well known, for example [Turner (1983)](https://doi.org/10.1103/PhysRevD.28.1243). Here the issue is the controlled error over the required interval, the relationship to the failed clock, and the simultaneous test of the ruler and late distances. The example supplies no particle identification or measured oscillation mass.

## 1. Exactly what changes

In [Dynamics](Dynamics.md) independent constant left and right calibrations act transitively. They forbid a potential. If only the determinant is calibrated absolutely, keep independent special-unitary frame changes. Two unitary matrices with the same determinant are related by such a change. The remaining energy can depend on $\det U=e^{2i\alpha}$. Invariance under inversion permits an even periodic potential. Take just the first Fourier harmonic,

```math
 V(U)=\frac{\kappa m^2}{4}(1-\mathrm{Re}\,\det U)
      =\frac{\kappa m^2}{2}\sin^2\alpha .
```

This is a global function on $U(2)$. A term linear in the real determinant follows if the rest energy is affine in the probability of the antisymmetric two-channel return interfering with a unit reference. That return is the determinant because $\wedge^2\mathbb C^2$ has dimension one. An affine energy calibration is an added premise. Symmetry alone also permits higher harmonics.

Subtract $V$ in the covariant Lagrangian. Add it to the canonical energy. The new term carries no spatial derivatives or momenta, so the derivative-of-lapse bracket is unchanged and the principal cone remains the metric cone. The cost of varying the controls above the same resting configuration still obeys the selected quadratic rule. The absolute rest energy does **not** obey the old universal flag invariance. For example opposing determinant phases cancel in a direct sum. Restricting the composition test to the derivative cost is a real change of assumptions. The undisturbed law in Sky remains excluded under its hypotheses.

## 2. A self-consistent closed solution

Use the three-sphere identity for the spatial setting $S$ in $U=e^{i\alpha(t)}S(x)$, the closed FLRW metric and $c_m=\kappa/(2K)=2$. The spatial stress cancels the curvature term in $H^2$ exactly. This is a chosen parameter, not a result of the kinetic derivation. The spatial identity remains harmonic. Set $r_d=1$ as a unit of length and light speed to one. Let $y=a_0/a$, $v=\dot\alpha$, $e=(v^2+m^2\sin^2\alpha)/2$. Then
$$
 \dot v=-3Hv-m^2\sin\alpha\cos\alpha,\quad
 \dot e=-3H v^2,\quad H^2=A+\tfrac23 e,\quad \dot H=-v^2,\quad \dot y=-Hy . \tag{1}
$$
Use the expanding root. Choose
$$
 A=\Lambda/3=0.00080594,\qquad C=0.00034124,\qquad
 a_0^{-2}=10^{-7},\qquad m=10^{11}.
$$
Today set $\alpha=0$ and $v=\sqrt{3C}$, so $e_0=3C/2$. The constants $A,C$ were chosen using a flat dust fit to the distance summaries. The curvature and mass were chosen for a feasibility example. These are post hoc choices. The sign and magnitude of the potential are not obtained from the data. This is a test with the **same four continuous fields**. It assumes no independent pressureless fluid in (1).

## 3. An error bound without replacing the dynamics by a time average

On the component of $1\le y\le10600$ starting today, temporarily suppose $e\le2e_0 y^3$. Then $H<29000$ and $H/m<3\cdot10^{-7}=\epsilon$. The phase stays in the first well since its energy is far below the barrier. Use $|\alpha|\le(\pi/2)|\sin\alpha|$. Then
$$
 |\alpha v|\le(\pi/2)e/m,\quad
 \alpha^2\le 5e/m^2,\quad
 |\sin\alpha-\alpha\cos\alpha|\le|\alpha|^3/3 .
$$
The last inequality follows by integrating $\alpha\sin\alpha$. The corrected energy $b=e+\tfrac32H\alpha v$ satisfies
$$
 \dot b+3Hb=\tfrac32\left[\dot H\alpha v+
 Hm^2\sin\alpha(\sin\alpha-\alpha\cos\alpha)\right].
$$
The rapid exchange of kinetic and potential energy cancels in this identity. Since $e\le3H^2/2$ and $|\dot H|\le3H^2$,
$$
 |b/e-1|\le2.36\epsilon,\qquad
 \left|\frac{\dot b+3Hb}{Hb}\right|
 \le\frac{3(3\pi/2+12.5\epsilon)\epsilon}{2(1-2.36\epsilon)}<8\epsilon .
$$
Today $b=e_0$. Integrating in $\log y$ over less than 10 gives $\left|\log[b/(e_0 y^3)]\right|<80\epsilon$. Bound the exponential above by $1/(1-80\epsilon)$ and below by $1-80\epsilon$. This improves the temporary assumption to
$$
 \boxed{1-0.00003 < e/(e_0 y^3)<1+0.00003 .} \tag{2}
$$
The solution continues through the whole interval by these bounds, $H\ge\sqrt A>0$ and ordinary differential equation continuation. No step requires resolving the individual cycles by floating point evolution at the stated mass. The code checks the correction identity with fully resolved trajectories at three smaller masses.

## 4. Ruler check and the cost in timekeeping

Use (2) to sandwich $H^2$ between $A+C(1\pm0.00003)y^3$. The maximum propagation distance from $y=10600$ to $1060$ at light speed lies between **2.2737 and 2.2740** in the same ruler units. For the lower estimate replace $A$ by $(A/1060^3)y^3$. For the upper estimate drop $A$. Integrating $y^{-3/2}$ gives the bounds directly. A constant speed between 0.4397 and 0.4400 therefore suffices, with the precise value chosen by the integral. This finite interval starts at a specified initial epoch. Unlike the failing example it already contains enough causal time. It does not explain a plasma, its sound speed, initial conditions, damping, or the drag event.

The same envelopes bound the three kinds of DESI distance using [Sky §4](Sky.md). The transverse sine is increasing on the range in use. The numerical check encloses the integrated distances using monotone endpoint sums on 65,536 intervals per integral and finds the largest marginal displacement below 1.97, before any template uncertainty. These sums use floating point. The reported squared residual 10.2715 is for the dust proxy, not an exact likelihood for the high-frequency solution.

Finally, take the continuous argument $\psi$ of $v+i m\sin\alpha$ along the trajectory. Since $e>0$,

```math
 \dot\psi=m\cos\alpha+3H\frac{v\,m\sin\alpha}{v^2+m^2\sin^2\alpha}.
```

It is strictly positive, with $|\dot\psi-m|\le 3H/2+m\alpha^2/2$. Thus the angle advances almost uniformly but $v$ changes sign each half turn. The raw phase repeatedly loses its ability to serve as a time coordinate. At those instants the matter map has rank three. The covariant equations are regular there. The local coordinate-based inference of [Dynamics](Dynamics.md) extends to these field equations by continuity for this specified law. It does not use an invertible material clock at the turning point.

An angle alone gives no count of turns. [The clock test](Clock.md) recovers the missing ordering from the very energy estimate used above, including the finite precision cost. A background density proportional to inverse volume is insufficient evidence for dark matter. Clustering, perturbations, structure formation, gravitational lensing and laboratory compatibility remain open.
