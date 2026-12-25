# A finite quantum drive can pay for an invisible pair

**R178 · An autonomous model with a visible record**  
[Guide](README.md) · [Exact inequalities and sample scattering calculations](budget.py) · [Recorded run](budget.txt)

Suppose the extra field starts in its own vacuum and the observer can only launch and read a visible object. How can the observer tell that energy went somewhere else?

In this example the visible object is a quantum particle moving down a track. The kinetic coefficient of one hidden standing wave changes near a single point on that track. The particle itself operates the change. If it leaves two quanta in the standing wave, it travels more slowly. A reversible one-bit register tracks whether the particle has crossed a pair of specified marks. An independent finite clock dates that bit. No time-dependent forcing or direct manipulation of the standing wave enters the experiment.

**Result within the model.** The probability of converting an incoming ground-state channel to the two-quantum channel exceeds $1/30$ over a specified energy band. A finite track, a finite incident packet, a finite clock and a visible-only read give positive records with probability above $0.032$ under the coupled law and at most $0.000005$ under the uncoupled law, conditional on accepting the clock reading. The timing acceptance probability in the example is $1/400$. The bounds prioritize an explicit finite guarantee and cost many trials. A version with just three oscillator levels has total spectrum in $[0,16)$ after an energy shift. The signal persists with the full oscillator. The full oscillator has a finite preparation energy and no hard upper spectral bound.

This is an existence and cost argument for a specified Hamiltonian. The response of the hidden mode to a prescribed local setting comes from the quadratic law of R177. The drive, its position-dependent setting and its coupling to a register are additional choices. Deriving this apparatus from a quantization of gravity or of the entire R177 matter action remains open.

## 1. Fixed Hamiltonian and fair initial conditions

Use $\hbar=1$. R177 gives kinetic mass $m(p)=1+Bp^2$ for one hidden real standing mode at a clock setting $p$. Choose stiffness $\kappa^2=3$ and consider $B=1/2$ against $B=0$. Use a discrete drive coordinate $j$ with setting 2 away from the origin and 1 at the origin. The setting is an operator of the drive position. Neither a drive trajectory nor the time of passage is specified.

With $B=1/2$, the endpoint mass is 3 and the mass at the origin is $3/2$. The endpoint frequency is 1. Use canonical oscillator coordinates $Q,P$ in endpoint units, $[Q,P]=i$. Define $N=(Q^2+P^2-1)/2$ and use a visible hopping energy $K$ on the integer line. The autonomous Hamiltonian is

```math
 (K\psi)_j=2\psi_j-\psi_{j-1}-\psi_{j+1},\qquad
 H=K\otimes I+I\otimes N+|0_{\rm site}\rangle\langle 0_{\rm site}|\otimes V,
 \qquad V=\tfrac12P^2+\delta I.                                      \tag{1}
```

The origin has twice the inverse mass. The real number $-1/4\le\delta\le0$ is an uncertain scalar contact energy. The interval includes zero, the shift $-(\sqrt2-1)/2$ that cancels the local ground-energy difference in the full oscillator, and $-1/4$ that cancels the diagonal incoming vacuum matrix element. A single global energy zero is immaterial. A spatially varying scalar energy is an actual potential, and its possible effect is included.

For $B=0$ the endpoint frequency is $\sqrt3$, independent of the setting, and the hidden Hamiltonian is simply $\sqrt3 N$ in its own endpoint units. Allow the same range of scalar contact energies. Each hypothesis begins with its own stationary endpoint vacuum and **the same visible preparation**, supported away from the contact. Nothing is injected into the hidden oscillator. The initial vacuum is a resource assumption, including the way in which repeated trials are initialized.

In the coupled model,
$$
 V_{nn}=(2n+1)/4+\delta,\qquad
 V_{n,n+2}=-\sqrt{(n+1)(n+2)}/4
$$
in a real phase convention. The even and odd sectors decouple. The coefficient coupling 0 to 2 survives every scalar shift. A classical oscillator at $Q=P=0$ has no corresponding pair response. The quantum effect here uses a change of oscillator eigenvectors as the drive moves, even when a scalar shift removes the local energy difference.

