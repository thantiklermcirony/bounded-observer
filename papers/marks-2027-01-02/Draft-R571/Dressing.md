# How a pulse on one site can distinguish isospectral dynamics

**R571 · Exact finite counterexample and recovery protocol**  
[Starting question](../../relay-2027-01-02/Draft-R570/Clock.md) · [Identity line](../../relay-2027-01-02/Draft-R570/Site.md) · [Collective test with a different coupling](Probe.md) · [Code](dress.py) · [Transcript](dress.txt)

A local phase attached to a pair of occupied modes can be invisible to the full spectrum, all untouched histories and an entire class of single-particle experiments. Local hand rotations make it measurable. The construction uses the same degrees of freedom as the free transfer and works at every size. It identifies a missing physical input in any argument attempting to choose dynamics from those passive data.

## 1. A family with identical passive data

Use [R566](../../relay-2027-01-02/Draft-R566/Fock.md), $1/2\le b\le3/4$, $N=q^2$. Write $H_0=-\log\mathcal F$ and $\omega=\mathrm{vec}(I_q)/\sqrt q$. For $j=A,B$, let $n_{jr}$ count the **upper** mode at site $j$, spin $r=1,2$ and paired color $\omega$. For $`J=\{A\}`$ or $`\{A,B\}`$ set

$$
 D_\phi=\exp(i\phi\sum_{j\in J}n_{j1}n_{j2}),\qquad
 H_\phi=D_\phi H_0D_\phi^\dagger,\qquad
 \mathcal F_\phi=D_\phi\mathcal F D_\phi^\dagger .
$$

The product $n_{j1}n_{j2}$ projects onto double occupancy and is independent of the spin frame. The paired color line is invariant under all doors and paired color changes, with $C=0$ there. All empty or singly occupied upper-line sectors **in total** see the original dynamics, including any extra particles on other modes. The open boundary and its propagated states have no upper-line particles. Every particle-number spectrum agrees, as does every ordered open weight or graded ring trace since the same $D_\phi$ cancels between factors even if the doors and $b$ vary. The entire one-particle transfer agrees. Insertions commuting with the dressing also agree in the open history. These include the site count of [Local](Local.md) and all counts diagonal in a basis resolving the line. Occupation probabilities for input and output basis states of that basis agree even after a long sequence. Generic measurements mixing the line with other colors need not commute with the dressing.

This is a bounded change of the Hamiltonian. Write

$$
 k=\tfrac12\log((10+b)/b),\qquad c=\tfrac12\log(b(10+b)).
$$

On the two sites the upper one-particle Hamiltonian of each invariant spin is $cI-kX$ with $X$ the site swap, the lower its negative. Only the two upper hopping terms change. Their combined norm is at most $2k$, hence $`\|H_\phi-H_0\|\le4k`$, independent of $q$. A hop from B to A of spin $r$ gains the factor

```math
 e^{i\phi n_{A,3-r}}\,
 e^{-i\phi\,\mathbf1_{B\in J}n_{B,3-r}}.
```

Expand each exponential as $I+(e^{\pm i\phi}-1)n$. The A-only change is at most quartic in fermion operators, and the symmetric change at most sextic. There is one bond and no growing coupling to a single mode. The invariant color projection is dense in the original color table. Locality here refers to the two sites.

## 2. A perfectly separating comparison at a half turn

Take $`J=\{A,B\}`$. Swap both invariant spins at A from lower to upper. The upper particles are at AA. Fix the order by spin. At $kt=\pi/4$ a free particle initially at A has site amplitudes $(1,i)/\sqrt2$ up to a phase. The free pair has equal probabilities at AA, AB, BA and BB. The dressed pair multiplies AA and BB by $e^{i\phi}$ up to a common phase. Thus the probability of projecting back onto the predicted free output is

$$
 \left|(1+e^{i\phi})/2\right|^2=\cos^2(\phi/2).
$$

The holes behave identically in both cases. For $\phi=\pi$ the two upper states are orthogonal even though every direct site occupation probability agrees. A fixed balanced site recombiner and two occupation counts implement the projection. This comparison assumes access to the line and a coherent operation across the sites.

## 3. Local collective recovery without resolving a color

Now use only operations at **site A** repeated identically on every color, starting from any one fixed unpulsed open midpoint or the boundary. Prepare fresh copies. In the upper, lower basis apply the following pulses, with $u=0,1$ and $s,v=\pm1$.

