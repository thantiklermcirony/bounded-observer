# A reference that carries energy

[Guide](Where-the-Reference-Goes.pdf) · [Sealed clocks](Sealed.md) · [Source](MetricBody.md) · [Two shells](TwoShell.md) · [Shell motion](ShellMotion.md) · [Finite switches](Onboard.md) · [Proof checks](ClosedRead.lean) · [Arithmetic](Reference.py) · [Output](Reference.txt)

An observer holds an excited clock. A second observer holds the energy that would have excited theirs. Can they read a phase without silently using a third clock at the end of the experiment?

**[P] A conditional answer.** Put the missing energy in an identical clock with the same redshift and the sign signal cancels. Put it in a reference with a different response and the signal can survive. In a specified quantum model we include two moving layers, two finite references, the original coupled radial field and body, and local operations which convert the phase to two populations. Their product gives a mean score above 0.85 throughout a late read window. There is no timed intervention during the run. A relative launch setting is still required.

**Scope.** The source uses the scalar gravity rival of [MetricBody](MetricBody.md). Its pure conformal response fails the [solar comparison](LightTest.md). The new reference stores energy in a propagating mode which we **assume has zero direct scalar charge**. Its two carrier energies have the same envelope speed. This is motivated by massless radiation in a conformal metric. The material guide, momentum exchange at a switch and a conserved universal stress for the complete construction are not derived. These omissions matter especially if a tensor force also acts.

## 1. A missing term that can erase the whole signal

Use [TwoShell](TwoShell.md) with coupling $a=0.7$, $\beta=10^{-50}$ and common drive $h_0=f_1+f_2$. The two tag energies at either shell are $(1\pm a)/\beta$. Write $\Phi_j$ for the radial quantum field smeared with the normalized $f_j$. A branch with tag sign $Z_j=\pm1$ contributes
$$
 \frac{1+aZ_j}{\beta}+(1+aZ_j)\Phi_j .
$$
Take the two logical branches $(+,-)$ and $(-,+)$ with equal amplitudes. Each has the same total reference energy, but in each laboratory one branch has an extra
$$
 D=2a/\beta=14\cdot10^{49}.
$$
A local energy-conserving read must specify what receives this gap. If one simply traces out an orthogonal record of which branch has the energy, the phase disappears.

Give the local reference energy $K-a Z_j/\beta$ with $K\ge a/\beta$. This makes each laboratory degenerate on the two logical alternatives at the calibrated rate. Let its response to the same local field be a fraction $\chi$ of the tag rate per energy. The total local interaction on this encoded space becomes
$$
 [1+\chi\beta K+(1-\chi)aZ_j]\Phi_j .
$$
The result at $\chi=1$ is independent of both tags for every field history. No read confined to the encoded tags and references can recover the sign from this interaction. This assumes fixed locations and matching smearings. More generally, if the full interaction is through total local energies fixed on an encoded subspace, and all gates preserve that subspace and act independently of the source, the field and code factorize there for initially independent preparations.

For fixed branches, an instantaneous read at $T=5/4$ and the coupled Gaussian state of TwoShell, put $b=a(1-\chi)$. After calibration of the common phase, the off-diagonal matrix element of the logical pair is

```math
 \tfrac12\exp(-2b^2 V+2 i z b\mu),\qquad
 0.80<\mu<0.94,\qquad V=\mathrm{Var}\,Y_{\rm obs}.
```

Here $z$ is the source sign. This follows by taking the Gaussian characteristic function of the integrated relative field. Its commutator is central, so the phase from the common drive is independent of $z$ even though the common drive acts back on the body. Half the trace norm of the logical density matrix difference is $e^{-2b^2 V}|\sin(2b\mu)|$. A measurement of the sine quadrature attains it. If $|\chi-1|\le0.01$, every read confined to the logical pair has absolute mean sign score at most $0.01316$ for equal priors. A field measurement elsewhere is outside this bound.

**Timing improves the variance estimate.** Let $\omega=\sqrt{\mathcal A}$ denote the coupled radial frequency operator in [TwoShell](TwoShell.md), and $dM$ its spectral measure on $F=(f_1-f_2,0,0)$. Integrating each mode gives
$$
 V=\int\frac{2\sin^2(\omega T/2)}{\omega^3}dM
 \le T\langle F,\mathcal A^{-1}F\rangle
 <\tfrac54\frac{389}{9900}<0.05 .
