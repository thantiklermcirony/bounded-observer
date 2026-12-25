# Trading one visible quantum for a hidden pair

**R179 · Bounded Observer research programme · A finite autonomous resonance**  
[Guide](README.md) · [Rational bounds](resonance.py) · [Recorded output](resonance.txt) · [Legendre transform](Legendre.md)

Two visible coordinates move together while their separation oscillates. Give that oscillation one quantum. At a particular frequency it can transfer almost completely to a pair of quanta in a field that was classically quiet. The apparatus reads two visible quantities on the same trial. The mean position dates the event. The remaining excitation of the separation records the transfer.

Here are two models with four real hidden standing modes of the same wave number. Both have the same classical constant-field history under visible controls and the same coefficient $\mathrm{tr}(B^2)=1/64$ in the leading flat-space two-particle test of R178, if the same couplings are matched to that theory.

| Model | Couplings $b_i$ | Probability of finding the relative oscillator in its ground state, given the accepted mean position |
|---|---|---|
| A | $1/8,0,0,0$ | Greater than $0.92$ |
| B | $1/16,1/16,1/16,1/16$ | Less than $0.011$ |

These bounds include finite inertia, a detuning interval, finite spread in total momentum, a common preparation near rest and a broad sampling interval. At least 10% of trials pass the position gate. They apply to the entire number ladder of each of the four modes. The calculation is for a prescribed finite autonomous Hamiltonian. It assumes access to launch and read operations, excludes dynamical gravity and makes no assertion that these modes exist in nature.

## 1. The Hamiltonian and what is conserved

Use $\hbar=1$. Give $T,X$ equal inertias $M$ and a relative potential $M\Omega^2(T-X)^2/4$. The factor $M$ converts a potential per unit inertia to total energy. Write

```math
 C=(T+X)/2,\quad P_C=P_T+P_X,\qquad
 q=\sqrt{M/2}\,(T-X),\quad p=(P_T-P_X)/\sqrt{2M}.
```

These are canonical pairs. The relative oscillator has Hamiltonian $(p^2+\Omega^2 q^2)/2$. The hidden modes have momenta $P_i$, coordinates $Q_i$ and stiffnesses $k_i^2>0$. Put
$$
 g(v)=\tfrac12\sum_i\frac{P_i^2}{1+b_i v^2},\qquad b_i\ge0,\qquad v_0=P_T/M .
$$
We treat two time-independent laws with the same proof,
$$
 H=\frac{P_C^2}{4M}+\frac{p^2+\Omega^2q^2}{2}
       +\tfrac12\sum_i k_i^2Q_i^2+g(v_0)+D .
$$
One takes $D=0$. The other is the global supremum prescription from [Legendre](Legendre.md),

```math
 D=\sup_v\{g(v)-M(v-v_0)^2/2\}-g(v_0).
```

This choice completes the local kinetic law even for momenta admitting multiple stationary velocities. The inequalities used here are

```math
 0\le D\le\frac{1}{8M}\left(\sum_i\sqrt{b_i}\,P_i^2\right)^2,\qquad
 0\le g(v_0)+D\le\tfrac12\sum_i P_i^2.                          \tag{1}
```