One can retain the full oscillator or compress (1) to all number states $0,\ldots,L$ with $L\ge2$. Compress the **square** $P^2$ after forming it. Squaring a truncated $P$ changes the top diagonal. The estimates below are uniform in $L$ including the untruncated case. The latter defines a semibounded self-adjoint Hamiltonian. For instance at the contact its oscillator part is $3N/2+1/4+\delta-(a^2+a^{\dagger 2})/4$ with the usual oscillator lowering operator $a$. The off-diagonal norm on a vector is bounded by $`\|N\psi\|/2+\|\psi\|/2`$, strictly relatively bounded against $3N/2$. This also gives the resolvent by a convergent series at sufficiently large imaginary spectral parameter. The hopping is bounded.

## 2. A channel opening with a nonzero lower bound

First solve the stationary problem on the infinite track. The free energy at wave number $k$ is $2-2\cos k$, between 0 and 4. A right-moving channel with visible energy $z$ has speed $v(z)=\sqrt{z(4-z)}$. In the coupled model, for incoming total energy $E<2$ there is no free even outgoing excitation. Choose instead

$$
 I_E=[5/2,11/4],\qquad v_0=v(E),\qquad v_2=v(E-2).
$$

Only the channels $n=0,2$ propagate in the even sector. Pair formation costs exactly 2 units of the drive's asymptotic kinetic energy. Elastic visible energies in $I_E$ and the pair's visible energies in $I_E-2$ are disjoint. The velocities are separated too.

Write $k_n=\arccos(1-(E-n)/2)$ for the open channels. For unit incoming amplitude from the left, set

$$
 \psi_{j,n}=\mathbf1_{n=0}e^{ik_0j}+R_n e^{ik_n|j|},\qquad
 A_n=\mathbf1_{n=0}+R_n .
$$

For even $n\ge4$ use $\psi_{j,n}=\beta_n e^{-\theta_n|j|}$ with $2\cosh\theta_n=n-E+2$. At the origin, the free recurrence on the outgoing term produces $-i v_n R_n$ for an open channel and $d_n\beta_n$ for a closed one, where $d_n=2\sinh\theta_n=\sqrt{(n-E)(n-E+4)}$.

Let $Q_c$ project onto these closed even channels, and write
$$
 B_c=\mathrm{diag}(d_n)+Q_cVQ_c,\qquad S=B_c^{-1},
 \qquad w=V_{42}=-\sqrt{12}/4 .
$$

Since $d_n\ge n-E$ and $V\ge-1/4$, $B_c\ge 4-11/4-1/4=1$. This is also valid on every compression with a closed channel. The solution for the closed amplitudes is $\beta=-S|4\rangle w A_2$. Eliminate them to obtain

```math
 M A=i v_0 e_0,\qquad
 M=\begin{pmatrix}
 i v_0-u & -\eta\\
 -\eta & i v_2-z
 \end{pmatrix},\quad
 \begin{aligned}
 u&=1/4+\delta,\\
 \eta&=-\sqrt2/4,\\
 z&=5/4+\delta-w^2\langle4|S|4\rangle .
 \end{aligned}                                                     \tag{2}
```

When $L<4$ omit the closed correction. Always $0\le u\le1/4$ and $1/4\le z\le5/4$. The imaginary part of $M$ is strictly positive, so there is no singular inverse on the band. The same pair amplitude $A_2=R_2=i v_0\eta/\det M$ leaves on both sides. Including the speed factors gives

```math
 p_2(E)=2\,\frac{v_2}{v_0}|A_2|^2
 =\frac{2v_0v_2\eta^2}{|(iv_0-u)(iv_2-z)-\eta^2|^2}
 >\frac1{30}.                                                      \tag{3}
```

Indeed $55/16\le v_0^2\le4$, $7/4\le v_2^2\le39/16$. The numerator is at least $\sqrt{385}/32$ and the determinant magnitude at most $\sqrt{65}/2+1/8$. Probability is conserved since the imaginary part of $A^\dagger M A=i v_0\overline{A_0}$ gives $|A_0|^2+|R_0|^2+p_2=1$. With $B=0$ the only wave present is the elastic wave with $A_0=i v_0/(i v_0-\delta)$. The scalar contact can reflect the particle but cannot open a second asymptotic energy.

