# A clock can leave a large spin record while barely changing its completion rate

**R77 · Daniel John Murray · Bounded Observer programme**  
[Guide](../README.md) · [R76 relay](../../R76/Relay/README.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Residence.lean) · [Compiler](Lean-log.txt)

The [two-probe comparison](../../R76/Bridge/README.md) could not tell a single transition from a path through two additional states. Here we give an extra spin a small energy shift **only while the system occupies either temporary state**. This is an explicit new capability of the meter. We keep the original field operations, clock and two probes running throughout.

For the paired experiment the calculated mean spin reading is **above 0.19876** on a scale from −1 to 1. The absolute change of the completion probability is **less than 0.00011**. The original equality of x and z readings at one-probe flip fraction 0.20 survives exactly. An instrument that can only see the original two-probe contrast would miss the new signal.

A second setting exposes a hazard. In a particular sector the mean spin is positive over all launches and negative if we count only finished clocks. The unfinished trials carry decisive information.

## 1. A local clock for a temporary state

Use the [R76 relay](../../R76/Relay/README.md) with the two temporary labels $a,b$ between the penultimate word $L$ and the final word $R$. Write $\Pi_a,\Pi_b$ for their projectors and $\Pi=\Pi_a+\Pi_b$. With $d=\pm1$, let
$$
F_d=d\Pi_a+\Pi_b,\qquad
H_{\rm joint}=H_{\rm relay}\otimes I+q\Delta F_d\otimes Z_{\rm tag}.
$$
The sum setting $d=1$ responds to both labels equally. The difference setting $d=-1$ uses the incoming left direction $Z_\ell$ at the center, so $F_{-1}=Z_\ell\Pi$. The new register is a degenerate qubit prepared in the positive x state. Read its y Pauli component at the query. The Hamiltonian stays fixed, with no pulses keyed to the arrival. The flag and the adjacent heights are local to the central exchange. The preparation, relative phase axes, sign convention and query are stipulated. The cost of resetting the apparatus is outside this one-query model.

**Price of the instrument.** Put half the added operator $U=q\Delta F_d Z_{\rm tag}$ on each incident edge. At both labels the two directions are opposite. These shares conserve the total price and are forced equal by the signed loop condition for contributions confined to that pair. The change of the central log scale is exactly $Z_\ell U/2$, with no changes elsewhere. Thus the sum setting introduces a signed scale correction and the difference setting an unsigned one, each multiplied by the tag sign. They follow directly from the [edge law](../../R75/Geometry/README.md) since the new terms commute with direction. This check accounts for what the instrument contributes to scale. It does not show that the spin can sense gravity without the assumed local coupling.

Take the original relay rates $g=10^{-8}$, $\Delta=10^{-4}$, $\nu=10^{-13}$, with $q=0.1$ when on and $q=0$ when off, allowing $|q|\le0.1$ and original probe eigenvalue $|s|\le1$. The new norm cost is at most $10^{-5}$. The central generator on the marked path has norm at most
$$
\sqrt2\Delta+\sqrt{g\Delta}+|q|\Delta <
1/2048-21/100000-5\nu/4 .
$$
The other central exchanges act on disjoint configurations. This fits the old reserve with positive slot prices. The Hamiltonian charges the instrument on both forward and reverse travel. All of these rates are in model units.

## 2. A finite-strength lower bound on residence

Let $\psi_\pm(t)$ evolve with $H_{\rm relay}\pm q\Delta F_d$ from the same unit vector. Set $P$ to the projector onto the unflagged final word. With $Y$ the all-launch tag score and $Y_R$ the score setting unfinished clocks to zero,

```math
Y=\mathrm{Im}\langle\psi_+,\psi_-\rangle,\qquad
Y_R=\mathrm{Im}\langle\psi_+,P\psi_-\rangle,\qquad
p=\tfrac12(\|P\psi_+\|^2+\|P\psi_-\|^2).
```

The conditional mean among completed trials is $Y_R/p$ when $p>0$. Reversing $q$ leaves $p$ unchanged and negates both scores. The spins are still accessible on unfinished trials by assumption.