$$
Use $\sin^2 x\le |x|$. For a charge-free carrier $\chi=0$, the ideal score exceeds $0.90(1-0.049)=0.8559$. The factor $0.90$ follows from the sine bound in TwoShell. The next sections replace instantaneous operations and fixed shells for this case only.

## 2. Store the gap in two finite bands

Work separately at each shell. Set $N=10^{26}$ and $B=2N$. Use a reference with two positive energy bands
$$
 B+n,\quad B+D+n,\qquad -N\le n\le N,\quad n\ \text{integer}.
$$
The lower band accompanies a high tag and the upper band a low tag. At rest both combinations have energy $B+n+(1+a)/\beta$. Write $|+,n\rangle$ and $|-,n\rangle$ for these joint states. The carrier label and tag change **together**. One reference has $2(2N+1)$ available states. Gaps between bands cost energy even though they do not enter the bandwidth needed for timing.

Use the tensor product of the two local encoded spaces, initially the equal superposition of $|+,-\rangle$ and $|-,+\rangle$ times the two envelope packets in the encoded basis. The physical tags alone have no relative coherence after dropping the carriers. We require coherent joint access in each laboratory. Prepare the source independently of the registers and choose its sign without revealing it to them.

Identify $|n\rangle$ with the normalized plane wave of momentum $n$ on a circle of circumference $2\pi$. Write $p=-i\partial_q$ and $P_N$ for the band projector on the **envelope**. This spectral definition implements finite reference matrices. It does not require a literal cavity. Put $w=10^{-14}$ and take

```math
 g(q)=\frac{1+\cos(\pi q/w)}{2w}\,1_{|q|\le w},\qquad
 \psi(q)=\frac{2}{\sqrt{3w}}\cos^2(\pi q/(2w))\,1_{|q|\le w},
```

extended periodically. $\int g=1$ and $`\|\psi\|=1`$. Both pointers start in normalized projections of $\psi(q+T)$. Each preloaded switch has time-independent interaction
$$
 V_j=P_N g(q_j)P_N G_j .
$$
Choose $G_j$ of norm $\pi/4$ generating a rotation that takes the desired equatorial Pauli read to the population read $Z_j$. For an equatorial Pauli matrix $O_j$, take $G_j=i\pi Z_j O_j/4$, for which $e^{iG_j}Z_j e^{-iG_j}=O_j$. Use the two azimuths so that $O_1 O_2$ measures the calibrated sine quadrature on the opposite-tag subspace. They can incorporate a fixed phase from a separate unloaded run. No phase chosen after seeing $z$ is used.

Use the Hamiltonian of the body, field and four diagonal shell sectors in [ShellMotion](ShellMotion.md), plus the two carrier energies and $V_1+V_2$. The large sector constants cancel against the stored gaps up to one common constant. The free envelopes have Hamiltonian $p_1+p_2$. The switches can change envelope energy, with their own terms included in the total conserved Hamiltonian. The positive carrier floor is much larger than the switch norm. The bounded finite matrices preserve self-adjointness and a lower bound.

## 3. Compare with the fixed receiver, including its field reaction

There are three estimates. All are for vector norm and hold at every final time from $T+2w$ to $1.5$.

1. **Motion.** Apply [ShellMotion, sections 2–4](ShellMotion.md) with its two radial packets of rms width $10^{-22}$, retaining all four sectors, the carrier energies and bounded switch matrices. Relative to the fixed shells the state error is less than $5\cdot10^{-5}$. Mixing the two tags in separate laboratories populates the other two sectors during the write. Dropping them would give a different experiment.
2. **Finite spectrum.** In the fixed model replace the references temporarily by unrestricted chiral envelopes with momenta $p_j$ on the circles, and use full packets. This auxiliary problem is solved by following $q_j(t)=q_j(0)+t$. Along each characteristic the field and tag system has a fixed self-adjoint generator plus the bounded time-dependent switches $g(q_j(t))G_j$. The unbounded field terms do not depend on the initial pointer coordinates. Thus the two derivatives with respect to either coordinate obey precisely the insertion estimates of [Onboard, section 4](Onboard.md). In particular the second derivative of the state has norm at most $51/w^2$ for each coordinate. For the product band projector $P$ the tail is at most $b_N=102/(Nw)^2$. Projection commutes with the whole unswitched evolution. The normalization, forced evolution and final tail therefore cost at most $(2+3/w)b_N<10^{-6}$ for these circles. This step uses a two-sided spectrum only for estimating the positive finite model.
3. **Width of the write.** In the unrestricted model the two pulses are supported in $I=[T-2w,T+2w]$ on every occupied characteristic. No repetition occurs. Replace them by instantaneous rotations at $T$. The next paragraph bounds this error even though the field is unbounded.

