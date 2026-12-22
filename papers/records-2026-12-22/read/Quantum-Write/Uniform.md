[All studies](../../ORDER.md) · [Original source](../../collection/Quantum-Write/Uniform.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A quantum clock that writes a momentum record at finite action

[Guide](README.md) · [Classical four-field action](../Local-Record/Lift.md) · [Spatial problem](Write.md) · [Checks](../../collection/Quantum-Write/uniform.py) · [Output](../../collection/Quantum-Write/uniform.txt)

**Result.** In the spatially homogeneous quantum system with exactly the four-field target metric of chapter 26 and $\hbar=1$, one can distinguish the two input signs from the output momentum alone. At *any single time* after the read interval, including arbitrarily late times, the wrong decision has probability **below 0.0022** for either sign. A finite, normalizable clock packet powers both the writing interaction and the reading interaction. The bound includes the clock's spreading and reaction. For the active sign the clock loses more than 0.16 in mean kinetic energy. The same bound covers the union of a wrong decision and the clock still being in or behind the interaction region. Randomizing the initial relative phase of the two output bands while keeping the same momentum statistics pushes the active error of this rule above 26%.

This version is an exact autonomous quantum mechanics with a particular preparation. It uses neither a classical trajectory in the Hamiltonian nor a limit of vanishing commutators. The proof controls the error of a comparison with a translating clock. It uses an expensive clock, a focused input, and a phase-sensitive preparation of the output. The first two momentum bands interfere. That interference lets a simple yes/no test carry the sign. The result is about one measurement at any chosen time. It gives no simultaneous probability for repeated interventions.

**Scope.** Making the fields constant in space before quantization removes transport and all inhomogeneous vacuum fluctuations. A sign of integrated momentum 40 is supplied everywhere. This is a different initial state from the localized launch. No claim about an initially distant receiver or the interacting quantum continuum follows. See [the spatial analysis](Write.md) for a different regime. A quantitative connection to the full field theory would have to control coupling to the other modes.

## 1. The exact Hamiltonian

Write $s=\log t$ for log area. With no spatial gradients the action for the four fields is the geodesic action $`\pi\int G_{AB}\Phi_s^A\Phi_s^B\,ds/2`$. Use the constants and functions of [Lift §1](../Local-Record/Lift.md), in particular

```math
 \begin{gathered}
 M=\pi k,\quad k=K=10^{12},\quad c=\log(100000),\qquad
 l(\chi)=\tfrac15\sin^4(\pi\chi/2)\ {\rm on}\ [0,2]\quad\text{and zero outside},\\
 h(\chi)=U((\chi-c)/0.001)\,U((c+0.014-\chi)/0.002),\\
 H(q)=(1+\tanh q)/2,\quad O=H(q)\sin W,\quad
 a=1+(100/k)h(\chi)O .
 \end{gathered}
```

$U$ rises from 0 to 1 with derivative $630x^4(1-x)^4$ on $[0,1]$, constant elsewhere. Write $p_j=-i\partial_j$ for *total* canonical momenta on $`L^2(d\chi\,dX\,dq\,dW)`$. Use divergence ordering,

```math
 \begin{aligned}
 \mathcal H&=\frac{p_\chi a^{-2}p_\chi}{2M}+F+L(\chi),\\
 F&=\frac{p_X^2+p_q^2+p_W^2}{2\pi},\qquad
 L=\frac{-2l p_Xp_q+l^2p_q^2}{2\pi}.
 \end{aligned} \tag{1}
```

This is the one-cell Hamiltonian of [Write](Write.md) in the original $\chi$ variable, with momenta multiplied by cell length. All derivatives interact through the same kinetic form. The shear replaces $p_X^2$ by $(p_X-lp_q)^2$. Positivity and uniform ellipticity give a nonnegative self-adjoint operator by the closed form on $H^1$, with $H^2$ vectors in its operator domain since the first coefficient derivatives are bounded. The propagator is unitary and conserves total energy. The optional Laplace–Beltrami ordering is covered in §7.

The scalar clock is $\chi$. The time $s$ parametrizes the solution on the area branch. Neither $l$ nor $h$ is a prescribed function of $s$ in (1). A reset will mean the clock has crossed $\chi=c+0.014$ and the local kinetic coefficients have returned. An undisplaced clock, a reset of the state, or an exactly interaction-free wavefunction is not assumed.

## 2. A finite initial state and an output rule

Use a product state at $s=0$ and write $\delta=0.001$, $s_m=c+0.0075$. All momentum and position widths below are standard deviations unless a support is specified.

* Prepare $\chi$ in $e^{iM\chi}\Omega(\chi)$, where $\Omega(y)$ is the normalized $\sin^4(\pi y/\delta)$ on $[-\delta,0]$, zero elsewhere. Its momentum has mean $M$ and standard deviation at most $4\pi/\delta$. Both interactions are off initially.
* Take $p_X$ Gaussian of mean $40\sigma$ and standard deviation $0.1$ with $\sigma=\pm1$. The sign is present only in this factor.
* Prepare $q$ in $e^{i(s_m+J_2)p_q^2/(2\pi)}g$, where $g$ is a real centered Gaussian in position of standard deviation $0.1$ and $J_2=\int l^2 d\chi=7/320$. Thus $`\|p_q g\|=5`$. This initial phase compensates for a known drift up to the read window. It is independent of the sign.
* Prepare $W$ in $e^{i s_m p_W^2/(2\pi)}v$. In momentum representation
$$
 v(p)=[u(p-1)+u(p+1)]/\sqrt2
$$
with $u$ any even smooth normalized function supported on $[-0.05,0.05]$. The two translated packets have the same relative phase. There is no spatially constant wavefunction on an infinite line and no momentum eigenstate in this preparation.

The preparation focuses the receiver and output at a known design time, using only the initial state. It is not derived from a preparation apparatus. There is uncertainty throughout, including the free time interval. The clock has mean energy $`M/2+\|\Omega'\|^2/(2M)`$, approximately $1.57\cdot10^{12}$. The other factors together have mean energy below 259. This cost is paid at $\hbar=1$.

**Decision.** At any chosen $s\ge c+0.015$, measure $p_W$. Answer $\sigma=+1$ inside either band $|p_W-1|\le0.45$ or $|p_W+1|\le0.45$ and $\sigma=-1$ outside both. The conclusion still holds with an additional read error at most 0.39 in the reported momentum. The input, storage field and clock need not be read. For the joint-error statement $\chi$ commutes with $p_W$.

The argument has three steps. First compare with a clock translating at unit speed through finite log area 20. Next control the finite duration of the gate and calculate the interference in $W$. Finally prove that the outgoing wave escapes the interaction region with sufficiently small error for all later times.

## 3. The quantum clock can be compared to transport over a finite time

Set $y=\chi-s$ and take out the phase $\exp[iM(\chi-s/2)]$. Write $p=-i\partial_y$ and $b=a^{-2}$. The transformed generator is
$$
 F+L(y+s)-100\pi h(y+s)O+\mathcal R,\quad
 \mathcal R=\frac{p b p}{2M}
 +\frac12[(b-1)p+p(b-1)]+\frac M2[b-1+2(a-1)].
$$
The constant and the unit translation cancel. In the comparison evolution omit only $\mathcal R$. It is a direct integral over $y$ of unitary matter evolutions, with initial packet $\Omega(y)$ times the initial matter state. Write this state as $\Omega(y)\psi_s(y)$. We estimate $\mathcal R$ on that comparison state, without assuming it is a small operator on all states.

During the first interaction the matter Hamiltonians commute at all times. The extra phase is generated by $`\int_0^s L(y+r)\,dr`$. Its first two derivatives with respect to $y$ are $L(y+s)$ and $L'(y+s)$ on the support of the clock, since $y\le0$. The first derivative of the state has norm below 14 and the second below 500. Indeed $`\|p_X\|\le41`$, $`\|p_X^2\|\le1601`$, $`\|p_q\|=5`$ and $`\|p_q^2\|<44`$ on the two independent incoming factors. For the squared generator use also $`\|p_q^3\|<485,\ \|p_q^4\|<6405`$ from Gaussian moments. Here and below these are vector norms of operators applied to the given states. After crossing the writing interval the total phase is independent of $y$,

```math
 e^{-iA_*},\qquad A_*=\frac{-2 I p_Xp_q+J_2 p_q^2}{2\pi},\qquad I=\int l\,d\chi=3/20 .
```

During reading the potential $-100\pi h(y+s)O$ is bounded. Differentiating the unitary propagator by its integral equation gives

```math
 \|\partial_y\psi_s\|\le100\pi\int |h'|<629,\qquad
 \|\partial_y^2\psi_s\|\le100\pi\int |h''|
             +(100\pi\int |h'|)^2<2.73\cdot10^6 .
```

For the second derivative the ordered double integral occurs twice. The two ramps give $\int |h'|=2$ and $\int |h''|=2(\max U')(1000+500)<7400$. The kinetic operator $F$ has no $y$ dependence. Its evolution preserves the domain of two matter derivatives, also with this bounded potential by the integral equation in $H^2$. Together with the packet derivative bounds $`\|\Omega^{(j)}\|\le(4\pi/\delta)^j`$ for $j=1,2$ by its finite cosine expansion on the support, we obtain