Differentiating the overlap in processing time gives

```math
Y(T)=2q\Delta\int_0^T\mathrm{Re}\langle\psi_+(t),F_d\psi_-(t)\rangle\,dt .
```

Since $F_d$ is a sign or identity on the flagged space and vanishes outside it, the absolute integrand is at most half the sum of the two flag probabilities. Write $\mathcal T_q$ for the integrated average flag probability. Then

```math
\boxed{|Y(T)|\le2|q|\Delta\,\mathcal T_q.}
```

This holds at finite strength for either setting. It refers to the coupled dynamics. At $d=1$ the derivative with respect to $q$ at zero is exactly $2\Delta\mathcal T_0$. The $d=-1$ derivative uses the integrated difference of the unperturbed probabilities. Neither interpretation follows for the filtered score $Y_R$.

## 3. The two probes keep their original phase

In the old probe sector $s$, the two new diagonal potentials on $a,b$ leave the only complex forward bond proportional to $1-is$. Rephase $b,R$ so this bond becomes real with magnitude $\Delta\sqrt{1+s^2}$. Both tag sectors use the **same** rephasing. Opposite $s$ have identical remaining dynamics with opposite endpoint phases. All tag values can be retained among the spectator registers in the [R76 proof](../../R76/Pair/README.md). Thus the single-probe flip law, paired contrast and canceling-sector identities still apply. Keep the tag installed in the unprobed reference too.

At the declared strength of the original probes, $s^2=1/4$ for a single probe. A pair initialized at $|00\rangle$ has equal weights on $s^2=0,1$. Measure the tag without resolving the original probes. At $T=9\pi/g$ we obtain the following predictions. Each numeric column has absolute error below $0.000005$ including the specified momentum tilt.

| $s^2$ | tag setting | readiness $p$ | ready score $Y_R$ | all-launch $Y$ |
|---:|---|---:|---:|---:|
| 0 | off | 0.99989999 | 0 | 0 |
| 0 | sum | 0.99651589 | 0.26313219 | 0.26328931 |
| 0 | difference | 0.99050588 | −0.08656012 | −0.08455485 |
| 1/4 | sum | 0.97819626 | 0.21724752 | 0.21414547 |
| 1/4 | difference | 0.96855716 | −0.06712864 | −0.04211307 |
| 1 | off | 0.82681066 | 0 | 0 |
| 1 | sum | 0.83000067 | 0.12334372 | 0.13425325 |
| 1 | difference | 0.82077337 | −0.03507646 | 0.01006836 |

For the paired sum experiment with $q=0.1$, $p$ goes from about 0.91336 to 0.91326. The small calculated difference results partly from opposite readiness changes in the two sectors. It is not a bound on the full state disturbance. The all-launch mean $Y>0.19876$ implies $\Delta\mathcal T_q>0.9938$, even though the average flagged fraction need only exceed about 3.51 parts per million. Here the scale of the coupling relative to $g$ is large. Calling the meter weak relative to the auxiliary gap does not make it weak relative to a clock transition.

For $s^2=1$ in the difference setting, unfinished trials contribute more than 0.045 to $Y$. Ignoring them reverses its sign. This is a prediction for a prepared sector, not the sign of the mixed two-probe average.

## 4. Certifying the numbers without evolving the whole web

Use units $g=1$ for the calculation, put $h=\Delta/g=10000$, $\tau=gT=9\pi$, and first omit the tilt. In the rephased basis and the positive tag sector take the block form of the relay

```math
H=\begin{pmatrix}A&W^\dagger\\W&D\end{pmatrix},\qquad
D=h\begin{pmatrix}dq&r\\r&q\end{pmatrix},\quad
r=\sqrt{1+s^2},\quad W=\sqrt h\,\mathrm{diag}(1,-1)
```

where $W$ acts only from $L,R$ into $a,b$. The low block $A$ has the last bond removed. Let

```math
E=D^{-1},\qquad
A_* = A-W^\dagger E W,\qquad
N=I+W^\dagger E^2 W,\quad G=N^{-1/2},\quad B=G A_* G,\quad K=G^2 A_* .
```