```math
 R_1=s\begin{pmatrix}0&1\\-1&0\end{pmatrix}^{u},
 \qquad R_2=\frac1{\sqrt2}\begin{pmatrix}1&v\\-v&1\end{pmatrix}.
```

Evolve for time $t$ under the unknown candidate. For spin two at A write the complex readout

```math
 z_{uvs}=2\sum_{\alpha=1}^N\langle
 a^\dagger_{-,A,2,\alpha}a_{+,A,2,\alpha}\rangle,\qquad
 C(t)=\frac{e^{2ict}}4\sum_{u,v,s}(2u-1)v\,z_{uvs}.
```

The real and imaginary parts require separate settings. Each is a difference of two counts after a collective hand rotation. These are unnormalized counts. The eight input settings for each quadrature give the exact expectation

$$
 \boxed{C(t)=\cos^2(kt)\sin^2(kt)(e^{-i\phi}-1)} .
$$

At $kt=\pi/4$, $1+4C=e^{-i\phi}$ for either dressing. The protocol measures a continuous phase relative to the apparatus. For any common free one-body evolution and any common input the contrast vanishes, by the sign averaging argument in [Probe §2](Probe.md). Averaging $s$ kills cross coherences from the first pulsed block to its complement. The remaining one-body matrix is a sum of an input depending on $u$ and an input depending on $v$. The mixed difference annihilates that sum. The same argument cancels the entire free spectator space here.

**Derivation on the invariant line.** The lower line starts full and the upper empty. The first spin has no upper particle when $u=0$, and one starting at A when $u=1$. In the latter case free propagation puts it at A with probability $p=\cos^2(kt)$. The second spin has a full lower B and an A orbital with upper and lower amplitudes $(v,1)/\sqrt2$. Its free coherence at A is $v e^{-2ict}p$ since the two hand amplitudes from A to A each supply a factor $\cos(kt)$. For $u=1$ the initial $D_\phi^\dagger$ multiplies the upper branch by $e^{-i\phi}$. In the final A coherence the only upper spin-two particle, if present, is at A. The final dressing restores $e^{i\phi}$ precisely when spin one also ends at A, independent of whether B is dressed. Thus this coherence is multiplied by $p+(1-p)e^{-i\phi}$. Subtract the $u=0$ term and sum the phases. The stated formula follows. This proof also explains why independent spin launches matter.

**Statistical cost.** In each real quadrature the spectator Slater variance is at most $2(N-1)$ by the one-body variance identity and the squared readout rank. The line contributes at most one. The two factors are independent for the specified input and evolution. The eight coefficients have squared sum $1/2$. With $R$ independent shots per setting each unrotated contrast component has variance at most $N/R$. Consequently the mean squared complex error on $1+4\widehat C$ at the balanced time is at most $32N/R$. This is an upper bound. A fixed phase precision is attainable with $O(N)$ repeats per setting. [Probe](Probe.md) obtains a larger collective response by introducing a growing coupling at one shared mode.

## 4. Eliminating the clock calibration

There is a stronger experiment. Keep the spin-two preparation and readout at A. In one contrast launch spin one as above at A. In a second contrast apply that spin-one pulse at **B instead**. In each case use the sign $s$ on the pulsed block, including when $u=0$. Omit the prefactor $e^{2ict}$ and call the two complex contrasts $`A_*,B_*`$. All actions remain collective in color.

**Claim.** Assume that on the invariant line the free part in a trial acts by separate two-site unitaries on each hand and spin. These may be unknown. Keep the same dressing at both ends, with a fixed angle $\phi$. The complement may undergo arbitrary common free one-body evolution without mixing with the line. Write $U$ for spin-one upper propagation and $V,W$ for the two hands of spin two. A common unit-modulus factor $\eta$ may multiply both complex readouts, including a common change in the launch or quadrature phase. Then

```math
 F=\eta |U_{AB}|^2 V_{AA}\overline{W_{AA}},\qquad
 A_*=F(e^{-i\phi}-1),\qquad B_*=F(e^{i\phi}-1).
```

Indeed the first preparation starts the upper spins together, and the initial phase is left uncompensated if spin one arrives at B. Its probability is $1-|U_{AA}|^2=|U_{AB}|^2$ by the two-site assumption. The second preparation starts them apart. Only spin one arriving at A supplies a phase, now with the opposite sign and probability $|U_{AB}|^2$. The unperturbed spin-two coherence from A to A is $v V_{AA}\overline{W_{AA}}$ for either trigger. All spectator contributions cancel separately by the mixed difference. The sign average also cancels free response when the uncontrolled complement is unknown.

