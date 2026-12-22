[All studies](../../ORDER.md) · [Original source](../../collection/Expanding-Clock/Readout.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# Can a gravitating clock write its own phase into a bit?

[Chapter guide](README.md) · [Numerical calculation](../../collection/Expanding-Clock/pulse.py) · [Log](../../collection/Expanding-Clock/pulse.txt) · [Earlier model](../Quantum-Initial/Model.md)

**Result.** In the expanding homogeneous model a finite memory can record a clock phase, using a positive interaction included inside the gravitational constraint. Once written, the bit probabilities remain fixed. The pulse has finite duration in scale and uses no external time argument. A bounded pulse pressure forces a minimum scale interval of order $N^{-1/2}$ for reliable writing in the stated class. A construction reaches that order while its error vanishes on the concentrated packet family. It fails on sufficiently excited fields.

For 64 groups and clock parameter one, the numerical probability of identifying the hidden sign is 66.65% under an ideal direct phase measurement and 66.58% from the stored bit. Those numbers are calculations in the reduced model.

## 1. Which resource pays for the record?

Use $\eta=1/N$, $g=3/4$, $c(a)=12a/g$, and the nonnegative radial matter Hamiltonian $H_N(a)$ from [the oscillator reduction](../Quantum-Initial/Radial.md). In this paper use the original positive kinetic plus oscillator potential, including the radial measure term. The field ground energy is $3/a$ in the chosen per-group units. Put $s=\lambda\sqrt\eta$, $0\le s<1$. The clock has energy $I+s Z$ where $Z$ is Pauli. Add one two-state memory with free Hamiltonian zero, initially $|0\rangle$. Allow a positive matrix interaction $W(a)$ on clock and memory. Use the expanding branch with the stated quantization

```math
 -P_a^2/c(a)+H_N(a)+I+sZ+W(a)=0,\qquad
 i\eta\,\partial_a\psi=K\psi,\quad K=\sqrt{c(a)}\sqrt{H_N(a)+I+sZ+W(a)} .
```

The memory must receive its signal through this same square root. The pulse is fixed as a function of the scale of the periodic spatial cell. There is no input identifying a preparation. Both arms contribute to the gravitational momentum. In a classical homogeneous energy sector the expanding solution has $P_a=-K$ and $da/dt=2K/c$. The extra per-group energy density and pressure operators, in the same normalization, are
$$
 \rho_W=W/a^3,\qquad p_W=-W'(a)/(3a^2).
$$
The latter comes from varying the cell volume at fixed internal variables. It includes the change of the coupling orientation. When $W$ vanishes the clock again has pressure zero.

This model conserves the homogeneous constraint. It permits energy exchange with expansion. On sufficiently regular states, the derivative with respect to $a$ of the expected total material energy equals the expectation of its explicit derivative, since that energy commutes with its own square root. Thus $\partial_a\langle H_{\rm mat}\rangle=-3a^2\langle p_{\rm mat}\rangle$. The interaction itself is generally incompatible with conservation of the free clock energy. A degenerate memory, a scale-dependent internal potential, initial memory preparation, and the calibration constants are design inputs. This construction assumes access to homogeneous volume. It supplies neither local switching fields nor a covariant apparatus Lagrangian in an inhomogeneous spacetime.

## 2. The pulse

Let $A=a_f$, $B=A+\Delta$, $\Delta=L\sqrt\eta$ with fixed $L>0$. The gate acts only on this interval. Choose a central field energy $`e_*\ge0`$ common to the two preparations at $A$. Put

```math
 d=1+e_*,\quad D=\sqrt{d I+sZ}=\alpha I+\beta Z,\quad
 D_\pm=\sqrt{d\pm s},\qquad b=\frac{D_+-D_-}{2D_-}.
```

Let $\Pi$ be the desired clock projector at $A$, including the known phase calibration. Define $|-\rangle=(|0\rangle-|1\rangle)/\sqrt2$ on the memory and choose

```math
 P=\Pi\otimes |-\rangle\langle-|,\qquad
 R(a)=\exp\left(-iZ\frac{\beta}{\eta}\int_A^a \sqrt{c(v)}\,dv\right),
 \qquad M(a)=bI+R(a)P R(a)^\dagger .
```

The identity on the other subsystem is understood. With $u=(a-A)/\Delta$ take
$$
 \theta(a)=\pi u-\tfrac12\sin(2\pi u),\quad
 q(a)=\frac{\eta\theta'(a)}{\sqrt{c(a)}},\qquad
 W(a)=(D+q(a)M(a))^2-D^2 .
$$
Extend $W$ by zero. This is continuously differentiable including the ends. $W$ acts only on the four internal levels. No dependence on the field operator is hidden in $d$.

**Positivity.** For $Q=RPR^\dagger$,
$$
 DM+MD=2bD+2\alpha Q+\beta(ZQ+QZ)\ge(2bD_--2\beta)I=0.
$$
Since $q\ge0$, $W=q(DM+MD)+q^2M^2\ge0$. The bias $b$ is included in the energy budget. At exactly the calibrated field energy the positive root gives $\sqrt c(D+q M)$. Moving into the rotating clock frame leaves the gate generator $\eta\theta'(bI+P)$ up to scalar terms. The endpoint unitary from this term, apart from a scalar phase, is
$$
 e^{-i\pi P}=(I-\Pi)\otimes I+\Pi\otimes X_{\rm mem}.
$$
In particular a ready memory flips exactly for the yes subspace. After $B$, $K$ is the identity on memory tensored with the remaining evolution. All memory statistics persist, including coherences. A durable record here means unitary isolation. There is no environmental stabilization or erasure mechanism.

## 3. Error for a fluctuating quantum field

The field can be entangled with the clock at $A$. Write $X_a=1+H_N(a)$ and measure the spread relevant to the pulse by

```math
 \delta_A=\|(X_A^{-1/2}-d^{-1/2})\psi_A\| .
```

A spectator purification permits the same argument for a mixed input. Weak concentration of the spectral distribution of $H_N(A)$ at $`e_*`$ gives $\delta_A\to0$, since the squared function in the norm is bounded and continuous on the spectrum.

**A bound on how much the field can change during writing.** For $a_2\ge a_1$ and $y=a_2/a_1$, the positive kinetic and potential terms scale as $y^{-3}$ and $y$. Thus in quadratic forms
$$
 y^{-3}H_N(a_1)\le H_N(a_2)\le y^3 H_N(a_1).
$$
The inverse square root reverses order on strictly positive operators. This follows by integrating the resolvent inequalities with weight $t^{-1/2}/\pi$ over positive $t$. Consequently

```math
 \|X_{a_2}^{-1/2}-X_{a_1}^{-1/2}\|\le \log(y)/\sqrt3 .
```

Indeed the scalar derivative in log scale at either comparison endpoint is bounded by $\sup_{x\ge0}3x/(2(1+x)^{3/2})=1/\sqrt3$. This also bounds the change of the Heisenberg observable $X_a^{-1/2}$ for any evolution whose instantaneous generator commutes with $X_a$. One justification is to use piecewise frozen generators. During each step the frozen observable is invariant, and the bounds on its jumps add. Take the strong propagator limit on a compact expanding interval. Equivalently differentiate the conjugated observable on the common form core. The resolvent representation gives its bounded weak derivative with the same bound.

**Comparison generator.** Let $V=s Z+W$, $\mu(a)$ a real scalar to be chosen. Compare the actual $K$ with
$$
 K_{\rm ref}=\sqrt c\left(\sqrt{X_a}-\sqrt d+D+qM+
                    \mu(a)(X_a^{-1/2}-d^{-1/2})\right).
$$
The reference is a sum of a field generator and the exactly calibrated clock and memory generator from §2. The field evolution therefore leaves its ideal memory probability equal to the initial expectation of $\Pi$, even for entangled inputs. The scalar correction uses only the field and serves to bound the error. It is absent from the apparatus. Both evolutions are bounded perturbations of the common field generator on each finite interval for fixed $N$. In particular, at each $a$ one may diagonalize $X_a$ and the finite matrix $V(a)$ separately.

For a simultaneous spectral pair $x,v$ set $y=x^{-1/2}$. The derivative of $\sqrt{x+v}-\sqrt x$ with respect to $y$ is
$$
 \frac{v}{\sqrt{1+vy^2}(1+\sqrt{1+vy^2})}.
$$
Use $m=\min(d,1+3/B)$ and $r=\sqrt{1-s/m}$. The derivative, for the segment between $x^{-1/2}$ and $d^{-1/2}$, lies in $[-l_-,l_+(a)]$ where

```math
 l_-=\frac{s}{r(1+r)},\qquad l_+(a)=\frac{s+\|W(a)\|}{2}.
```

Set $\mu=(l_+-l_-)/2$. The scalar mean value inequality then bounds $K-K_{\rm ref}$ on any vector by $\sqrt c(l_++l_-)/2$ times the norm of $X_a^{-1/2}-d^{-1/2}$ applied to that vector. Using this on the reference solution and integrating the difference of the two evolutions gives a norm error bounded by

```math
 \frac1\eta\int_A^B\sqrt{c(a)}\,\frac{l_+(a)+l_-}{2}
           \left(\delta_A+\frac{a-A}{\sqrt3 A}\right) da .
```

The same number bounds the absolute error in a memory probability, by pure-state trace distance after purification.

Put $`q_* = 2\pi\eta/(\sqrt{c(A)}\Delta)`$. The symmetric envelope $`q_*\sin^2(\pi u)`$ bounds $q$. Hence the pulse norm has a symmetric upper envelope $`2D_+(1+b) q_*\sin^2(\pi u)+(1+b)^2 q_*^2\sin^4(\pi u)`$ with average

```math
 \overline W=D_+(1+b)q_*+\tfrac38(1+b)^2q_*^2 .
```

The first moment of this envelope is half the interval times its integral. The following single expression therefore bounds the readout error

```math
 \boxed{\mathcal E\le
 \frac{\sqrt{c(B)}\,\Delta}{\eta}
 \left(\frac{s+\overline W}{4}+\frac{s}{2r(1+r)}\right)
 \left(\delta_A+\frac{\Delta}{2\sqrt3 A}\right).}
```

With $A,L,\lambda,d$ fixed, this is $O(\delta_A+\sqrt\eta)$. No rate on concentration is needed for convergence. For a family coming from the packet construction, concentration at a fixed scale also follows by replacing each branch in norm by its leading packet. On a localized smooth packet the action of $`H_N(A)-e_*`$ has norm $O(\sqrt\eta)$ by expansion of its kinetic and potential terms. Apply the bounded inverse-square-root witness before discarding the small norm remainder. The control phases and the center must be chosen in advance, identically for both signs.

## 4. What the detector costs, and a converse

The per-group pulse energy obeys

```math
 \|W\|\le W_{\max}=\left(2D_++q_*(1+b)\right)q_*(1+b).
```

Take $`q'_*=2\pi^2\eta/(\sqrt{c(A)}\Delta^2)+q_*/(2A)`$ and $`\phi_*=\beta\sqrt{c(B)}/\eta`$. Then $`|q'|\le q'_*`$ and $`\|M'\|\le\phi_*`$ since $`\|[Z,Q]\|\le1`$ for a projection $Q$ and Pauli $Z$. The latter commutator has only off-diagonal blocks in the $Q$ decomposition. Thus

```math
 \sup\|p_W\|\le \frac{2(D_++q_*(1+b))}{3 A^2}
                    \big(q'_*(1+b)+q_*\phi_*\big).
```

For $\Delta=L\sqrt\eta$, the peak per-group energy is $O(\sqrt\eta)$ and the pressure bound is $O(1)$. The integrated pressure magnitude goes to zero. At fixed $L$ the actual total energy scale in the original units includes a factor $N\mathcal V$, so the pulse can still cost order $`\sqrt N\,\mathcal V`$. Bounded pressure can be large. No energy condition for general matter is inferred from positivity of $W$.

**Converse.** Consider any continuously switched $W\ge0$ on the finite apparatus, zero at both ends and with $`\sup\|p_W\|\le p_*`$. Keep the same square-root law and free clock. Write $K_0$ for $W=0$. By [square-root order](https://encyclopediaofmath.org/wiki/Lowner-Heinz_inequality) or its positive resolvent integral,

```math
 0\le K-K_0\le
 \frac{\sqrt{c(B)}\|W\|}{2\sqrt{1-s}} I .
```

Indeed one can replace the upper perturbation by $`\|W\| I`$ before evaluating the scalar difference. In the interaction picture the spectral width has the same upper bound. A normalized state moving under a generator of width $w$ has projective angular speed at most $w/(2\eta)$. Subtract its instantaneous mean to obtain its orthogonal velocity, whose norm equals the standard deviation divided by $\eta$. Subtracting the midpoint of the spectral interval instead gives an upper bound on that norm. Integration bounds the angle $\arccos|\langle\psi_{\rm initial},\psi_{\rm final}\rangle|$ from above, as in [Anandan and Aharonov](https://journals.aps.org/prl/abstract/10.1103/PhysRevLett.65.1697).

If even one input flips the ready memory with probability at least $1-\epsilon$, the interaction-picture final overlap with that input is at most $\sqrt\epsilon$. The free evolution never flips the bit. Hence

```math
 \frac{4\eta\sqrt{1-s}}{\sqrt{c(B)}}\arccos\sqrt\epsilon
 \ \le\ \int_A^B\|W(a)\|\,da
 \ \le\ \min\left(\Delta\sup\|W\|,\frac34 B^2 p_* \Delta^2\right).
```

The pressure bound follows by integrating the two endpoint cones of slope $`3B^2p_*`$. For a fixed compact scale range, finite uniform pressure bound and a flip probability bounded away from zero, $\Delta$ must be at least order $\sqrt\eta$. With this width the peak energy must also be at least order $\sqrt\eta$. The gate attains both orders for a calibrated yes input, without an optimality claim about constants or other classes of coupling.

**Why no finite pulse works on all field states.** At fixed $N$ the radial field has discrete levels going to infinity. For a bounded clock and memory potential, $K(a)-K_0(a)$ is compact in the radial field times the finite apparatus at each scale. In the instantaneous radial basis its block norms decrease as $O(x^{-1/2})$ for large field energy $x$, by the same square-root estimate. Take an orthonormal sequence of radial inputs tensor the same yes eigenstate and ready memory. The free evolution preserves orthonormality at every $a$. The compact difference applied to this sequence tends to zero in norm pointwise. Its uniform bound on the pulse interval permits dominated convergence in the integral for the propagator difference. The flip probability therefore goes to zero on that sequence. The concentration premise in §3 has physical content.

## 5. Many energy levels and an arbitrary binary test

For a fixed finite clock dimension use

```math
 E(a)=\bar E(a)I+S(a),\qquad
 \bar E(a)=\tfrac12+\tfrac1{2a},\qquad
 S(a)=\sqrt\eta\,\mathrm{diag}(d_i+r_i/a).
```

Keep the coefficients fixed as $\eta\to0$. Use $X_a=H_N(a)+\bar E(a)$, $`d(a)=e_*+\bar E(a)`$ and $D(a)=\sqrt{d(a)I+S(a)}$. The clock is positive for sufficiently small $\eta$. Use a constant $b$ at least the supremum of $(D_{\max}(a)-D_{\min}(a))/(2D_{\min}(a))$ on the interval, which can be taken $O(\sqrt\eta)$. Use the diagonal rotating frame generated by $`\sqrt c\,(D-\alpha I)`$ with any smooth scalar center such as $`\alpha=\mathrm{tr}\,D/\dim D`$. All matrices in that integral commute. The positivity proof at each scale uses the midpoint of the extreme eigenvalues in its estimate and is independent of the phase center.

For any desired binary clock effect $0\le F\le I$, define in the memory basis

```math
 J=\begin{pmatrix}\sqrt{I-F}&\sqrt F\\
                  \sqrt F&-\sqrt{I-F}\end{pmatrix},
 \qquad P=(I-J)/2.
```

$J$ is a Hermitian involution by functional calculus, so $P$ is a projection. Applying $J=e^{-i\pi P}$ to a ready memory gives probability $\langle F\rangle$ for one. Use this $P$ in §2, with $D(a)$ in place of $D$. The full matter square and the interaction energy remain positive. For a projector one may use the simpler controlled flip from §2.

The norm of $S$ is $O(\sqrt\eta)$ uniformly. In the error proof take $`s=\sup\|S\|`$ and $m=\inf\bar E\ge1/2$. Both $X_a$ and $d(a)$ satisfy the two-sided form comparison by $y^{\pm3}$ used in §3. Inverse square roots then vary by at most $3\log(y)/(2\sqrt m)$ each, by applying the comparison on subintervals and taking a fine partition. The same argument gives probability error $O(\delta_A+\sqrt\eta)$, uniformly over binary effects. Also $D'=O(1)$ and $M'=O(\eta^{-1/2})$, so $`\|W'\|=O(1)`$ by differentiating $q(DM+MD)+q^2M^2$. The pressure is again bounded. This extension holds for any fixed finite clock. It provides no dimension-uniform resources for an unbounded spectrum or increasing coefficients.

## 6. Finite check

[The calculation](../../collection/Expanding-Clock/pulse.py) integrates the field, clock and memory together. Use $\lambda=1$ or $2.5$, $A=3$, $L=1/2$, $g=3/4$ and the signed preparation $z=\pm1/(2\sqrt N)$. Take the central $d=3.6682971677791336$ and elapsed time $T_0=2.883414574254017$ from the central trajectory at $A$. The same calibration is used on both signs. For a plus guess use $\Pi=U^\dagger(I-Y)U/2$, $U=\exp(i\lambda\sqrt N T_0 Z)$. The minus orientation of the $Y$ measurement accounts for the negative time slope. The clock starts in the plus eigenstate of $X$.

Here are implementation details for reproduction. In the instantaneous radial oscillator basis with levels $n\ge0$, $H_N$ has eigenvalues $(3+2n\eta)/a$. For the $6N$ oscillators write $b_j=(q_j+i p_j)/2$ at $a=1$. The raising operator $\sum_j (b_j^\dagger)^2/2$ has radial matrix elements $g_n=\sqrt{(n+1)(3N+n)}$ between $n$ and $n+1$, by the commutation relations on successive radial vacuum excitations. Dilation of the wave function by $q\mapsto aq$ adds the antisymmetric term $(g_{n-1}v_{n-1}-g_n v_{n+1})/a$ to the derivative of the coefficient $v_n$. In these conventions the initial radial coefficients are proportional to

```math
 \sqrt{(3N)_n/n!}\left(\frac{i z}{1+\sqrt{1+z^2}}\right)^n
```

where $`(x)_n`$ is a rising factorial. This follows by expanding the squeezed Gaussian as the exponential of the pair raising operator. The code removes an irrelevant common phase on the first leg. During the pulse it uses the rotating frame, removes the scalar $`\sqrt c\,\alpha`$, and evolves the two memory $X$ sectors separately. Their half-difference gives the memory-one amplitude.

| Groups | $\lambda$ | Ideal direct decision | Stored decision | Estimated error allowance from §3 |
|---:|---:|---:|---:|---:|
| 16 | 1 | 0.666534 | 0.664285 | 0.288389 |
| 16 | 2.5 | 0.513924 | 0.513491 | 0.537633 |
| 64 | 1 | 0.666462 | 0.665803 | 0.134804 |
| 64 | 2.5 | 0.516997 | 0.515380 | 0.233627 |

The two radial truncations per row agree to displayed precision. The [log](../../collection/Expanding-Clock/pulse.txt) includes the inverse-energy witness and energy and pressure ceilings. The last column evaluates an analytic inequality using a numerically estimated incoming spread. It is deliberately conservative and supplies no rigorous interval enclosure for the finite simulation. It concerns error in reproducing the phase measurement, distinct from error in guessing the sign. The weaker signal at the larger splitting survives the writing step.