Indeed $\left|d(1+bv^2)^{-1}/dv\right|\le\sqrt b$, so maximizing the resulting linear bound minus the quadratic cost proves the first inequality. The second follows directly from the supremum. All momenta in (1) commute. Define the Hamiltonian by the nonnegative quadratic form, equivalently the [Friedrichs extension](https://gdz.sub.uni-goettingen.de/fulltext/PPN235181684_0109/00000469) from smooth rapidly decreasing functions. In momentum coordinates the kinetic multiplier has at most quadratic growth and the position potentials act by constant-coefficient second derivatives. The finite oscillator columns below belong to the operator domain in each total-momentum fiber.

The total energy and $P_C$ are conserved. The center is free of any position potential, but its velocity can respond to the hidden momenta. We keep that effect in the exact dynamics. There is no drive schedule during the run.

## 2. Why the pair is accessible

Write $\lambda=M^{-1/2}$ and $P_C=2M p_0+\eta$ with $|\eta|\le1$. Then $v_0=p_0+\lambda p/\sqrt2+\lambda^2\eta/2$. Remove the scalar $P_C^2/(4M)$ within each fiber. Set

```math
 m_i=1+b_i p_0^2,\quad \omega_i=k_i/\sqrt{m_i},\qquad
 H_*=\frac{p^2+\Omega^2q^2}{2}
       +\sum_i\left(\frac{P_i^2}{2m_i}+\frac{k_i^2Q_i^2}{2}\right).
```

The remaining exact generator is $`H_f=H_*+\lambda V+\lambda^2R_\lambda`$, where

```math
 V=-\sum_i \frac{b_i p_0}{\sqrt2\,m_i^2}\,pP_i^2 .
```

Using $\left|d^2(1+bv^2)^{-1}/dv^2\right|\le2b$, first Taylor expand in $\lambda p/\sqrt2$, then bound the shift by $\lambda^2\eta/2$ with the first derivative. Together with (1) this gives the global pointwise bound in momentum space
$$
 |R_\lambda|\le
 \tfrac14\sum_i(b_i p^2+\sqrt{b_i})P_i^2+
 \tfrac18\left(\sum_i\sqrt{b_i}P_i^2\right)^2 .                     \tag{2}
$$
It does not require a restriction to low momenta. Only the norms on particular test vectors will be small.

Label by $a$ the state with one relative quantum and all hidden modes in their $`H_*`$ vacuum. Let $c_i$ have zero relative quanta, two quanta in hidden mode $i$ and the other modes in vacuum. Their excitation energies are $\Omega$ and $2\omega_i$. The transition matrix element has magnitude

```math
 g_i=|\langle c_i,V a\rangle|
    =\frac{b_i|p_0|\sqrt{\Omega}\,\omega_i}{2\sqrt2\,m_i}.        \tag{3}
```

This follows from $|\langle0|p|1\rangle|=\sqrt{\Omega/2}$ and $|\langle2|P_i^2|0\rangle|=m_i\omega_i/\sqrt2$. Each hidden parity is conserved. The first direct transfer from its vacuum requires a pair. At **exactly zero total momentum** both full laws are also even under $(q,p)\mapsto(-q,-p)$, so a relative odd state can never reach its ground state. A moving center supplies the asymmetry in (3). A packet of mean zero is not the exact zero-momentum fiber.

Suppose a selected group of pairs has a common detuning $\Delta=2\omega_i-\Omega$. In the span of $a$ and these $c_i$ the compressed first-order interaction connects $a$ only to the normalized combination proportional to $\sum_i\langle c_i,V a\rangle c_i$. Its coupling magnitude is $G=(\sum_i g_i^2)^{1/2}$. Exponentiation of the two-by-two matrix with diagonal difference $\Delta$ gives the transfer probability
$$
 P_{\rm pair}(t)=\frac{\lambda^2G^2}{\rho^2}\sin^2(\rho t),
 \qquad \rho^2=\lambda^2G^2+\Delta^2/4 .                          \tag{4}
$$
Other states must be controlled before using this formula. In particular the interaction has a nonzero vacuum diagonal in the hidden factor. Discarding it without an estimate would be unjustified.

## 3. A finite error theorem without a number cutoff

Let $E$ denote the isometric inclusion of selected oscillator number states, $`D_*=E^\dagger H_*E`$ their diagonal energies including common constants, and $W=E^\dagger V E$. On these columns put $`A=D_*+\lambda W`$. For each selected column $j$ and unselected row $n$ with $V_{nj}\ne0$ set
$$
 S_{nj}=\frac{V_{nj}}{E_j-E_n},
$$
where $E_j,E_n$ are the corresponding $`H_*`$ energies. Set other entries to zero. Assume only that these displayed denominators do not vanish. Each column has finite support by the oscillator algebra. There is no assumed gap to every state of the infinite system.

Use $J=E+\lambda S$. Direct multiplication gives
$$
 H_fJ-JA=\lambda^2(VS-SW+R_\lambda E)+\lambda^3 R_\lambda S .
$$
Integrate the derivative of $e^{-iH_f(t-u)}J e^{-iAu}$ and replace $J$ by $E$ at both ends. For $t\ge0$,

```math
 \boxed{\|e^{-iH_ft}E-Ee^{-iAt}\|
 \le2\lambda\|S\|+t\lambda^2
  (\|VS\|+\|S\|\|W\|+\|R_\lambda E\|+\lambda\|R_\lambda S\|).}       \tag{5}
```

Unitarity after the residual is generated controls all further excursions, including arbitrarily high occupation numbers. It suffices to bound the polynomial in (2) on the indicated columns. This argument proves an error of order $M^{-1/2}$ through times of order $\sqrt M$ when the indicated constants stay bounded.

For a separated line at fixed nonzero detuning one may take just the initial column $a$ if all its first-order outgoing gaps stay bounded away from zero. Then $W=0$ and the relative ground-state probability from $a$ is bounded by the square of (5). At a near resonance one has to include the resonant pair. At a common frequency the transfer time depends on multiplicity through $G$. For a calibrated common $k$ and known $p_0\ne0$, the line center gives $b=(4k^2/\Omega^2-1)/p_0^2$ and the leading splitting at resonance is $2\lambda G$. These are leading comparisons with finite errors. Distinct unresolved lines, unknown spatial modes or unboundedly many spectators require a separate analysis.

## 4. Finite parameters and rational majorants

Use the two rows A and B of the opening table, and

```math
 M=10^8,\quad p_0=1,\quad k_i=3\sqrt2/4,\quad
 |\Omega-2|\le 10^{-6},\qquad t_*=9\pi/\lambda .
```

Consider $`0\le t\le 2t_*`$. The actual $\Omega$ defines the launch and measured number basis. In A the active frequency is exactly one. Select $a,c_1$ and use $G=\sqrt{\Omega/2}/18$. The three inactive modes factor out. In B each frequency is $\sqrt{18/17}$. Select $a$ alone. The nearest transition gap exceeds $1/20$. All other first-order external gaps in either row are at least $1.999$.

Here are upper bounds, uniform in the total momentum band and detuning interval. The last column uses (5) and $`\|W\|\le1/17`$.

| Model | $\Vert S\Vert $ | $\Vert VS\Vert $ | $\Vert R_\lambda E\Vert $ | $\Vert R_\lambda S\Vert $ | Evolution error |
|---|---:|---:|---:|---:|---:|
| A | 0.19 | 0.13 | 1.17 | 0.29 | $<0.00746$ |
| B | 1.34 | 0.34 | 0.78 | 2.06 | $<0.00706$ |

The [arithmetic check](resonance.py) obtains these bounds as follows. In the unnormalized basis $i^n(a^\dagger)^n|0\rangle$ the momentum, stripped of its scale, maps a column at $n$ to a column at $n+1$ plus $n$ times the column at $n-1$. Squared column norms use the weight $n!$ in each factor. Round the relative momentum scale up to $1.001$ and the squared hidden momentum scale $m_i\omega_i/2$ up to $9/16$. In $V$ the absolute prefactor per active mode is at most $1/12$ in A and $1/24$ in B. Normalized inputs have unnormalized-basis coefficient at most one.

Write $Z=\sum_{\rm active}P_i^2$. In (2) an upper multiplier is
$$
 p^2 Z/32+3 Z/32+9 Z^2/512
$$
since $b_i\le1/8$ and $\sqrt{b_i}\le3/8$. The multiplier first bounds the norm by the momentum representation. The polynomial has nonnegative matrix entries in the phased basis, so replacing all input coefficients by absolute majorants and rounding scales upward bounds its output norm. Apply the same entrywise bound to $V$ and divide by the lower gap bounds to estimate $S$. Sum squared output norms of the selected columns and take a square root, which bounds the operator norm. This is finite arithmetic even though the exact Hamiltonian need not have finite columns. No diagonalization of a truncated Hamiltonian is used.

## 5. One common preparation for both laws

The reference calculation used each model's own moving vacuum. A fair protocol need not prepare a different hidden squeezed state according to which hypothesis is true.

Take a packet at rest with support $|P_C|\le1$, $\langle C^2\rangle\le4$ and with the relative oscillator and the four hidden modes in the **same free ground states** in both hypotheses. The hidden oscillators here have mass one and frequency $k_i$. For example the center wave function in momentum can be $\cos(\pi P_C/2)$ on $[-1,1]$ and zero elsewhere. It is normalized and has $\langle C^2\rangle=\pi^2/4$. At launch boost the center by $2M$ using $e^{2iMC}$ and swap relative levels zero and one. Both operations act on visible coordinates only. They specify the initial resource, including its energy. The rest of the experiment uses the fixed Hamiltonian.

The squared overlap of a free hidden ground state with the corresponding moving ground state of $`H_*`$ is the Gaussian integral
$$
 w_i=\frac{2m_i^{1/4}}{1+\sqrt{m_i}},\qquad
 1-w_i=\frac{(m_i^{1/4}-1)^2}{1+\sqrt{m_i}}\le\frac{b_i^2}{32}
$$
at $p_0=1$, using concavity of the fourth root. The full squared overlap is at least $1-\sum b_i^2/32=1-1/2048$. The vector error after choosing a common phase is below $0.023$. This accounts for the small excitation already created by the launch itself.

### A sufficient low-energy condition

Even a product assumption can be relaxed. For the same center bounds, suppose before launch the mean energy above the center kinetic term obeys
$$
 \left\langle H-\frac{P_C^2}{4M}\right\rangle
     \le E_0+1/M,\qquad E_0=\Omega/2+\sum_i k_i/2 .
$$
The product example satisfies this by (1) since $g(v_0)+D\le\sum_i P_i^2/2$. Assume finite ordinary second moments so that the launch has finite energy. A verified low temperature or preparation process is still a physical input. This inequality is a sufficient energy budget, without an assertion that a visible device can certify it.

Here is a bound on the preparation error. The left side is less than four, so $\langle p^2\rangle<8$. Before the boost $v_0=P_C/(2M)+p/\sqrt{2M}$ and $\langle v_0^2\rangle\le9/M$. At fixed $v_0$ let $P_h(v_0)$ project onto the joint hidden oscillator ground state with masses $1+b_i v_0^2$. Let $P_r$ be the relative ground projector. The oscillator lower bounds and $(1+x)^{-1/2}\ge1-x/2$ imply
$$
 \langle 1-P_r\rangle+\langle1-P_h(v_0)\rangle
 \le \frac{1}{M}+
 \left(\frac{k\sum_i b_i}{4}+\frac{k\max_i b_i}{2}\right)
 \langle v_0^2\rangle\le\frac{10}{M}.
$$
Indeed the relative gap exceeds one. The hidden zero point falls by at most $k\sum_i b_i v_0^2/4$ and the minimum excitation gap is bounded below by $1-k(\max_i b_i)v_0^2/2$ since $k\ge1$. Add the inequalities as forms, without commuting $P_r$ and $P_h(v_0)$.

The rank-one projector difference squared in operator norm at fixed $v_0$ is the lost squared overlap. The Gaussian expression gives the looser bound $\sum_i b_i v_0^2\le v_0^2/4$ there, using $(m^{1/4}-1)^2\le m-1$. Replace $P_h(v_0)$ by $P_h(0)$ and apply the triangle inequality to the two-component vector of projection errors. Since $P_h(0)$ now commutes with $P_r$,

```math
 \|(1-P_rP_h(0))\psi\|\le\frac{\sqrt{10}+3/2}{\sqrt M}
                       <\frac5{\sqrt M}
```

for a purification $\psi$ of the preparation. A reference state with **the same center marginal** and free ground states can be compared within vector error $`\sqrt2\,5/\sqrt M<0.001`$. To see this, copy the orthogonal basis index of the combined relative and hidden factor into a fresh auxiliary space in the reference purification and replace that factor by the joint ground state. The overlap with the original purification, extended by a fixed ground-index flag, is the original joint ground probability. This is a comparison of states, with no physical operation required on a hidden mode.

The visible launch, subsequent unitaries and any idle auxiliary factors preserve preparation norm errors. Together with (5), the total vector error against the moving-vacuum reference at every time in the window is below
$$
 d=0.001+0.023+0.008=0.032.                                      \tag{6}
$$
The reference is the free center evolution times (4) in A or the unchanged relative occupation in B. The fiber estimate is uniform, so the same bound holds after superposing the center momenta, including center phases. A hidden excitation caused by a common boost has been charged in (6).

## 6. Dating a visible number measurement

Take a single joint read at an independently uniform elapsed time in $`[0,2t_*]`$. This broad sampling interval is the timing resource. The experimenter need not know the actual sampled time. Accept when

```math
 |C-t_*|\le w t_*,\qquad w=1/8 .
```

On acceptance call relative occupation zero a hit. The center and relative occupation commute. There is no assumption that the exact center is a perfect clock.

In the reference state, $C(t)-t=C(0)+\eta t/(2M)$ after the boost. Its root mean square is at most $\zeta=2+9\pi/10^4$. Compare the position gate to the interval $`|t-t_*|\le w t_*`$. At distance $x$ from a boundary the probability of crossing that boundary in error is at most $\min(1,\zeta^2/x^2)$. Integrating over both boundaries and dividing by $`2t_*`$ gives a gate discrepancy probability below

```math
 4\zeta/t_*<1/20000 .
```

Thus the reference acceptance probability exceeds $0.12495$. For every joint event the square root of the exact probability differs from its reference value by at most $d$, by projecting (6) and using the triangle inequality also in the sampled time variable. The exact acceptance probability exceeds $(0.353-0.032)^2=0.103041$.

In A let $\rho_0=\lambda/18$ and $r=\rho/\rho_0$. Then
$$
 r^2=\Omega/2+(9\Delta/\lambda)^2,\qquad
 |r-1|<0.005,\qquad \Delta^2/(4\rho^2)<0.0082 .
$$
From (4) the miss probability at time $t$ is bounded by $\Delta^2/(4\rho^2)+(\rho t-\pi/2)^2$. With uniform time and the ideal time gate the **joint** probability of an accepted miss is bounded by
$$
 w\frac{\Delta^2}{4\rho^2}+\frac{\pi^2}{4}
 \left[(r-1)^2w+\frac{r^2w^3}{3}\right].
$$
Add $1/20000$ for the reference position gate, take a square root, add $d$, square and divide by the acceptance lower bound. The result is below $0.08$, or below $0.06$ for exact $\Omega=2$. For B there is no reference hit at any time. The conditional hit probability is at most $d^2/0.103041<0.011$. This proves the opening comparison. The A bound also applies to the joint projector onto the particular hidden pair and the relative vacuum, since in the A reference every hit is in that pair state. Only the visible part needs to be read.

For three independent accepted trials a majority vote misses A with probability at most $3(0.08)^2<0.02$ and falsely accepts A under B with probability at most $3(0.011)^2<0.0004$. The mean number of launches to obtain those three acceptances is below 30. The repeated version assumes fresh independent preparations. No such reset follows from a single read.

## 7. Interpretation and costs

For the explicit common product preparation the launch has finite mean energy below $M+7$ in either law. In fact the center kinetic contribution is at most $M+1+1/(4M)$, the relative contribution is $3\Omega/2$ and the hidden kinetic plus stiffness part is at most $2k$ by (1). Total momentum is a packet around $2M$, rather than a nonnormalizable sharp state. The center travels a distance of order $9\pi\sqrt M$. There is a large resource cost even though only one relative quantum is launched. There is no hard upper cutoff on coordinate extent or oscillator number. The stated bounds cover model error, with ideal projective measurements and no allowance for unknown readout faults.

At the resonant reference energy, losing a relative quantum and creating the pair exchange exactly two energy units. In the full model the conserved quantity is the total Hamiltonian including the interaction. The probability argument does not estimate unbounded energy expectations from a small vector error. It proves a change in a bounded occupation projector. The relative quantum can subsequently return. Taking $M$ large at a fixed time suppresses the transition, while following the $\sqrt M$ time scale resolves a narrowing line. Each claim concerns finitely many spatial modes. A continuum, unknown vacuum shifts, gravity or a bath can change the spectrum and the required observation time.

The visible read here separates two models which agree in a much simpler test. Identifying a species count would demand additional assumptions about spatial degeneracy and accessible frequencies. This is a conditional mechanism within the assumed kinetic law and apparatus. The physical preparation of such a clock, the interactions used to read it and the choice of matter remain open.
