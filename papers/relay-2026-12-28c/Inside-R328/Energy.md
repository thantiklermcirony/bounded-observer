# How much preparation does a timed record require?

**R328 · Finite quantum model and proof for review**

[Clock and memory code](energy.py) · [Results](energy.txt) · [Eight supporting statements](Energy.lean) · [Axiom report](Energy-log.txt)

A clock must stay dark for five readings, then show a bit correctly at two consecutive readings. The bit arrives from an unknown classical source. The memory starts in thermal equilibrium. How much special preparation does the clock need?

For a certain answer, **at least $\ln 9$ nats** when the two memory values are equally likely and independent of the source in the stationary reference. A single finite Hamiltonian reaches this cost. It also reaches the minimum possible spread of the interaction energy for that timing. Correlating the reference registers can lower the first cost even when their individual distributions stay uniform.

## 1. What is observed

Use one fixed quantum system with a finite-dimensional space, a fixed tick $U$ and the same three projectors each time. The symbols are off $Q=I-P$, on and correct $G$, and on but wrong $P-G$, with $G\le P$. Correct can mean the target memory value is present, or the memory matches a conserved classical input. To record only timing take $G=P$.

The accepted sequence consists of $d=n-1\ge1$ off readings starting at launch, then $L\ge1$ correct readings. Let $q$ be its unconditional probability, $e$ the chance of any on reading during the first $d$ positions and $1-q-e$ the chance of a fully quiet start followed by any other result. A late wrong symbol or an early loss of the record reduces $q$.

For a general noisy run, these are **histories from the same launch** with the indicated projective measurements and Lüders state update. Separate samples of each marginal do not supply the history distribution. The exact construction below also works without intermediate probes. Its clock controls the write internally. The probes check the device. Any extra apparatus that retains a log of every probe has its own preparation and storage requirements.

Compare the launch $\rho$ with a full-support reference $\sigma$ that gives a stationary symbol process. It suffices for the nonselective measurement followed by one tick to preserve $\sigma$. In particular this holds when $\sigma$ commutes with $U,P,G$. Define

```math
 \eta=\mathrm{tr}(\sigma P),\qquad
 c=\frac{\mathrm{tr}(\sigma G)}{\eta},\qquad
 m=d+L/c .
```

Assume $0<\eta<1$ and $c>0$. Zero reference probability for a required outcome excludes success on the same support. The parameter $c$ measures agreement conditional on the flag being on in the reference. It must be determined for the **joint** apparatus.

## 2. Sharp preparation bound

Write $D$ for quantum relative entropy in nats. With no early flags,

```math
 D(\rho\Vert\sigma)\ \ge\ q\ln(d+L/c).
```

For imperfect starts put $u=q/(q+e)$ when $q+e>0$. If $u>1/m$, the robust version is

```math
 D(\rho\Vert\sigma)\ \ge\
 q\ln(mu)+e\ln\!\left(\frac{m(1-u)}{m-1}\right).
```

Use zero when the condition fails, and continuity at zero mass. This gives an experimental exclusion test. Compare a lower confidence bound for this expression with an independently justified upper bound for the preparation. Within its positive region the expression increases with $q$ and $m$ and decreases with $e$, so simultaneous lower bounds on $q$ and upper bounds on $e,c$ suffice. A discrepancy challenges the whole specified apparatus and reference model.

### Proof by counting the occupied times

In the stationary reference let $r$ be the probability of the accepted word and $b$ the probability of a quiet start followed by any other result. Take a tick far enough from either end of a long measured sequence to inspect every word covering it. Two accepted words cannot overlap. For starts $`t<s<t+d+L`$ the tick $\max(s,t+d)$ would have to be both off and correct.

There are $L$ distinct starts that put the selected tick in the correct part of the word, each with probability $r$. There are $d$ that put it in the off part. These last events are also disjoint from a quiet unsuccessful start at the selected tick. At the first off position the word succeeds. At any later off position the first correct symbol arrives before another full quiet interval can fit. Thus