The diagonal bound on $S$ controls *all* higher even levels, including virtual excursions. Thus (3) survives removal of the number cutoff for this one standing mode. An unlimited number of spatial modes would be a different limit.

## 3. A launch, two marks and a bounded register

We now replace the formal incoming energy eigenstate with one finite preparation. The proof uses a reference packet on the infinite track only to bound errors. Choose

```math
 T=10^8,\qquad
 f(E)=\sqrt{32/3}\,\sin^2(4\pi(E-5/2))\quad(E\in I_E)
```

and zero elsewhere. Then $\int |f|^2dE=1$. Let $g=f/\sqrt{2\pi v_0}$. A normalized free incoming state is

```math
 \varphi_j(t)=\int_{I_E}g(E)e^{ik_0(E)j-iEt}\,dE.
```

Use the visible packet obtained by restricting $\varphi(-T)$ to the integer sites $-2.3T\le j<-1.7T$ and normalizing. Use a finite track $-64T\le j\le64T$ with the two outer hopping links deleted. The hidden state is the endpoint ground state. The labels $-T$ and $+T$ refer to times relative to the center of the comparison packet. Elapsed time from the actual launch starts at zero.

Use a two-state register without intrinsic splitting and define
$$
 \chi(j)=\mathbf1_{|j|\le1.7T},\qquad
 W=\sum_j|j\rangle\langle j|\otimes I_{\rm hidden}\otimes X^{\chi(j)}
$$
where $X$ flips the register. Take the time-independent Hamiltonian $W(H\otimes I_{\rm bit})W^\dagger$ on the finite track. This simply attaches a bit flip to hopping across either boundary of the marked interval. The initially zero bit exactly reports membership in that interval, because $W$ acts trivially on the initial support. All interference is included in this unitary construction. The read is reversible, so late enough arrivals eventually erase it. A clock is necessary.

Let $\varepsilon=1/4000$. For observation time $0.99T\le t\le1.01T$ relative to the packet center, we will prove

```math
 \begin{aligned}
 \Pr(\text{bit}=1\mid B=1/2,t)&\ge(\sqrt{1/30}-8\varepsilon)^2,\\
 \Pr(\text{bit}=1\mid B=0,t)&\le(8\varepsilon)^2 .
 \end{aligned}                                                     \tag{4}
```

The speed interval of the elastic packet lies above $1.85$ and the speed of the pair channel lies below $1.57$. The marks separate them with a finite margin. Both left and right moving packets count, so ordinary elastic reflection alone cannot produce the delayed signal at the stated accuracy.

## 4. Finite packet error proof

**Coherent packet solution.** Multiply the stationary solutions of §2 by $g(E)e^{-iEt}$ and integrate. Denote this exact infinite-track solution by $\Psi(t)$. For $B=0$ use just the scalar scattering solution. In the coupled case the closed component is square summable uniformly on the band, including its derivatives used below. The open components are restrictions of square summable free packets to the two half-lines. The recurrences therefore give the Schrödinger equation for the packet. For the full oscillator, $S$ maps into the domain of $N$ by the relative bound in §1 and boundedness of $d_n-n$ on the band, so the contact equation holds there too.

The comparison outgoing free packet has amplitude $A_n e^{ik_n j}+R_n e^{-ik_n j}$ integrated with the same weight on the whole line in each open channel. The two directions have disjoint Fourier support. Parseval's identity and $`dE=v_n\,dk_n`$ give total norm one and squared norm $`\int |f|^2p_2\,dE`$ in channel 2. The free visible energy drops by $`2\int |f|^2p_2\,dE`$, matching the hidden excitation energy. This equality concerns the scattering comparison states. At finite times the contact energy must also be included.

**Uniform derivatives.** The following deliberately loose bounds hold over the band. The entries are upper bounds on the magnitude or operator norm and its first two energy derivatives.