On the endpoint pair the added low block is

```math
J=\frac1{r^2-dq^2}\begin{pmatrix}q&r\\r&dq\end{pmatrix},\qquad N_{\rm pair}=I+J^2/h .
```

In particular the normalized low generator $B$ is Hermitian. The correction $G$ is important for the accuracy here. A static elimination alone misses it.

**Lift and error bound.** Use the column

```math
\mathcal L=\begin{pmatrix}I\\ -EW-E^2WK-E^3WK^2\end{pmatrix}.
```

Since $`NK=A_*`$, multiplication gives the exact residual

```math
H\mathcal L-\mathcal L K=
\begin{pmatrix}-W^\dagger E^3WK^2\\ E^3WK^3\end{pmatrix},\qquad KG=GB .
```

For the original launch $u$, $Gu=u$ and $\mathcal LGu=(u,0)$. The first powers through degree three do not reach the changed endpoint terms. Thus $`\|B^2u\|<2,\ \|B^3u\|<4`$ by the first three free rank weights. For example the squared norms are at most 3 and 15 by comparison with upward weights $1,\sqrt2,\sqrt3$. Use $`\|E\|\le1/[h(1-|q|)]`$, $`\|G\|\le1`$ and $`\|W\|=\sqrt h`$. Integrate the derivative of $e^{-i(\tau-t)H}\mathcal LG e^{-itB}u$. The difference between the full evolved vector and $\mathcal LG e^{-i\tau B}u$ has norm at most
$$
\beta=\frac{\tau(2+4/\sqrt h)}{h^2(1-|q|)^3}<8\cdot10^{-7}.
$$
This accounts also for the two temporary amplitudes used in the all-launch score. The two-sector spin state has the same error bound, so each norm-one observable has error at most $2\beta+\beta^2$.

**Tilt cancellation.** Restore the two allowed [momentum patterns](../../R75/Feedback/README.md). Either gives a real diagonal potential $V$ with norm at most $4\nu/g$. The temporary words inherit zero tilt from $L,R$. Introduce a scalar multiplier $\xi$ of $V$. After rephasing, every hopping bond joins opposite parities. Extend rank parity to $a$ even and the second flag odd, and denote the parity matrix by $C$. After common constants are removed the sector Hamiltonians satisfy $H(-q,-\xi)=-C H(q,\xi) C$. The real initial word has even parity. Thus switching the tilt sign exchanges the two tag branches, conjugates and applies $C$. Both y scores and the average readiness are even functions of $\xi$.

The derivatives of a unitary orbit with respect to $\xi$ have norms bounded by $`\tau\|V\|`$ and $`(\tau\|V\|)^2`$ in orders one and two, by one and two insertions of $V$ in the evolution integrals. A norm-one expectation therefore has second derivative at most $`4(\tau\|V\|)^2`$ in absolute value. Evenness makes the first derivative at zero vanish. The error from using $\xi=0$ instead of $\xi=1$ is at most $2(4\nu\tau/g)^2$. This argument uses the original graph even though the perturbed dynamics can leave the rank subspace. Combined with the lift bound the allowance is below $4.3\cdot10^{-6}$.

**Numerical enclosure.** At zero tilt the 325-dimensional [rank chain](../../R74/Walk/README.md) is invariant. The bare weights are $\sqrt{(j+1)(324-j)}/18$ for $0\le j<324$. Only the last two ranks and their incident bonds change. The bare norm is at most 18 using the positive vector of square roots of binomial coefficients. In all tabulated cases $`\|J-X\|<1`$, for $X$ the last unit exchange, and $`\|G\|\le1`$, so $`\|B\|\le19`$. The [code](check.py) uses Arb balls at 1,120 bits to apply the degree-1,600 Taylor polynomial and adds the unitary remainder bound $(19\tau)^{1601}/1601!$ to every coordinate. It then evaluates the full lift. Real bond parity determines the negative tag branch. Interval widths, analytic errors and rounding are checked together. A separate floating-point diagonalization on all 327 ranks, including the two temporary labels, and smaller direct tests of 48 generators on 72 configurations check the signs, evolution and price accounting.