```math
 Lr\le\eta c,\qquad b+dr\le1-\eta,\qquad b+mr\le1.
```

These are statements about observed words. They use stationarity, with no independence or Markov assumption on the sequence. The same history measurement is a channel on either launch. Monotonicity of relative entropy gives the divergence of the three probabilities $(q,1-q-e,e)$ from $(r,b,1-b-r)$ as a lower bound. Group success and early flags together. Their conditional reference success fraction is $r/(1-b)\le1/m$. Discarding the nonnegative divergence of the group weights leaves $(q+e)$ times the binary divergence of $u$ from that fraction. For $u>1/m$ the smallest possible value occurs at $1/m$, giving the formula. With $e=0$ this is $q\ln m$.

### A calibrated duty fraction can strengthen the test

When $e=0$ and $\eta$ is known, the sharp lower bound becomes

```math
 q\ln\frac q{r_*}+(1-q)\ln\frac{1-q}{1-\eta-d r_*},
 \qquad
 r_*=\min\!\left(\frac{q(1-\eta)}d,\frac{\eta c}L\right).
```

Indeed $b\le1-\eta-dr$. Substitute this upper bound into the three-bin divergence. Differentiating in $r$ gives $-q/r+d(1-q)/(1-\eta-dr)$, so the minimum occurs at the indicated point, with endpoints interpreted by limits. A spectator that is always off attains the $q=0$ case. The other cases have the Hamiltonian realization below.

## 3. A finite clock that attains the bound

Use additive bare energy $H_0=H_C+H_R$ for a clock and a memory. Identities on the other factor are implicit. The memory begins in its Gibbs state at inverse temperature $\beta>0$, with levels $\epsilon_v$ and probabilities $p_v$. Write a fixed symbol $x$ and take $\sigma$ to be the product Gibbs state for $H_0$. Then $c=p_x$. An arbitrary input symbol is treated below.

Choose $`r=r_*`$, or without a prescribed duty choose $r=q/m$ and $\eta=Lr/c$. For $q>0$ give the clock these Gibbs weights.

| Clock states | Weight of each |
| --- | --- |
| $d$ off positions | $r$ |
| $L$ on positions for each old symbol $v$ | $r\exp[-\beta(\epsilon_v-\epsilon_x)]$ |
| One unused on position | $\eta-Lr/c$ |
| One quiet spectator | $1-\eta-dr$ |

Omit zero weights. The on rows have total weight $\eta$ since $\sum_v\exp[-\beta(\epsilon_v-\epsilon_x)]=1/p_x$. For a clock weight $w$ take the energy $-\ln(w)/\beta$, with a common shift allowed. Prepare the clock at its first off position with probability $q$, otherwise on the quiet spectator. This is the only deviation from the product reference.

For each old memory value $v$ form a cycle of $h=d+L$ basis states. The first $d$ carry the off positions and memory $v$. The next $L$ carry the on positions labelled by $v$ and memory $x$. The clock stores the old symbol, making the step reversible. The chosen energies give every state in a cycle exactly the same $H_0$. Fix all unused states. The launch divergence is the calibrated expression above, or $q\ln m$ at the free choice of duty.

For a tick of length $\tau$, use the time-independent Hamiltonian $H=H_0+V$. On each cycle use the Fourier matrix $F$ with entries $h^{-1/2}\exp(2\pi i a j/h)$ and set

```math
 V=\frac{\hbar}{\tau}F\,\mathrm{diag}(\theta_j)F^\dagger,\qquad
 \theta_j=\frac{2\pi}{h}\left(j-\frac{h-1}{2}\right),\qquad 0\le j<h .
```

Put $V=0$ off these cycles. Then $[V,H_0]=0$, the evolution conserves additive energy, and the tick translates each cycle by one position up to a phase. No external timed change of the Hamiltonian is required. At tick $h$ the launch distribution returns exactly, with the record gone. An independent receiver retaining a copy beyond the cycle changes the problem.