```math
 \|p(\Omega\psi_s)\|<13200,\qquad
 \|p^2(\Omega\psi_s)\|<1.78\cdot10^8 .
```

This holds through $s=20$ including the free intervals. Use $|b-1|\le2.1\cdot10^{-10}$, $|b_y|\le1.01\cdot10^{-6}$ and $M|b-1+2(a-1)|/2<5\cdot10^{-8}$. The residual norm is below $0.000033$ per unit $s$. Integrating the residual against the exact unitary (Duhamel's formula) bounds the state-vector error through $s=20$ by **0.00066**. No readout has projected the clock onto its nominal trajectory.

## 4. Finite pulse and interference

For each fixed $y$ in the support, after writing the free state at $s_m$ would be a product of $v$ for $W$ and the focused pair $X,q$. Conditional on $p_X$, the $q$ position is Gaussian of mean $-I p_X/\pi$ and standard deviation 0.1. This follows by canceling the prepared free and shear phases except for the translation $e^{iI p_Xp_q/\pi}$. At $s=s_m+u$ during the pulse the freely continued marginal of $q$ is Gaussian of mean $`-\sigma\,6/\pi`$ and variance
$$
 v_q(u)=0.01+(0.1 I/\pi)^2+(5u/\pi)^2<0.0102,\qquad |u|\le0.0075 .
$$

Use a second comparison in the free interaction picture based at $s_m$. The exact transported potential there is $-100\pi h(y+s)e^{iuF}O e^{-iuF}$. Replace the conjugated operator for the comparison by $\bar H\sin W$ where
$$
 \bar H=0\ \ (\sigma=+1),\qquad
 \bar H=H(6/\pi)\ \ (\sigma=-1).
$$
These constants are choices for an error estimate only. The actual experiment uses the same operator for both signs. The $W$ state in this comparison is $e^{i\alpha\sin W}v$ at accumulated phase $`\alpha=100\pi\bar H\int_0^s h(y+r)\,dr`$. At the end the phase is $z=\bar H J$ with

```math
 J=100\pi\int h(\chi)\,d\chi=1.25\pi<3.927.
```

The integral uses half of each ramp by symmetry. The outgoing matter state relative to the free frame is independent of $y$.

For the Gaussian $q$ distribution just calculated, uniformly within the pulse,

```math
 \|(H(q)-\bar H)\psi_{qX}(u)\| \le
 \begin{cases}
 e^{-12/\pi+4v_q}<0.0229,&\sigma=+1,\\
 e^{-12/\pi}\sqrt{e^{8v_q}-2e^{2v_q}+1}<0.0046,&\sigma=-1 .
 \end{cases}
```

The first uses $H(q)\le e^{2q}$. For the second use $|(1+x)^{-1}-(1+x_0)^{-1}|\le |x-x_0|$ with $x=e^{-2q},x_0=e^{-12/\pi}$.

Denote $\xi=e^{i\alpha\sin W}v$. The disjoint bands and their equal phases give exactly $`\|\sin W\,\xi\|=1/2`$ and $`\|\cos W\,\xi\|=\sqrt3/2`$ by shifting momentum by one. Therefore $`\|p_W\xi\|\le1.05+|\alpha|\sqrt3/2`$. Integrating the commutator with the free Hamiltonian yields

```math
 \|(e^{iuF}\sin W e^{-iuF}-\sin W)\xi\|\le |u|\Delta,\qquad
 \Delta=(1.05+|\alpha|\sqrt3/2+1/2)/\pi .
```

Indeed the free rotation preserves the momentum norm, and the two derivatives of sine are bounded by one. Thus $\Delta<0.494$ for $\sigma=+1$ and $\Delta<1.58$ for $\sigma=-1$. In particular the norm of the freely rotated sine on $\xi$ is at most 0.504 or 0.512, respectively.

Split the residual of the pulse into the $q$ factor error times the freely rotated sine and $\bar H$ times the sine rotation error. The first part integrates with weight $J$. For the second part,

```math
 100\pi\int |s-s_m| h(y+s)\,ds
 \le100\pi(0.007^2+0.0005^2)<0.01548
```

by enclosing the support in an interval of half-length $0.007$ whose centre is at distance at most 0.0005 from $s_m$. Duhamel's formula in each fibre gives the following upper bounds on state-vector error from this comparison,
$$
 \varepsilon_+=3.927(0.0229)(0.504),\qquad
 \varepsilon_-=3.927(0.0046)(0.512)+0.01548(1.58).
$$
The bounds are uniform in the initial clock coordinate, so also hold in the direct integral. This order of estimation matters. One cannot generally integrate a pointwise-in-time norm over the entire clock packet by replacing it with the norm at the centre of the pulse.

**Why the bands distinguish the sign.** For $\sigma=+1$ the ideal outgoing $W$ distribution is exactly within the two initial bands. For $\sigma=-1$, expand $e^{iz\sin W}$ by multiplying the two exponential series in $e^{iW},e^{-iW}$. Integer momentum shifts have coefficients
$$
 J_n(z)=\sum_{m=0}^\infty\frac{(-1)^m(z/2)^{2m+n}}{m!(m+n)!}\quad(n\ge0),\qquad
 J_{-n}(z)=(-1)^n J_n(z).
$$
For either initial band only shifts 0 and $\pm2$ reach that band from the original pair. Their **amplitudes add**. Both bands together have survival probability
$$
 |J_0(z)+J_2(z)|^2,\qquad
 J_0(z)+J_2(z)=\sum_{m=0}^\infty
 \frac{(-1)^m(z^2/4)^m}{m!(m+1)!}.
$$
At $z=1.25\pi/(1+e^{-12/\pi})$ this sum has magnitude below 0.0024. The [arithmetic check](../../collection/Quantum-Write/uniform.py) uses rational Taylor enclosures with alternating tails. For orientation, $z\simeq3.842705$ and the summed amplitude is about $-0.002302$. The ideal free evolution preserves the bands. All shifts outside these two bands lie at least 0.95 away from the two central momenta. Thus the enlarged decision windows and allowed read error in §2 do not add any new wrong outcomes for the ideal state. Removing coherence between the two incident bands would remove this cancellation. The phase convention of the preparation is part of the device.

For $c+0.015\le s\le20$ the ideal clock has completely crossed the gate. For a projection onto wrong outcomes, the square root of the corresponding probability changes by at most the norm of a state-vector error. The same is true for the square root of the probability of the union with a clock that has not passed the gate. All these comparisons use an unconditional initial state.

## 5. Arbitrarily late times at fixed $k$

Simply integrating the spreading error in §3 to infinite time would fail. Starting at $s=20$ instead let the ideal clock propagate **freely**, along with the ideal matter. We bound the chance of the clock returning to the interaction region, and the total effect of interactions there, by momentum localization of an outgoing packet. This argument does not require a claim of asymptotic completeness for the full Hamiltonian.

At $s=20$ take the ideal product state just obtained. Remove the centre $20$ and the carrier momentum $M$ from the clock. Its envelope is $\Omega$. In its unitary Fourier transform multiply by
$$
 b_0(p/M)=\cos^4(\pi p/M)\quad\text{for }|p|\le M/2,
 \qquad b_0=0\quad\text{elsewhere}.
$$
The state need not be renormalized in this estimate. Since $|1-b_0(p/M)|\le2\pi^2p^2/M^2$, this costs less than $10^{-14}$ in norm. It is an approximation to the outgoing state in the proof, with no physical filtering. Denote the freely evolved truncated clock by $C_r$ at delay $r=s-20\ge0$. Apart from overall phases, $(p_\chi/M)^j C_r$ is the Fourier integral with amplitude
$$
 F_j(p)=(1+p/M)^j b_0(p/M)\widehat\Omega(p),\qquad
 \varphi(p)=p(\chi-20-r)-p^2r/(2M),\quad j=0,1,2 .
$$

For $\chi\le c+0.014<12$ put $\tau=20-\chi+r/2$. Then $|\varphi'|\ge\tau$. Here are explicit constants for four integrations by parts. For $0\le m\le4$,

```math
 \|\partial_p^m\widehat\Omega\|_1
 \le\sqrt{\pi/\delta}\,
  \big(\|y^m\Omega\|_2^2+\delta^2\|(y^m\Omega)'\|_2^2\big)^{1/2}
 \le31\delta^{m-1/2}.
```

Use Cauchy–Schwarz with weight $1+\delta^2p^2$ and the derivative bound of §3. On its support the cutoff polynomial times $(1+p/M)^j$ has derivative of order $m$ bounded by $3(20/M)^m$ by the finite cosine expansion and product rule. Consequently $`\|F_j^{(m)}\|_1\le100\delta^{m-1/2}`$. The cutoff and its first three derivatives vanish at the ends.

For $D f=(f/\varphi')'$ we have $|(1/\varphi')^{(m)}|\le m!(2/M)^m/\tau$. By the product rule,

```math
 \|(D^b F_j)^{(m)}\|_1\le
 (2\delta/\tau)^b 100\delta^{m-1/2},\qquad m+b\le4 .
```

Indeed the extra sum of multipliers at the induction step is bounded by $\sum_{l=0}^{m+1}\binom{m+1}{l}l![2/(M\delta)]^l<2$ with $m+1\le4$. Therefore at all three orders $j$,

```math
 |(p_\chi/M)^j C_r(\chi)|\le
 C_0\,\tau^{-4},\qquad
 C_0=\frac{100}{\sqrt{2\pi\delta}}(2\delta)^4<2.1\cdot10^{-8}.
```

On the entire half-line $\chi\le c+0.014$ the free clock norm is at most $`C_0/(\sqrt7\,8^{7/2})`$ there. The unfiltered free packet adds at most $10^{-14}$.

On the ideal free matter factor the norms of $p_Xp_q$ and $p_q^2$ remain at most 205 and 44, since the ideal final kick acts only on $W$. Thus $L$ applied to that factor has norm below 14. The Hamiltonian difference from free evolution is supported within $0\le\chi\le c+0.014$. With $b=a^{-2}$ the clock part is $[(b-1)p_\chi^2-i b_\chi p_\chi]/(2M)$. The coefficient bounds of §3 and $M=\pi k$ give for the entire difference on the truncated free product a norm at most

```math
 4(400)\, C_0/(8+r/2)^4 .
```

Here the factor 4 bounds the square root of the support length. Its time integral is below $5\cdot10^{-8}$. The exact and free evolutions preserve the norm of the discarded tail. Hence, including both tails, this adds less than $10^{-7}$ to the state error for all later times. It also shows existence of a scattering comparison state by the Cauchy criterion applied to the backwards exact evolution of these freely escaping packets.

Combining the four errors, with slack for the ideal clock tail, gives at **every** $s\ge c+0.015$,

```math
 \begin{aligned}
 \Pr(\text{wrong decision or clock behind}\mid+) &\le (0.00067+\varepsilon_+)^2<0.0022,\\
 \Pr(\text{wrong decision or clock behind}\mid-) &\le (0.00067+\varepsilon_-+0.0024)^2<0.0014 .
 \end{aligned} \tag{2}
```

The event “clock behind” means $\chi\le c+0.014$. Its equality boundary has zero probability. At late times the uniform field position can also be used. In the free reference $\pi W(s)/(s-20)$ converges in distribution to $p_W$ by strong continuity of Weyl translations on the reference state. The bands are continuity sets. The uniform norm error gives the same bounds on the limiting upper error probabilities for this version. It presumes access to absolute $W$ in an established calibration. No free evolution is substituted in (1) in making either prediction.

**A scattering statement.** Write $\mathcal H_0=p_\chi^2/(2M)+F$. The limit

```math
 \mathcal W_+=\mathop{\rm s\!-\!lim}_{r\to\infty}
       e^{ir\mathcal H}e^{-ir\mathcal H_0}
 \quad\text{on }\{p_\chi>0\}
```

exists and is isometric. Indeed for a smooth compactly supported clock momentum packet bounded away from zero in that half-line and a Schwartz matter factor, the same integrations by parts give $O(r^{-4})$ on the compact interaction interval for the clock and its first two derivatives. Here the lower bound on the phase derivative grows linearly with $r$ once $r$ is sufficiently large. Free matter momentum norms are constant. The derivative of the product of unitaries on such a packet is therefore integrable at infinity. Finite sums of these products are dense, and unitarity extends the limit by approximation. The range is closed. Applying the quantitative estimate above to the truncated free reference at 20 bounds the distance of the exact state there from this range by $0.00067+\varepsilon_\pm$. Thus the weight outside the outgoing positive clock channel is below $0.035^2$ for the active input and $0.046^2$ for the inactive input. This does not classify the residual subspace.

## 6. Which resources matter?

**Energy transfer.** In the active case $\sigma=-1$, the ideal norm in the bands centred on $\pm3$ is $|J_2(z)+J_4(z)|>0.65$ by the same series. In this expression the $J_n(z)$ are Bessel functions, distinct from the drift integral $J_2$ in §2. The exact state is within 0.035 of the ideal state in norm. Thus the probability of $|p_W|\ge2.95$ is at least $(0.65-0.035)^2$. The increase over the prepared mean output kinetic energy is at least
$$
 \frac{2.95^2(0.65-0.035)^2-1.05^2}{2\pi}>0.34.
$$
This uses a bounded projection to get a lower bound on an unbounded observable. Small vector error alone would give no upper bound on its mean. In (1) all other terms together must lose at least this energy. The conserved $p_X$ cannot supply a change in bare $p_X^2$. The clock and $q$ can exchange energy during the pulse. A unique split of the energy cost between them is not inferred.

**Does the clock itself pay?** Yes. At every readout time in (2) on the active branch, the mean of $p_\chi b p_\chi/(2M)$ in (1) has fallen by **more than 0.16**. To see this, let $B$ denote the event $\chi\le c+0.014$. Then

```math
 \| (p_X-lp_q)\Psi\|^2\ge\|p_X\Psi\|^2-\|\mathbf1_B p_X\Psi\|^2
 \ge\|p_X\Psi\|^2-(40\cdot0.035+0.1)^2 .
```

Here $`\|\mathbf1_B\Psi\|<0.035`$ by the active vector estimate $0.00067+\varepsilon_-$ including the ideal clock tail in §5. The extra 0.0024 for wrong momentum is irrelevant to $B$. We also used $l=0$ outside $B$ and exact conservation of the input momentum distribution. To bound the remaining two contributions below, take the positive square root $D$ of
$$
 D^2=\min(p_q^2,225)+\min(p_W^2,25).
$$
Its operator norm is below 15.82. In the ideal outgoing state, the $p_q$ marginal is still Gaussian of variance 25. Its clipped second moment exceeds 24.8 since

```math
 \int_{225}^\infty\Pr(p_q^2>u)\,du
 \le \frac{2}{3\sqrt{2\pi}}\int_{225}^\infty e^{-u/50}\,du<0.2 .
```

This uses $\int_x^\infty e^{-r^2/2}dr\le e^{-x^2/2}/x$ for $x\ge3$. The clipped $W$ second moment exceeds 11 by keeping just the bands centred on $\pm n$ for $n=2,3,4,5$. Their paired norms $|J_{n-1}(z)+J_{n+1}(z)|$ exceed $0.416,0.657,0.535,0.297$ respectively. Multiply their squares by $(n-0.05)^2$ and sum. Thus $`\|D\Psi_{\rm ideal}\|>5.98`$, and the total mean energy gain of the three nonclock kinetic terms is greater than
$$
 \frac{(5.98-15.82\cdot0.035)^2-1.5^2-25-1.05^2}{2\pi}>0.16 .
$$
Conservation proves the clock loss. These are changes of mean energies from the initial preparation. No two-time projective energy measurement is assumed.

**One failed preparation.** Keep each incident $W$ band and all initial momentum statistics, but mix the bands equally without coherence. For either incident band the ideal probability of the two initial bands together is now $J_0(z)^2+J_2(z)^2>0.32$ for $\sigma=-1$. In §4 bound both trigonometric norms by one, giving $\Delta<1.745$. The active vector error for either pure component is at most $0.00067+3.927(0.0046)+0.01548(1.745)<0.046$. Thus the same decision rule has active error at least $(0.565-0.046)^2>0.26$. This failure concerns this rule. Other measurements may succeed. For a coherent preparation with relative phase error at most 0.05 radian, an overall rephasing brings the vector within 0.025 of the original. Unitarity and (2) then keep the joint error below 0.0052.

**Area and the clock.** For the homogeneous reconstruction of the conformal factor in [Lift](../Local-Record/Lift.md), using (1) in the constraint gives the log-area rate $\partial_s\sigma_{\rm metric}=\mathcal H/(2\pi K)-1/4$. On the prepared support the shear and pulse vanish, so the first two energy moments are the same for both signs. By conservation, at every time

```math
 \|(\mathcal H-M/2)\Psi\|
 \le 4\pi/\delta+(4\pi/\delta)^2/(2M)
       +(1601+44+1.05^2)/(2\pi)<12840 .
```

The rate therefore has root mean square below $2.1\cdot10^{-9}$. This conditional reconstruction is linear in conserved energy. It controls neither exponentials of the log metric nor a quantization of all gravitational constraints.

## 7. Ordering check and reproducibility

The target Laplace–Beltrami ordering has measure $`\sqrt{k}\,a\,d\chi\,dX\,dq\,dW`$. Multiplication by the square root of that density is unitary to the flat representation used above. In this representation the resulting operator adds to (1) the potential

```math
 V=\frac1{4\pi}\partial_i(G^{ij}\partial_j\log a)
   +\frac1{8\pi}G^{ij}\partial_i\log a\,\partial_j\log a .
```

This follows by expanding the kinetic form with each derivative replaced by $\partial_i-\partial_i\log(a)/2$. The support is inside the read gate, where $l=0$. The first and pure second $q,W$ derivatives of $\log a$ are bounded by $2\cdot10^{-10}$. The first and second $\chi$ derivatives are bounded by $10^{-6}$ and 2 using $|U''|\le5040$. Since $G^{\chi\chi}=b/k$, this gives $|V|<10^{-9}$. The residual in §3 and the coefficient 400 in §5 have enough slack for this term. The mean clock loss bound also has slack for an energy correction of this size. The same conclusions hold with preparations and momentum measurement transformed by the same unitary. There is no assertion about all orderings.

Run `python uniform.py` in this directory with Python 3. The [output](../../collection/Quantum-Write/uniform.txt) checks the elementary numeric inequalities using rational bounds, including a Machin formula for $\pi$, a positive Taylor series for the exponential, and alternating Bessel series. It does not check the analytic argument in a proof assistant. The finite clock and the failed preparation isolate what the pulse can accomplish in this sector. Preparing the phase reference, spatial propagation and stability against the other field modes remain separate questions.