## 5. A limiting ratio that loses the gap

At $s=q=0$ and zero tilt, let $h\to\infty$ holding the scaled query time fixed. The lift shows uniformly up to $\tau$ that the flag amplitudes times $\sqrt h$ approach the exchanged low amplitudes, up to signs. Indeed $G\to I$ and $B$ tends to the free rank chain, while the other lifted terms after this scaling vanish as $O(1/h)$ or faster. Thus $a$ tracks $R$ and $b$ tracks $L$. The flagged probability tends to zero yet its integral weighted by $\Delta$ stays finite.

Let $n=324$, $m=18$. For the free chain put

```math
I_R=\int_0^\tau \sin^{2n}(t/m)\,dt
=\frac{m\pi}2\binom{2n}{n}4^{-n},\qquad
I_L=\int_0^\tau n\sin^{2n-2}(t/m)\cos^2(t/m)\,dt
=\frac{n}{2n-1}I_R .
```

The second identity follows by integrating the derivative of $\sin^{2n-1}(x)\cos x$. The two all-launch **slopes at zero tag strength** therefore tend to $2(I_L+I_R)\approx 2.65902$ and $2(I_L-I_R)\approx-0.88452$. The limiting ratio, difference over sum, is exactly $-(n-1)/(3n-1)=-323/971$. This uses the zero-strength derivatives at each gap and then takes the gap limit. It does not assign these slopes to a finite-strength read.

## 6. What this rules out

If the direct clock has no temporary flag and the two implementations are probed with a calibrated interaction strictly confined to that flag, the direct clock gives zero for both spin scores. The relay predicts a signal. A positive result alone would not prove that the temporary labels exist, because an independent local interaction can imitate the response. Already at low frequency, directly changing the last block by $J(q)-J(0)$ reproduces the static elimination. Its two diagonal terms change by $q/r^2$ and $dq/r^2$ to first order. Direct pickup of the endpoint occupations is therefore a serious control. Read the baseline with the tag disabled, reverse its sign, test both sum and difference settings and vary the gap while keeping the original probe preparation fixed. The location and selectivity of the coupling require independent evidence. In particular this design does not establish a gravitational origin of the measured spin.

### What interference from other terms is tolerable?

Assume the unwanted joint generator has operator norm at most $\epsilon=0.001g$ at every time. Its effect on a norm-one expectation is at most $2T\epsilon<0.05655$ by integrating the difference of the propagators. Under this additional bound the direct null clock predicts an all-launch tag mean below 0.057, and the paired sum relay above 0.142. For 10,000 independent, identically prepared trials with a valid binary tag read every time, use a predeclared decision threshold of 0.099. Either one-sided error is below $\exp[-10000(0.042)^2/2]<0.00015$ by the [bounded-score estimate](../../R76/Test.md). This is an idealized discrimination calculation for those two models. It excludes preparation and readout systematics. In the numerical design the assumed norm bound is only $10^{-11}$ in the original units, a demanding calibration.

There is also a bound on the actual disturbed flag residence. The derivative of the tag's y mean in time is $2q\Delta\langle F_d X_{\rm tag}\rangle$ plus the commutator with the unwanted generator, of magnitude at most $2\epsilon$. The absolute spin-weighted term inside the expectation is bounded by the flag projector since $|F_d X_{\rm tag}|=\Pi$. Integrating gives $|Y|\le 2|q|\Delta\mathcal T_{\rm actual}+2T\epsilon$, even when the unwanted term mixes the tag sectors. A true mean above 0.142 would imply $\Delta\mathcal T_{\rm actual}>0.427$ with this bound. Inferring such a mean from data would also require a statistical lower confidence limit.

[Lean](Residence.lean) checks 22 statements, including the noncommutative lift residuals, block and price identities, error implications, sign reversal margins and limiting ratio algebra. The unitary estimates, rank construction, differential identities and physical assumptions are written arguments. All reported values are mathematical or numerical predictions. No laboratory observations were used.