**Copying an unknown symbol.** Give the memory $B$ equally energetic values and include a conserved classical register $X$ with the same alphabet. Use the above cycles controlled by $X=x$ in a single block-diagonal interaction. The clock energies and launch are independent of $x$. An on reader sees the memory alone, and the agreement test compares it with $X$. Under independent uniform source and memory, $c=1/B$. The sharp certain cost is $\ln(d+LB)$. This copies a classical input. No coherent cloning is assumed.

**An internal reader.** Include a second thermal bit as a receiver. Take the memory symbol $v$ to be the joint pair of old bits and the required outputs to be 00 or 11 according to the unknown input. Both bits start independently uniform. Both show the answer throughout the on interval, including in the unprobed evolution. The controller retains the old pair. Here $c=1/4$, so five off readings and two correct readings cost $\ln 13$ nats for certainty. The 104-dimensional numerical example verifies the full source and two-bit distribution at every tick. This is a joint write to two outputs. It does not model a receiver isolated from the source or establish a minimum signalling time between distant devices.

**Nondegenerate energies.** The construction for unequal memory energies writes a specified target. The clock must compensate the energy difference. For $q=1$ its mean bare energy drops by $\epsilon_x-\sum_v p_v\epsilon_v$ at the write. This is distinct from the initial order cost. If the *joint* additive energy $H_0$ is nondegenerate, and both $P$ and $U$ commute with it, they are diagonal in the same basis. A delayed transition is then impossible. Degenerate joint energies permit coherent motion inside a sector. The driving Hamiltonian $H$ can split those levels.

## 4. Which reference is physical?

For the additive Gibbs reference, $D(\rho\Vert\sigma)/\beta$ equals the excess free energy computed with $H_0$. It measures preparation. Returning the launch does not consume this much work per cycle. An equilibrium launch cannot be exactly off when the flag has nonzero reference weight.

The Gibbs state $\gamma$ of the **driving** Hamiltonian is stationary in the absence of probes. The probes may disturb it. For any launch, with $Z$ the corresponding partition functions,

```math
 D(\rho\Vert\gamma)=D(\rho\Vert\sigma)+\beta\,\mathrm{tr}(\rho V)+\ln(Z_H/Z_{H_0}).
```

This identity follows by subtracting the two logarithms. For our centered interaction the launch expectation of $V$ vanishes. The partition-function ratio is

```math
 1+h r\left(\frac1h\sum_j e^{-\beta\hbar\theta_j/\tau}-1\right).
```

Indeed the active fraction of additive Gibbs weight is $hr$ and all other eigenvalues are unchanged. Thus even for the same apparatus the quoted order depends on the reference. For a general stationary but probe-sensitive reference, one can use its actual three history probabilities in the divergence bound. The simplified occupancy bound requires stationary **monitored** probabilities.

**Correlations and symmetries.** For two equal bits, $d=5,L=2,q=1$, reduce the stationary weight of each wrong on state by a factor of five and renormalize. Those states are fixed by the tick, so this is still a compatible reference. The source and memory each remain uniform. Now $c=5/6$ and the launch costs exactly $\ln(7.4)$ instead of $\ln 9$. This reference is correlated and is no longer the product Gibbs state of the original bare energy. A marginal temperature alone cannot certify the higher bound.

A gauge restriction can be imposed by working on the physical space with invariant projectors and tick. With conserved sectors one can apply the result separately within each populated sector. For block diagonal launches and references the full divergence is the classical divergence of sector weights plus the launch-weighted conditional divergences, by taking logarithms blockwise. A sector that forbids a correct on state cannot contribute to success. The count concerns physical readouts and never requires a dimension factor for inaccessible gauge copies.

## 5. A sharp cost in the energy spread of the clock

For a certain accepted word, any autonomous tick generated by $H$ must satisfy

```math
 \frac{\tau\,\Delta_\rho H}{\hbar}
 \ \ge\ \frac{\pi}{\sqrt3}\sqrt{1-\frac1{h^2}},
 \qquad h=d+L.
```

