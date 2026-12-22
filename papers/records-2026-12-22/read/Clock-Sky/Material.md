[All studies](../../ORDER.md) · [Original source](../../collection/Clock-Sky/Material.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# One local material action for a clock, controls and correcting memories

**[D] Construction and proposed test · 21 December 2026**  
[Gravity](Local.md) · [Register protocol](Device.md) · [Field checks](../../collection/Clock-Sky/material.py) · [Results](../../collection/Clock-Sky/material.txt) · [Error budgets](../../collection/Clock-Sky/repair.txt)

Can the energy schedule in the clock model be a property of matter itself? This construction uses a conserved density to activate the controls. All couplings are functions of fields and their first derivatives. The observer is internal to a homogeneous reduction, with its programme deliberately encoded in a high-dimensional material law. It is a consistency example with a competing local law. It gives no explanation of why nature would supply this material.

## 1. A load that tells the apparatus when to act

Use Einstein gravity in the speed-one normalization of the [local argument](Local.md), with homogeneous flat compact slices of physical volume $V$. Introduce a circle-valued shift field and a group-valued scalar with target $SU(d)$. These are internal coordinates. There is no Yang–Mills field or postulated particle multiplet. Let $s>0$ be the shift momentum per physical volume, and $\xi$ the group body momenta per volume in a left-invariant coframe. The shift charge is conserved. In a homogeneous sector with charge one, $s=1/V$. It labels expansion without an external timer.

Let $T_a$ be traceless Hermitian matrices normalized by $\mathrm{tr}(T_a T_b)=\delta_{ab}$. Put $C_d=(d^2-1)/d$. Then $\sum_a T_a^2=C_d I$ by conjugation invariance and the trace. For a desired smooth Hermitian density profile $S^2 M(s)$ beyond the baseline, write $M=\tau I+\ell_a T_a$. Define the homogeneous matter Hamiltonian density in the invariant frame by
$$e(s,\xi)=S^2\left[s+\tfrac34s^2+\frac{|\xi|^2}{4C_d}+\tau(s)+\ell(s)\cdot\xi/s\right].$$

The function $M$ is fixed before the evolution. On the signal interval put $`M(s)=\delta s^2 b(1/s-1)\,N`$ where $N$ is the sum of the two occupation projectors and $b$ is the [unit bump](Device.md). On a gate interval put

```math
M(s)=\left[2\sqrt{s+s^2}\,\frac{q(1/s)}{cS}+\frac{q(1/s)^2}{c^2S^2}\right]P,\qquad c=2/\sqrt3,
```

where $P$ is the gate projector, $q$ the nonnegative area pulse, and the supports for gates are disjoint. The displayed bump extended by zero is twice continuously differentiable. A smooth compact bump can replace it, with exposure recalibrated by the integral. Only the stated differentiability is needed for the principal calculation below.

## 2. Does this have a spacetime-local classical action?

Here is an explicit extension, valid in a neighbourhood of homogeneous data. Write $p=(s,\xi)$, $v=\partial_p e$ and $H=e_{pp}$. Require
$$H>0,\quad n=p\cdot v>p^T H p>0,\quad v_0>0.$$
For the baseline the strict gap $p\cdot v-p^THp$ equals $S^2s$. On compact sets with $s$ bounded away from zero and finite momenta, all inequalities persist for sufficiently small perturbations of $e/S^2$ in value and its first two derivatives. For fixed finite $d$, the signal terms tend to zero with $\delta$. The nonzero joint phase per unit $S$ is of order $\delta^2$ with nonzero leading coefficient by [the square-root difference](Device.md). Tuning the desired phase thus takes $S$ of order $\delta^{-2}$. The finite gate profiles then tend uniformly to zero in the same derivative norm, using fixed windows with areas bounded by $2\pi$. The corrections of section 4 also tend to zero. This is an existence limit for fixed register size, not a demonstrated resource-efficient implementation.

Let $A=H^{-1}$ and let $\mathcal L_0(v)$ be the local Legendre transform. Define
$$R=A-pp^T/n,\qquad
K=pp^T/n+\tfrac12[R-(Rv)(Rv)^T/(v^T Rv)].$$
Here $R>0$ by $`p^T H p<n`$. The square bracket is positive semidefinite with kernel the line of $v$. Consequently $Kv=p$ and $`0<K<A`$.

Let $\theta^a_\mu$ denote the pullback of the chosen matter coframe, including the shift differential as component zero. With metric signature $(-+++)$ define $X_{ab}=-g^{\mu\nu}\theta^a_\mu\theta^b_\nu/2$. On the timelike patch form $w_0=\sqrt{2X_{00}}$, $w_a=2X_{0a}/w_0$ for $a\ne0$. Use the scalar Lagrangian
$$\boxed{\mathcal L(X)=\mathcal L_0(w)+\tfrac12 K(w):(2X-ww^T)}$$
with the ordinary entrywise matrix contraction. Its action is the integral with the invariant spacetime volume element. At homogeneous data $2X=vv^T$, $w=v$. Its differential there is $K:dX$, since the two terms proportional to $dw$ cancel by $Kv=p$. The homogeneous Legendre transform returns $e$. The temporal principal matrix of the linearized matter equations is $A$. The spatial matrix is $K$ in an orthonormal local inertial frame. Thus all squared matter speeds on those backgrounds are eigenvalues of $A^{-1/2}KA^{-1/2}$ strictly between zero and one. Derivatives of the coframe supply lower-order terms. This does not establish all-background causality, global well-posedness or nonlinear stability.

**Constraint check.** More generally if $L_X$ denotes the symmetric derivative, the coframe momenta are $L_Xv$ and the Hamiltonian derivative in the spatial gradients is $L_X\nabla\phi$ in frame notation. Their contraction with the normal velocities is the momentum flux $(L_Xv)\cdot\nabla\phi$. The terms from undifferentiated coframes cancel in the antisymmetric lapse bracket. This gives the same speed-one spatial momentum contribution as in [the scalar flux calculation](Light.md) wherever the Legendre transform is regular. The multi-field action is an extra **sufficient** matter example once Einstein gravity has been selected. The earlier necessity result for one probe does not automatically extend to arbitrary mixed multi-field couplings.

## 3. The homogeneous quantum register

Reduce first. Quantize on the shift circle and the group with Haar measure. Use charge one and any fixed row of matrix elements $g_{ij}$ in the defining representation. The operator $`-i\,d/dt`$ along $g\mapsto g\exp(itT_a)$ acts by $T_a$ on column coefficients in that row. This follows by differentiating the matrix product. Haar orthogonality fixes a common normalization. Thus $\xi_a$ acts by $T_a/V=sT_a$. The invariant sum of squares acts by $s^2 C_d$. The shift operator commutes with group momenta. In this sector
$$\hat\rho=S^2[(s+s^2)I+M(s)].$$
Every term includes its background energy. With the expanding branch the generator is $c\sqrt{\hat\rho}$ in volume time. It gives precisely the [signal, correction gates and copies](Device.md). Noncommuting gates have successive supports. The result uses that specific quantization of the homogeneous truncation. It is not a quantization of the local constraint algebra or proof that all inhomogeneous modes can be ignored.

A ten-bit register uses $d=1024$, with $1,048,575$ group directions plus the shift coordinate. Internal tensor factors are known by construction. The reader locations are internal registers and have no specified spatial separation. The field model pays a very large price to make this finite-device argument possible. The group representation, charge, waveform, low-entropy initialization, expansion branch, readout convention and smooth background are chosen inputs.

## 4. A competing local material law survives the same clock consistency

In the signal window let $\rho_0$ be the baseline density, $\rho_1=\rho_0+j$ the density with either bit loaded. The additive choice has $\rho_2=\rho_0+2j$. Change the Hamiltonian density on the doubly occupied register by
$$\Delta\rho=2(\sqrt{\rho_1}-\sqrt{\rho_0})^2.$$
This is a local matter choice implemented by adding $(\Delta\rho/S^2)\Pi_{11}$ to $M(s)$. It has no effect on either isolated control, on the empty state or on the later gates. It is of order $\delta^2$ in the normalized smooth profile. But
$$\rho_2+\Delta\rho=(2\sqrt{\rho_1}-\sqrt{\rho_0})^2.$$
The mixed phase now vanishes pointwise. Both versions use the same gravitational constraint and can meet the local principal conditions above. The difference is a direct joint matter term invisible to isolated controls. Gravitational consistency alone cannot exclude this material freedom.

Choose the signal scale for a negative quarter-turn in the additive model. The [corrected memory](../../collection/Clock-Sky/repair.txt) agrees between the two reported labels with probability **0.75** in this model and **0.50** in its competitor. The destination bits faithfully report the source labels in *both* models. Equal labels are the chosen statistic, not the reliability of correction. A half-turn makes the corresponding probabilities 1 and 0.5, but is blind to the separate orientation test.

**[H] Decision rule for this specific pair.** Given 80 independent repetitions with calibrated settings, select the additive model for at least 51 equal reported pairs. The exact two binomial error probabilities are 0.0091580 and 0.0089397. If each success probability may move by 0.02, use 71 or more equal pairs in 112 independent preparations. Worst-case errors at 0.52 and 0.73 are 0.0098459 and 0.0098121. This comparison assumes independent resets, known calibration and no other competing interaction. No such cosmological experiment has been performed or shown practical. Unexplained correlations or different error channels invalidate these binomial guarantees. A simulator would test the implementation.

## 5. What the checks actually cover

[material.py](../../collection/Clock-Sky/material.py) checks four matrix bases, 48 reconstructed profiles, classical principal matrices on selected backgrounds at two sizes, and the compensated joint difference at three strengths. At $d=1024,\delta=10^{-10}$ the sampled baseline-plus-signal speeds range from about 0.589 to 0.844. The required $S$ for the quarter-turn is about $9.28\times10^{21}$ in model units. The speed checks reduce the group directions by symmetry to the coupling axis, one orthogonal momentum direction and one unused axis. They are samples in the signal window. They do not numerically solve the full field theory, prove global stability, or certify a particular finite gate schedule at this value of $S$.

The new point is the combination of a local classical completion, an explicitly chosen reduced quantum record and a local competing matter term. They sharpen the missing input. **One has to control the interaction energy of the apparatus independently of the joint measurement intended to detect gravity.** An agreement with one predicted phase would not alone identify the gravitational mechanism.

## 6. A second load exposes a cancellation

Keep the compensating interaction **fixed**. Add the same positive spectator energy density $L(V)$ to all four corners, independently of the prepared apparatus. In the example use $L=S^2 k/V^2$ from a separate homogeneous free scalar with conserved momentum. Its normalization can be chosen by the matter kinetic coefficient. The extra field has no direct coupling to the register. The isolated turns and the readout pulses must be calibrated again for the new baseline. Fix the physical sign convention by a local reference turn.

**[P] Opposite signs at every positive spectator setting.** The additive case stays strictly negative by strict concavity of the square root where the load is on. For the compensated case put $u=\sqrt{\rho_0}$ and $v=\sqrt{\rho_1}$. Before adding the spectator the three roots are $u,v,2v-u$. Afterwards they are the values of $t\mapsto\sqrt{t^2+L}$ on three equally spaced arguments. This function is strictly convex for $L>0$. Their second difference is strictly positive. [Lean](../../collection/Clock-Sky/Background.lean) checks the underlying inequality. Neither phase wraps if the unperturbed additive phase was $-\pi/2$. The additive magnitude decreases since the absolute second derivative of the square root decreases. The compensating increment in phase also decreases with background and was initially exactly that magnitude.

**[H] Sign-sensitive prediction.** Set $A=1$ from the start and prepare $B$ in equal superposition. Subtract the independently calibrated $A=0$ phase from $B$. Its two amplitudes are proportional to $(1,e^{-iD})$. Measure against $(1,i)/\sqrt2$ and copy the resulting binary label to a triple. The positive outcome has probability $(1-\sin D)/2$. This needs a controlled quarter-turn relative to the local reference. It does not require throwing away half the trials. The same ratio can be read conditionally in the original two-superposition experiment. Sign calibration must be shared with the $A=0$ run.

| Spectator $k$ | Additive phase | Compensated phase | Predicted positive fraction, additive | Compensated |
|---:|---:|---:|---:|---:|
| 0 | −1.57080 | 0 | 1.0000 | 0.5000 |
| 0.25 | −1.35949 | 0.13744 | 0.9889 | 0.4315 |
| 1 | −0.94406 | 0.38147 | **0.9050** | **0.3139** |
| 4 | −0.37150 | 0.59965 | 0.6815 | 0.2178 |

The [sweep](../../collection/Clock-Sky/material.txt) uses $\delta=10^{-5}$. The [memory check](../../collection/Clock-Sky/repair.txt) recovers the output after each correctable flip. With a 0.02 allowance on each probability, round out to 0.884 and 0.334. Ten or more positives in 15 independent preparations select the additive example, with worst-case binomial errors below 0.009 for either hypothesis at those two bounds. This is a planned discriminator for two **specified** simulation laws. It has no measured physical error budget. The local stability argument is an existence argument for sufficiently small signals, not a certification of these settings at every register size.

A variable interaction that senses the spectator itself could compensate again. The test depends critically on the separate conserved load and on direct control of other couplings. Arbitrary material dependence on every setting would remove this inference.