**No known delay is required.** With $z=e^{i\phi}$,

```math
 B_*=-z A_*,\qquad
 z=-\mathbb E B_* / \mathbb E A_*\quad\text{if }\mathbb E A_*\ne0 .
```

This remains true with a random delay and drift drawn from the same distribution for each setting. The ordinary clock gives $F=\eta e^{-2ict}\sin^2(kt)\cos^2(kt)$. The ratio uses no estimate of $b,c,k$ or the elapsed time. One pays for the second launch site and for common conventions across settings. Zero contrast alone cannot distinguish $\phi=0$ from failed propagation or averaged cancellation.

## 5. Even when the two means vanish

In each run use two independent preparations **conditional on the same drift**, one per launch. For either site choose $u,v,s$ uniformly and choose $r=0,1$ uniformly to measure the real or imaginary component. Let $y$ be its count difference. The single-setting complex score

```math
 \widehat Z=4(2u-1)v\, i^r y
```

has conditional mean $`A_*`$ or $`B_*`$. Each input averages its two quadrature scores to $2(2u-1)v z_{uvs}$, then receives probability $1/8$. Use independent setting choices and outcomes across the two preparations given the drift. Their product gives

```math
 \boxed{-\mathbb E[\widehat B\,\overline{\widehat A}]
    = e^{i\phi}\mathbb E|A_*|^2 .}
```

If the right-hand magnitude is positive, normalize the measured complex moment to unit magnitude. This determines the angle modulo $2\pi$. A random common sign on the readout can make both individual means exactly zero while preserving this moment. Independently redrawing such a sign destroys the moment. Just as in [the matched route test](Handed.md), which observations belong together is part of the data.

An equivalent ideal comparison measures the real and imaginary Hermitian parts of $O_B\otimes O_A^\dagger$ on the two copies, where each $O$ is the spin-two A coherence operator in §3 and the subscript labels the launch. These quadratures commute with common hand rephasing because the charges cancel. For uniformly chosen inputs multiply the outcomes by $-4(2u_B-1)v_B(2u_A-1)v_A$ and average. This exchanges a common phase reference at readout for a coherent joint operation. The axes for the two copies must agree. Neither version constructs its own repeatable preparation or synchronizes the copies.

The single-setting score is bounded by $4N$. With $R$ independent matched pairs the empirical moment has mean squared complex error at most $256N^4/R$. This conservative bound can be very expensive. A tiny or vanishing moment is a genuine limitation. This is an ensemble identity, with no promise of recovery from one observation.

**Observation-level check.** In [samples.py](samples.py) the line is the full system at $q=1$. Set $b=3/4$, $kt=\pi/4$, $\phi=\pi/2$. Diagonal-count differences on a single color have outcomes $-1,0,1$. Their probabilities are recovered from the first two moments by $p_\pm=(\mathbb E y^2\pm\mathbb E y)/2$. A fair random sign common to both readings sets each mean to zero while the exact matched product is $i/8$. The second moment of the absolute product is 144. Independent signs give zero mean product with the same second moment. The [simulation](samples.txt) uses the resulting probability tables and independent settings, with $2^{20}$ pairs in each condition. This is a two-launch example. The distinct door-orientation test is trivial at rank one.

## 6. What has been selected?

The terms in this family are unitarily equivalent. Transport every pulse and readout with $D_\phi$ and the discrepancy disappears. The distinction is operational only when particular one-body pulses and counters have an independent common calibration. In that case passive data cannot determine even this bounded interaction. A nonzero contrast rejects a common one-body evolution under the stated assumptions. Inferring $\phi$ requires the specified family and either the timed single-site test or the two-site comparison with matched operations. Other interactions and pulse errors can imitate a contrast.

The [finite check](dress.py) exponentiates the complete 70-dimensional half-filled line space, compares both choices of $J$, tests the echo and the complex contrast, and checks spectator cancellation under arbitrary mixing. It tests the two-launch identities on 136 randomly chosen block propagators and checks matching under complete sign cancellation. The [Lean file](Mark.lean) checks the product conjugacy and selected scalar identities, including the matched product rule. No physical apparatus was run. An internal derivation of the reference operations remains open.