Here $\Delta_\rho$ denotes standard deviation at launch. With $[V,H_0]=0$ and the observed projectors commuting with $H_0$, the same bound holds for $V$ alone. Removing the commuting bare evolution changes none of the observed probabilities. Our cycle attains the interaction bound, and with degenerate memory and certain launch it attains the total bound as well.

**Proof.** A certain projective outcome leaves the state unchanged. At any separation $k=1,\ldots,h-1$ there are an off and an on position that far apart. For $k\le d$ take $d-k$ and $d$. Otherwise take $0$ and $k$. Their support spaces are orthogonal. Translating both back by the earlier time implies $\mathrm{tr}(\rho U^k)=0$.

Let $z$ be the centered energy in units $\hbar/\tau$, distributed by the launch spectral probabilities. Thus the expectations of $\exp(ikz)$ vanish for $`1\le k<h`$. Consequently any polynomial of degree at most $h-1$ in $y=1-\cos z$ has the same expectation as on the equally weighted phases $\theta_j$ above. Expand it in Fourier modes to see this.

For $0\le y\le2$ put $g(y)=4\arcsin^2(\sqrt{y/2})$. Then $z^2\ge g(1-\cos z)$, with equality on the centered phases. Interpolate $g$ at the $h$ nodes $y_j=1-\cos\theta_j$, matching both value and derivative at double nodes. The only possible single node is zero when $h$ is odd. The interpolating polynomial $A$ has degree at most $h-1$ and lies below $g$. Indeed the Hermite remainder is

```math
 g(y)-A(y)=\frac{g^{(h)}(\xi)}{h!}\prod_j(y-y_j).
```

The paired factors are squares and the unpaired factor, when present, is $y$. The derivative is nonnegative on $[0,2)$ since the power series of $g$ there has nonnegative coefficients, obtained by squaring the odd arcsine series. Use continuity at 2. Taking expectations gives

```math
 \mathbb E z^2\ \ge\ \mathbb E A(y)
 =\frac1h\sum_j\theta_j^2
 =\frac{\pi^2}{3}(1-h^{-2}).
```

This timing cost depends on the number of clock positions $h$. The preparation cost depends on the availability of the right record as well.

For imperfect success with a certainly quiet start, the weaker one-step bound $\tau\Delta_\rho H/\hbar\ge\arcsin\sqrt q$ still holds. The on probability $p$ starts at zero on the last interval and ends at least $q$. The commutator formula and Cauchy–Schwarz give $\hbar|\dot p|\le2\Delta_\rho H\sqrt{p(1-p)}$. Integrate, taking one-sided limits at zero and one. The energy spread is constant under the unperturbed evolution through this interval.

## 6. What can be checked

Run **python -B energy.py** with NumPy. The script diagonalizes the joint Hamiltonian, checks the bare energy commutator, thermal launch, readout probabilities, return and both Gibbs costs. It tests two fixed duty fractions, unequal memory energies, correlated references and noisy launches. It samples the clock polynomial for two to ten ticks and tests 27 monitored unitary models in which probing can disturb the state. These are synthetic checks in units $\tau=\hbar=1$ and $\beta=0.75$.

For five off and two correct readings of a uniform bit, the calculation gives 2.197225 nats against the additive Gibbs state and 2.847365 against the driving Gibbs state. The interaction spread is 1.795196. Requiring the same reliability with a smaller calibrated interaction spread would rule out the stated autonomous timing model.

The [Lean file](Energy.lean) checks the overlap and quiet-window implications for words, the scalar occupancy and conditional inequalities, the entropy inequalities for positive bins and certain success, and the saturation arithmetic. The stationary process argument, quantum information inequality, Hamiltonian construction and clock interpolation remain mathematical arguments for review. No measurement of a physical device is reported.

The earlier delayed Bell test in R327 uses separate launches at each duration. This result concerns an on-board record and a stationary comparison process. With $L=c=1$ the same $q\ln n$ appears under these different hypotheses. The switch and energy examples in R323–R325 distinguish dynamical and equilibrium questions. This calculation specifies a Hamiltonian and an observation schedule for which both prices can be evaluated.