| Quantity | Value | First | Second |
| --- | ---: | ---: | ---: |
| $f$ | 4 | 42 | 1100 |
| $g$ | 4 | 50 | 1400 |
| $S$ | 1 | 2 | 9 |
| $A$ | 2 | 10 | 100 |
| $R$ | 3 | 10 | 100 |
| $\beta$ | 2 | 14 | 158 |
| Closed sequence $`C(E)=(\beta_n e^{-\theta_n\lvert j\rvert})_{j,n}`$ in total norm | 4 | 32 | 388 |

Here $v_n>1$ and $|v_n'|,|v_n''|\le2$ by $v_n'=(2-E+n)/v_n$, $v_n''=-4/v_n^3$ and the actual lower bounds of §2. Also $|d_n'|\le2$, $|d_n''|\le1$ follow from $d_n\ge\sqrt{105}/4$ and $d_n'^2=1+4/d_n^2$, $d_n''=-4/d_n^3$. Differentiating the inverse gives the bounds for $S$. The contact matrix satisfies $`\|M^{-1}\|\le1`$ by its imaginary part, $`\|M'\|\le4`$ and $`\|M''\|\le9`$. Differentiate (2) twice to obtain the rows for $A,R$, valid also for the one-channel null. The product rule on $\beta=-S|4\rangle w A_2$ gives the next row.

For the last row, $e^{-\theta_n}\le1/2$ and $|\theta_n'|,|\theta_n''|\le1/2$ by $\theta_n'=-1/d_n$. The map extending contact data to all closed sites has norms at most $2,2,8$ for orders zero through two. Square and sum the bounds $2^{-|j|}$, $|j|2^{-|j|}/2$, $(j^2/4+|j|/2)2^{-|j|}$ over the line to see this. Two integrations by parts in $E$, with $f=f'=0$ at the endpoints, now bound the entire closed packet norm by $3000/t^2$ for $t\ne0$. This is less than $\varepsilon/10$ at the comparison times.

**Tails of open packets.** A single directed packet component has phase $\Phi=\pm j k_n(E)-tE$ and scalar weight $b=g$, $g A_n$ or $g R_n$. The bounds above give $|b|\le12$, $|b'|\le200$, $|b''|\le6000$. Put $r_j=|j|+T$. Since $k_n'=1/v_n$, $|\Phi''|\le2r_j$ and $|\Phi'''|\le10r_j$. In all of the following tails one has $|\Phi'|\ge r_j/40$.

* At $t=-T$ the incoming packet outside the launch interval, including the site $-1.7T$.
* At $t=-T$ the terms $R_n e^{ik_n|j|}$, and for $0.99T\le t\le1.01T$ the terms $R_n e^{-ik_n|j|}$, on both half-lines.
* At the latter times either freely outgoing elastic direction inside the marks, and either freely outgoing pair direction outside them.

For example inside the marks the elastic margin is at least $(0.99-1.7/1.85)T>2.7T/40$. Outside the marks the pair margin is at least $|j|/1.57-1.01T\ge r_j/40$. The leftmost launch tail uses $|j|/2-T\ge r_j/40$ for $|j|\ge2.3T$. The remaining wrong directions have phase derivatives adding in magnitude.

Integrating twice by parts gives, for each such site,
$$
 \left|\int b e^{i\Phi}dE\right|
 \le \frac{1}{4r_j^2}\big(6000\cdot40^2+
 (6\cdot200+10\cdot12)40^3+12\cdot12\cdot40^4\big)
 =\frac{115680000}{r_j^2}.
$$
The four terms come from $b''$, $3 b'\Phi''$, $b\Phi'''$ and $3 b(\Phi'')^2$ divided by the corresponding powers of $\Phi'$. Since $\sum_j r_j^{-4}\le4T^{-3}$, the norm of any listed single-component tail is bounded by $`231360000\,T^{-3/2}<\varepsilon`$.

