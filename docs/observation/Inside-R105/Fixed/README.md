[All studies](../../README.md) · [Original source](../../../../papers/observation-2026-12-24/Inside-R105/Fixed/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# A fixed light cone and a detectable trace of the measurement

[R105](../README.md) · [The first coupling](../Material/README.md) · [Finite comparison](../Clock/README.md) · [Replay](../../../../papers/observation-2026-12-24/Inside-R105/Fixed/check.py) · [Output](../../../../papers/observation-2026-12-24/Inside-R105/Fixed/results.txt)

Changing the frequency of a travelling wave by altering its propagation speed is a costly assumption. Here is a second local classical realization of **exactly the same controlled homogeneous Hamiltonian** on the Einstein side. Its electric energy changes while the Maxwell characteristic cone stays fixed. The two-bit decision is insensitive to the difference. A weak extra wave can tell the difference between this coupling and an unmodulated Maxwell field.

## 1. A local realization

Keep the dust, rest oscillator, scalar and selector of Material. Replace only the three gauge actions. Denote the spatial scale factor by $a$, conformal time by $\eta$, the selector by $z$, and let

```math
F=z^\dagger F_{2/3}(s) z,\qquad Z=\frac1{1+F}>0,\qquad
S_{\rm gauge}=-\frac14\int\sqrt{-g}\ Z\sum_{I=1}^3 F^I_{\mu\nu}F_I^{\mu\nu}\,d^4x .
```

Here the scalar $F$ is the nonnegative pulse strength. The tensors with indices are field strengths. The coupling is a scalar function of matter coordinates without their derivatives. Scalar-dependent gauge kinetic terms with several vectors have precedents, for example [Yamamoto, Watanabe and Soda](https://arxiv.org/abs/1201.5309). There is no modified metric in this action.

In temporal gauge use three independent uniform electric displacements $Z\partial_\eta\mathbf A_I=d\mathbf e_I$ along orthogonal axes, with $d$ constant and magnetic fields zero. The source-free gauge equations and Gauss constraints hold for any homogeneous $Z>0$. The measured electric strengths scale as $d/(Za^2)$. Each density is $d^2/(2Za^4)$. Each field has longitudinal tension and equal transverse pressure of this magnitude. Their sum is isotropic, with zero flux, and
$$
V\rho_{\rm gauge}=\frac{3d^2}{2Za}=p_0^{1/3}\frac{1+F}{a},\qquad
p_{\rm gauge}=\rho_{\rm gauge}/3,\qquad 3d^2/2=p_0^{1/3}.
$$

At fixed displacements one must use the Hamiltonian or a Routhian. Inserting the on-shell electric velocities directly into the Lagrangian gives the wrong sign for scalar variation. The correct energy gradient is $-(3d^2/2a) Z^{-2}\partial Z$, exactly the desired selector and scalar force. All local sources remain homogeneous. The free fluxes are conserved and do not carry any hidden label. The same reduced classical equations used in Material and the same chosen quantization of Clock apply. The probe label now controls **stored field energy**, not a light frequency measured directly.

For the Maxwell block the transverse dispersion at frozen coefficients is metric null. The electric and magnetic terms have reciprocal weights $1/Z$ and $Z$. In a local orthonormal frame the derivatives of the Hamiltonian with respect to displacement and magnetic induction are $\mathbf D/Z$ and $Z\mathbf B$. Their cross product is $\mathbf D\times\mathbf B$. Thus the matter momentum term in the normal deformation bracket is unchanged. Derivatives of $Z$ enter the wave equation one order below its second derivatives of the gauge potential. In the isotropic parity-even diagonal quadratic class with fixed electric weight, unit Maxwell speed uniquely requires this reciprocal magnetic weight. Setting both weights to $1/Z$ would give speed $1/Z$.

The scalar-gradient dependence of the first optical metric is absent. This argument concerns the gauge principal part. It does not show full well-posedness through dust caustics or force every matter perturbation to be luminal. A single exactly null wave has $F_{\mu\nu}F^{\mu\nu}=0$ and cannot exchange energy through this scalar source while remaining exactly null. The homogeneous electric solution is crucial.

## 2. What the memory alone cannot reveal

Add a test Maxwell field of zero background with the same $Z$. At linear order its stress and its source for the other variables vanish. On the chosen history its two transverse polarizations each obey
$$
(ZA')'+k^2 ZA=0
$$
with prime denoting conformal time. No assumption about slow variation is needed. Before and after the compact switching interval $Z=1$. At its start prepare $A=1,A'=-ik$. At its end decompose into waves with both signs of frequency using the end point as phase origin. Let $\beta$ multiply the opposite sign. It is a complex amplitude, not a probability.

With $B=ZA'/(-ik)$ the initial vector is $(1,1)$ and

```math
\frac{d}{d\eta}\begin{pmatrix}A\\B\end{pmatrix}
=-ik\begin{pmatrix}0&1/Z\\ Z&0\end{pmatrix}
\begin{pmatrix}A\\B\end{pmatrix},\qquad \beta=(A-B)/2\ \text{at exit}.
```

Let $T$ be the interval length, $`I=\int F\,d\eta`$, $`J=\int (1/Z-Z)\,d\eta`$. Since $1/Z-Z=F+F/(1+F)$, $I\le J\le 2I$. The maximum row sum of the generator without $k$ is $1+F$. Iteration in time order bounds all terms from second order on by the scalar exponential remainder, giving
$$
\left|\beta+ikJ/2\right|\le e^v-1-v,\qquad v=|k|(T+I).
$$

The selector starts with equal populations. Each of the three disjoint stages acts on one branch of the electric probe. The magnitude of its relative phase increment is exactly $`2p_0^{1/3}\int_{\rm stage} F\,d\eta`$ in the classical controlled solution. The baseline contributes equally and the copy interaction occurs afterwards. Therefore
$$
\boxed{|\beta|\ge\frac{|k|}{4p_0^{1/3}}\sum_j|\Delta\varphi_j|-(e^v-1-v).}
$$

The phase used by the memory is a **signed** sum. The right side uses the sum of magnitudes. Even when the device cancels its own phase, its action on this additional weak field cannot disappear at every sufficiently low positive frequency. This is a consequence of one-sided modulation and the specified test-field coupling. Negative pulses, a decoupled test field or different dynamics can evade this bound. The finite torus has a lowest nonzero frequency. An asymptotic statement by itself cannot guarantee an accessible mode.

## 3. One finite allowed mode, with a conservative lower bound

Use the **classical** Einstein realization, unit coordinate periods, $q=p_0=2^{36}$, exact pulse calibration, $-1\le s\le0.8$. This includes all three sensing pulses. Take $v_0=V/q$ (a function here), $w_0=W/q$, $p_s=P_{\rm kin}/q$ in the equations of Material. Start with $p_s=1$ and $v_0=e^{-1}w_0/2$ at $s=-1$. The initial positive root has $`1<w_0<1.00001`$ by substitution.

Throughout the interval $1\le w_0<1.001$ and $`0.18<v_0<1.3`$. To verify by a first-exit argument, assume these bounds up to an exit. Both dimensionless energy coefficients $M$ and $K/q^{1/3}$ are less than 600, so the constraint gives $`0.999<p_s<1.001`$. The derivative of $w_0$ is nonnegative and smaller than $10^{-7}$ by the displayed scalar equations of Material. The log derivative of $v_0$ is positive and less than $1.003$. Integrating over 1.8 units leaves both strict upper bounds intact. In particular
$$
\frac{0.30}{2.002} < q^{1/3}d\eta/ds = v_0^{2/3}/(2p_s) <\frac{1.20}{1.998}.
$$
Now $`\int F\,ds=A_{2/3}(r_{2/3}+2+1/r_{2/3})/2`$ by equal populations and normalized pulses. These inequalities give

```math
3.4<q^{1/3} I<14,\qquad q^{1/3} T<1.1 .
```

The mode $k=6\pi$ has three wavelengths across the cell. Here $k/q^{1/3}=6\pi/4096$. It gives $v<0.070$ and
$$
|\beta|\ge\frac{3.4}{2}\frac{6\pi}{4096}-(e^{0.070}-1-0.070)>0.005 .
$$
A passive Maxwell field with constant kinetic coefficient gives exactly zero. This prediction distinguishes **two material couplings** even on the same Einstein background. It is a classical analogue target, without a claim that cosmological observations have tested these devices. The [independent integration](../../../../papers/observation-2026-12-24/Inside-R105/Fixed/results.txt) evolves the weak mode, the volume, the source energy and the phase on that interval. It also checks conservation of the signed wave current.

A similar question arose for ordering the homogeneous wave equation in R104. Here the mixing arises directly in an additional Maxwell probe from the way an instrument controls electric energy. The two mechanisms must not be conflated. The connection is that agreement of the recorded low-dimensional variables can leave a testable difference in another channel.