In the fixed model subtract only the unprobed coherent displacement. For the resulting state $\Xi_t$ the source gradient and the square root of the mean fluctuation energy are bounded by $2\cdot10^8$ and 5 respectively, by [ShellMotion, section 3](ShellMotion.md). These bounds also hold if the two field drives are turned off over $I$, or a tag-only rotation occurs at an instant. The fluctuation bound uses only the norm of the driving coefficients, and the rotation commutes with the fluctuation energy. After removal of the common gap the fixed drive is $\sum_j (1+a Z_j)\Phi_j$. In the displaced picture its norm on the evolved state is below
$$
 2(1.7)\big(2\cdot10^8+5\sqrt2+1\big)<10^9
$$
by (3)–(5) of ShellMotion. The classical contribution also follows directly by radial integration over $r\ge0.96$.

In both the smooth and instantaneous comparison evolutions omit the whole tag-field drive just during $I$. Each omission costs at most $4w\cdot10^9$ by unitary variation of constants. The two omitted-drive evolutions agree at the end of $I$ because the tag generators commute with one another and with the remaining free generator and the pulses each have integral one. Thus the width error is at most $8\cdot10^{-5}$. One can first carry this comparison out with spectral cutoffs on the field smears and coherent displacement, then use convergence in the form norms of ShellMotion. Nothing in the estimate compares two unbounded field operators in operator norm.

After the instantaneous rotation the populations commute with the remaining dynamics on each characteristic. Hence a common late read of the product $Z_1 Z_2$ has the nominal probability throughout the window in that comparison. The summed vector error for the actual finite model changes its binary mean by less than $0.001$. The calibrated sign score therefore exceeds $0.85$.

## 4. A proposed test and a physical obstruction

For 256 independent trials, fair hidden signs and an additional absolute mean bias at most 0.03 in each hypothesis, classify a result of **183 or more matches** as the strong signal. Against zero sign correlation the two errors are each at most
$$
 \exp(-256\cdot0.395^2/2)<2.2\cdot10^{-9}.
$$
This is the bounded-sign calculation of [TwoShell](TwoShell.md) with score threshold $17/40$. The required trials, launch control, initial entanglement and phase calibration are hypothetical. These probabilities apply to the specified large signal. They do not test every scalar fraction allowed by the measured radio delay.

The switch acts locally in the two designated laboratories. Each laboratory is itself a collective layer with a coherent exchange operator for the entire energy gap. This is not a proof of spatial locality inside it. A realization must account for momentum. A free photon depositing energy $D$ in a resting tag would also transfer momentum of magnitude $D$. At the scale of the two masses the recoil is not a small perturbation. For example a tag with low mass $m=0.3/\beta$ that absorbs one photon and ends at mass $m+D$ requires incident energy $D+D^2/(2m)$ by the mass-shell equation. Opposed momenta can remove the net kick. Making them meet at the right time, carrying the reaction and keeping coherence are further requirements.

One can embed **the free bands** in a pair of counterpropagating massless modes. On a ring of circumference $4\pi$ use momenta $\pm(B+n+D j)/2$ with $j=0,1$ the carrier label. Every basis state then has the required positive energy and zero total momentum. The coordinate conjugate to $n$ is half the relative position, and the free speed in this coordinate is one. The same band matrices can be pulled back to this pair subspace. This removes a kinematic obstruction without making the switch a local absorption event. In fact a state with exactly zero total momentum is translation invariant and has no localized collision centre. A physical handler for the centre coordinate and a conserving interaction density are still missing.

There is a further restriction on **storing** the reference. In a closed, stationary, compact apparatus, conservation gives $`\int T^{ij}\,d^3x=0`$ by integrating $\partial_k(x_i T^{kj})$. The spatial stresses that keep radiation confined must be counted. Its complete scalar trace integrates to minus the full energy. Thus replacing a battery by radiation in a small sealed stationary cavity does not justify setting $\chi=0$ for the whole reference. The finite clock, the carrier gap and the small shell displacement do not resolve [the sealed-cell obstruction](Sealed.md). Either the complete histories differ over a larger region, the read leaves a relevant endpoint difference, or some other premise of that bound must fail.

[Reference.py](Reference.py) checks the margins, the degenerate exchange and the sensitivity to the reference rate. [ClosedRead.lean](ClosedRead.lean) checks the algebra and decision inequalities. The field comparison and the finite spectral approximation are written arguments. No measurement outcomes are used.