**Combining errors.** The normalized launch differs from the full free incoming packet by at most $2\varepsilon$. At $-T$ the exact solution differs from the free incoming one by the two $R_n e^{ik_n|j|}$ tails and the closed component. At positive comparison times its difference from the outgoing free packet consists of $-R_n e^{-ik_n|j|}$ and the closed component. Each comparison costs at most $\sqrt2\varepsilon+\varepsilon/10$. Unitary evolution preserves the initial norm error. Restricting the outgoing pair to the marks loses at most $2\varepsilon$ in norm, and the null elastic packet inside the marks has norm at most $2\varepsilon$.

Lastly, cutting the distant ends adds less than $\varepsilon/10$ for all elapsed times up to $4T$. In the interaction picture of the on-site terms each hopping insertion has norm at most 2 and moves at most one site. The two propagators agree on the launch state through all orders below $60T$. The norm difference is bounded by
$$
 2\sum_{m\ge60T}\frac{(8T)^m}{m!}
 \le 2\sum_{m\ge60T}(8e/60)^m < 4(2/5)^{60T}.
$$
This argument uses only bounded hopping even for the full oscillator. The register transformation preserves the norm comparison. The sum of the errors above is less than $8\varepsilon$, proving (4).

**A finite-time energy debit.** The same estimates show that actual energy has left the visible drive. At every time in (4) the state before the register change of basis differs from the outgoing comparison packet by less than $6\varepsilon$ in norm. Projection onto hidden level 2 commutes with the register change. Thus in the coupled experiment the actual hidden energy above the endpoint vacuum obeys
$$
 \langle N\rangle\ge 2(\sqrt{1/30}-6\varepsilon)^2 .
$$
This bound holds even with all the higher oscillator levels present. One must still account for the contact and the pointer.

Let $\mathcal B$ consist of the origin and the four endpoints of the two marked links. Each outgoing directed component restricted to this set has norm at most $\varepsilon$ by the same phase estimate. For the pair at the origin the phase derivative has magnitude $|t|$. For the elastic component just outside a mark, replacing $1.7$ by $1.7+1/T$ in its margin still leaves the factor $1/40$. Summing two directions and combining the orthogonal channels gives probability in $\mathcal B$ at most $(6\varepsilon+2\sqrt2\varepsilon)^2<(9\varepsilon)^2$. The register change preserves this probability.

The difference of the registered hopping from the bare visible $K$ acts on two disjoint bonds, each with off-diagonal block $I-X$ of norm 2. Its mean has magnitude at most $2\Pr(\mathcal B)$. The contact term is bounded below by $-\Pr(\mathcal B)/4$ and both corrections vanish on the launch support. By conservation of the full energy, during the read window
$$
 \langle K\rangle_{\rm launch}-\langle K\rangle_t
 \ \ge\ 2(\sqrt{1/30}-6\varepsilon)^2-\tfrac94(9\varepsilon)^2
 \ >\ 0.065 .
$$
For $B=0$ the hidden state stays in its vacuum and the absolute change of the mean bare kinetic energy is at most $\tfrac94(9\varepsilon)^2<0.000012$. This is a direct bound on backreaction before the final read. It uses conservation and small boundary probabilities, so it does not require an unbounded hidden energy observable to be continuous in norm.

## 5. Date the record with a finite clock

The register updates autonomously at the two marked links. For a read that does not require precise external timing, add an independent reference of dimension $D=4T$ with Hamiltonian eigenvalues $2\pi m/D$, $m=0,\ldots,D-1$. Start in the equal superposition of energy eigenstates. Its Fourier states label the integer ticks. At elapsed time $s$ the probability of label $a$ is

$$
 p_a(s)=\left|\frac1D\sum_{m=0}^{D-1}e^{-2\pi i m(s-a)/D}\right|^2 .
$$

Assume a single joint read of the bit and reference at an independently uniform elapsed time in $[0,D]$. This specifies the sampling resource explicitly. An observer still needs to prepare the launch and read the register during the first cycle. There is no drive control during flight. Each label has probability $1/D$, since $`\int_0^D p_a(s)\,ds=1`$. Accept $2T-T/200\le a<2T+T/200$, a fraction $1/400$ of all labels. On the circle of length $D$ with distance $d$ from the reported label, the geometric sum gives $p_a(s)\le1/(4d^2)$ for $d>0$. A time outside $|s-2T|\le T/100$ has circular distance at least $T/200$ from any accepted label. Thus the conditional probability of a mistimed observation is at most
$$
 2\int_{T/200}^{\infty}\frac{du}{4u^2}=\frac{100}{T}=10^{-6}.
