[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R115/Finite/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# Every finite direct split can hide a change in the coupling

[R115](../README.md) · [Direct instrument](../Instrument/README.md) · [Admissible gas](../Mask/README.md) · [Continuous inverse](../Shear/README.md) · [Checks](../../../../papers/observation-2026-12-24/Inside-R115/Finite/check.py) · [Transcript](../../../../papers/observation-2026-12-24/Inside-R115/Finite/results.txt)

**Result.** Choose any finite set of distinct positive density thresholds through $0.115$. Keep the launch, the waves and the direct clock mechanism fixed. If an independent comoving gas has an unknown smooth isotropic energy law, then every sufficiently small change in the interaction can be hidden from **all the chosen volume and directional readings at once**. This works at fixed positive spatial excitation. For each finite design, sufficiently weak but still positive spatial excitation even allows every $\eta\in[0,12]$ to imitate the same $\eta=0$ record.

We assume regular expansion on the full interval, positive expansion along the measured axis, a strictly admissible gas as in Mask and the balanced mean stress of the direct instrument. The allowed gas laws include small smooth perturbations supported inside the measured density range. The statement concerns a single preparation. It neither grants stability to every individual occupation of the direct instrument nor covers the separate scalar-field instrument.

## 1. Measurements and control

Use proper time $t$, $s=\log(V/6)$, $r=dt/ds=1/\theta$ and $h=\log(a/2)$. A prime denotes $d/ds$. For a mark $w$ define

```math
H(w)=\int_0^w(w-s)^2r(s)\,ds,\qquad
J(w)=\int_0^w(w-s)^2h(s)r(s)\,ds .
```

On the expanding solutions $0\le h\le s\le0.115$, so the directional response is in its linear range. If the ordered marks include the final cutoff $`W_*=0.115`$, the two durations on each direct cell are exactly

```math
Q_{i,\pm}=\frac{H(w_i)-H(w_{i-1})\ \pm\ [J(w_i)-J(w_{i-1})]}{2W_*^2},
\qquad w_0=0 .
```

Include $0.05$ in the list if the unsplit first register is read. It measures $H(0.05)/0.05^2$. Extra marks or a common refinement can only add constraints. Matching all cumulative pairs therefore matches every duration, hence the corresponding phases and their readout distributions for the same prepared registers.

Write $D=H_a-\theta/3$, $A=(1/5+F/96)/a^2$, $E=P^2/a^2$ and use $W$ for the spatial wave energy factor. Subtracting one third of the trace of the rate equations gives

$$
h'=1/3+Dr,\qquad
D'=-D+\frac{\kappa r}{3}\big[2A-(F+\eta E)W\big].
$$

The remaining shear, scales and normalized field variables likewise evolve with $r$ as input. We first differentiate with respect to this input at fixed $\eta$. Section 3 implements the response by varying only the gas law.

## 2. Two independent effects near each mark

The linearized state has zero initial variation. Variation of constants gives

```math
\delta D(s)=\int_0^s L(s,x)\delta r(x)\,dx,\qquad
\delta h(s)=\int_0^s K(s,x)\delta r(x)\,dx,
\qquad K(s,x)=D(x)+\int_x^s r(y)L(y,x)\,dy .
```

The response kernel $L$ is bounded, so $K(s,x)=D(x)+O(s-x)$. The kernels multiplying $\delta r(x)$ in the two observations vanish for $x>w$. For $`x<w`$ they are

```math
P_w(x)=(w-x)^2,\qquad
Q_w(x)=h(x)P_w(x)+\int_x^w(w-s)^2r(s)K(s,x)\,ds .
```

Put $\tau=w-x$. The integral contributes $r(w)D(w)\tau^3/3+O(\tau^4)$. Thus

$$
\frac{Q_w(x)}{P_w(x)}
=h(w)-\beta_w\tau+O(\tau^2),\qquad
\beta_w=\frac13+\frac23r(w)D(w)=\frac19+\frac23r(w)H_a(w)>0 .
$$

The estimate uses only bounded first derivatives of $r,D$ and a bounded second derivative of $h$ near the mark, available also at the clock cutoff. Moving the same small change in elapsed time from one density to another changes the directional reading by a different proportion.

## 3. Turn the input into a separate gas law

Let $u$ be the total comoving material energy. Put $z=\theta^2-3\kappa u/V$. The trace gives

$$
z'=-2z+2\kappa[A+(F+\eta E)W],\qquad r=(z+3\kappa u/V)^{-1/2}.
$$

For a smooth gas energy perturbation $v$ supported away from launch, the [material response](../Mask/README.md) therefore has the form

```math
\delta r(x)=a_*(x)v(x)+\int_0^x B(x,y)v(y)\,dy,\qquad
a_*=-3\kappa r^3/(2V)<0 .
```

Here $B$ is bounded. The adjoint sends a kernel $p(x)$ supported through $w$ to $`a_*(y)p(y)+\int_y^w B(x,y)p(x)\,dx`$. It preserves the leading power at the endpoint since the integral adds one order. Apply it to $P_w$ and $Q_w-h(w)P_w$, holding $h(w)$ at its reference value in this row operation. The resulting kernels acting on $v(x)$ are

```math
a_*(w)\tau^2+O(\tau^3),\qquad
-a_*(w)\beta_w\tau^3+O(\tau^4).
```

For each interval $(w_{i-1},w_i)$ put two smooth nonnegative bumps just below $w_i$. Set $\tau=w_i-x$ and choose profiles $\psi(\tau/\delta-3)$ and $\psi(\tau/\delta-1)$ with a nonzero smooth nonnegative $\psi$ compactly supported in $(0,1)$. Take $`4\delta<w_i-w_{i-1}`$. For $`I_{a,j}=\int_0^1(a+y)^j\psi(y)\,dy`$ the diagonal two-by-two determinant, far bump first, is

```math
\delta^7 a_*(w_i)^2\beta_{w_i}
\big(I_{3,3}I_{1,2}-I_{3,2}I_{1,3}\big)+O(\delta^8).
```

The parenthesis is positive because the weighted mean distance in $(3,4)$ exceeds the one in $(1,2)$. Thus every diagonal block is invertible for sufficiently small widths. Later bumps have no effect on earlier marks. The full matrix is lower block triangular with nonzero determinant. There is no required minimum gap between distinct marks, but the conditioning may deteriorate badly.

## 4. Exact equality and its limits

With $m$ marks write the gas energy as its original law plus a linear combination of these $2m$ bumps. The measurement map is continuously differentiable in the coefficients and $\eta$ by ordinary parameter dependence of the state equations. The fixed clock breakpoints cause no parameter-dependent switching in $s$. By the implicit function theorem the coefficients can be chosen for each sufficiently nearby $\eta$ to restore the entire vector **exactly**. At an endpoint use the allowed one-sided changes. Changes in gas pressure and sound speed are small in the $C^2$ norm as the coefficients tend to zero. Strict inequalities on the compact range persist. The perturbation vanishes near launch, preserving every launch derivative of the material.

**All couplings for a fixed design.** Use the launch and gas of Mask with a fraction $\varepsilon$ of the positive kinetic energy in $k=1$ and the rest in $k=0$. Normalize each displacement by its initial velocity so the equations extend smoothly to zero weight. At $\varepsilon=0$ all outputs and their gas derivatives are independent of $\eta$ because the only spatial mode carries zero weight. Choose one invertible bump matrix there. Apply the same implicit function theorem to the difference between the perturbed readings at $(\eta,\varepsilon)$ and the original readings at $(0,\varepsilon)$. At every $(\eta,0)$ the coefficient vector zero solves the system with the same invertible derivative. A finite cover of the compact $\eta$ interval supplies a common positive range of $\varepsilon$ and small gas corrections. For each such **fixed** positive excitation the same reference data can be reproduced at every coupling. The range may depend on the marks. No uniform range over all finite designs is asserted.

**Even analyticity of the gas can be retained.** For the exponential reference gas, approximate each bump $v$ on the observed interval by $s^n e^{-s^2}p(s)$ for any prescribed positive integer $n$. Choose the polynomial $p$ to approximate $v(s)e^{s^2}/s^n$, a continuous function extended by zero at launch. The derivative matrix depends continuously on the directions in the uniform norm by the kernel formulas, so sufficiently good approximations preserve its rank. The analytic directions and their first two derivatives divided by the reference exponential are bounded on the real line. Small coefficients preserve the gas inequalities and any prescribed finite list of launch derivatives by taking $n$ large. This statement concerns the independent gas. The clock law retains its original cutoffs.

The competing laws can depend on the finite list and on the launch. An exact continuous pair of histories supplies more information, as the [shear calculation](../Shear/README.md) shows. A finite-dimensional prior on the material, a different observation or independently calibrated pressure may also exclude these competitors.

## Replay

Run **python -B check.py** using the standard library. Rational checks cover the endpoint slope, integrated kernel, separated-column factor and trace identity. A separate numerical example uses marks $0.05,0.115$, excitation fraction $10^{-4}$ and $\eta=0$ versus $12$. It tests two overlapping smooth perturbations per interval, computes their derivatives by complex steps, takes one linear correction, and repeats the nonlinear integrations on two finer meshes. The listed discrepancies use $3H(w)/w^3$ and $12J(w)/w^4$. The script checks the constraint and gas margins. Numerical residuals are finite-precision examples. Exact equality follows from the local rank argument.