$$

Using (4), the conditional bit probabilities obey
$$
 P_1>0.032 \quad(B=1/2),\qquad P_0\le0.000005 \quad(B=0).
$$

For illustration, take 60,000 independently initialized trials and call the test positive if any accepted reading shows 1. The miss probability is at most $\exp(-60000\cdot0.032/400)<0.009$, and the false-positive probability is at most $60000\cdot0.000005/400=0.00075$. This deliberately expensive guarantee assumes independent fresh vacuum sectors or an equivalent independently justified reset. Repeating on the same unreset mode need not obey these bounds. Even a single trial gives different distributions for the two hypotheses.

## 6. Energy, finite resources and ways to miss the effect

The total Hamiltonian including the register and reference is time independent. In the incident preparation the contact term is exactly zero and the hidden energy above the endpoint vacuum is zero. The mean drive energy lies in $[0,4]$ and the reference energy is bounded by $2\pi$. Adding $1/4$ to make a common nonnegative lower bound gives a per-trial mean below 11. The register has no energy splitting. The second energy moment is finite as well, since $H$ on the launch vector reduces to $K$ there. This is a bound on the dynamical state supplied to the trial. Fabricating or resetting an apparatus and reading the two visible registers are outside that budget.

For the hard ceiling take $L=2$. In the coupled model $P^2/2\le N+1/2$ as a quadratic-form inequality. Thus on the finite track $H\le 4+2L+1/2$. The free null with $\sqrt3 L$ also satisfies this bound. Including the common $1/4$ and the reference gives an upper bound below 16 and a lower bound of zero for every state. The track has $128T+1$ sites, the reference has $4T$ states and the pointer has two. The ceiling and recorded probabilities do not require fitting a classical switch with infinite available energy. The chosen length and time are large because of the conservative tail estimates. The probability bounds are stable under small preparation error. For example an initial state within trace distance $\xi$ changes the probability of any joint event by at most $\xi$ under the same evolution and read. After conditioning, an error budget must account for the small acceptance fraction.

There is slack for finite specification of the incident packet. Its support has $0.6T$ sites. Approximating each real and imaginary part of its **normalized** amplitude to within $2^{-50}$ and renormalizing changes the initial vector norm by at most $`2\sqrt{1.2T}\,2^{-50}<2\cdot10^{-11}`$. The same error bound propagates through unitary evolution. The reference state is independent of this approximation, so conditioning on its accepted labels leaves the packet error bound unchanged. This estimate concerns specification precision. An economical method of assembling such a long coherent packet is a separate problem.

The counterexamples matter.

* If the entire incoming band lies below 2, parity and energy conservation forbid a propagating pair. Elastic phases can still change through virtual channels.
* If both oscillator quadratures scale together, the contact can take the form $\lambda N+\delta I$ with $1+\lambda>0$. The endpoint vacuum is then exactly invariant. Every visible experiment that preserves this block agrees with the bare scalar contact $\delta$. Frequency variation alone is insufficient.
* The alternative tested here changes the inverse mass at fixed stiffness. Its off-diagonal matrix element cannot be removed by changing a scalar energy zero. Allowing unrestricted counterterms that alter the kinetic coupling, an extra visible energy sink or arbitrary material delays changes the hypotheses. A slow visible arrival alone does not identify an unknown microscopic field.
* The ground state, the calibrated short contact, the hopping law, the visible register and the reference preparation all enter the conclusion. No gravitational or cosmological production is included, and no claim about the continuum field vacuum follows from this one-mode calculation.

The mathematical comparison is therefore precise. One autonomous process with finite energy and a bounded read can make the classical quiet sector operationally distinguishable in a specified quantum model. The backreaction is an exchange of energy with a real excitation channel. No absolute vacuum energy has to be read.
