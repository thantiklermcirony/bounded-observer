# A receiver that runs on its own clocks

**R73 · Daniel John Murray · Bounded Observer programme**  
[Overview](../README.md) · [Earlier two-station experiment](../../R72/Limit/Two.md) · [Calculation](check.py) · [Results](results.txt) · [Lean](Clock.lean) · [Compiler](Lean-log.txt)

A pulse crosses a station, then reaches a second station eight edges away. The first station must sense it at the right time and send a copy of its reading. The second station must measure the same pulse, wait for the copy and compare the readings. Who decides when to do each operation?

**Here one fixed Hamiltonian does the entire job.** The program resides in local couplings. The field part of that Hamiltonian varies with the candidate law. The measuring program and the decoding table are the same in all four cases. Every site has a physical clock with finitely many energy levels. After preparation the interactions follow from the prepared clock states. The last comparison sets a local completion flag. For a read anywhere in the specified output interval, the probability of a failed joint report is below $4\times10^{-16}$ under the model assumptions.

There is a cost. The three implementations below give the same ideal record. They have very different energies when coupled to the [averaged gravity model](../../R72/Cone/Gravity.md).

| Implementation | Qubits per clock | Relative mismatch allowed in each gate area | Upper bound on failure probability |
|---|---:|---:|---:|
| Original positive gate actions | 586 | $2^{-562}$ | $3.57\times10^{-16}$ |
| Gate actions reduced modulo $2\pi$ | 68 | $2^{-46}$ | $3.40\times10^{-16}$ |
| Two involutions with a neutral helper | 72 | $2^{-46}$ | $3.32\times10^{-16}$ |

These are sufficient resources for one construction. Qubit counts describe the clock Hilbert spaces only. The field oscillators, blank memory, large local matrices, site calibration and initial preparation are additional inputs. The second and third choices change the physical dynamics **during** an interaction.

## 1. The experiment and its calibration

Keep the [R72 two-station family](../../R72/Limit/README.md) on 64 sites, the same input packets, clipped field actions, four possible internal curvatures, split parameter $0\le\kappa\le5$, speed $5.94\le v\le6.06$ and launch amplitude $0.7\le\alpha\le1.3$. The first nonzero turn is at site 16. The sensors at 8 and 0 measure the leading turns at ticks 8 and 16. Their ratio separates the four curvature intervals even when each turn has absolute error up to $2\times10^{-8}$. The apparatus stores both bins, makes a copy of each, delivers the earlier copy to site zero, resets the sensing words and writes two copies of the label. Unmatched ratios and a vanishing denominator are invalid.

Measure elapsed log area by $\tau$. As in R72, let $1\le z\le 1+2^{-136}$ be fixed or use a mixture over the conserved momentum. Here the **same** $z$ multiplies the clock and all actions. Use $x=z\tau$ for the analysis. A pulse with unit area in clock coordinates then gives unit area for the gate in those same coordinates. This implements the **$z=1$ member of the R72 circuit** throughout the allowed band. It changes the interpretation of the original schedule. It does not reproduce an independently prescribed gate factor $z$ while also multiplying the speed of the clock by $z$.

The actions $K_g$ are the [original positive generators](../../R72/Cone/Quantum.md) with the [two-station split](../../R72/Limit/Two.md). Field actions are $M\min(a,1)$ with $M=2^{520}$. The two angular meters use $N=2^{26}$ words each and period 16384 in millionths. The remaining local gates have positive generators bounded by $2\pi$. The [complementary charges](../../R72/Read/README.md) are co-located with each sensor. Extend its actions by zero outside the fixed charge sector. The clocks are neutral, and only neutral words cross links. Every operation preserves the total of each rotor species, including during a partial gate.

Use either $Q_g=K_g$ throughout or

$$
Q_g=K_g-2\pi\lfloor K_g/(2\pi)\rfloor
$$

by bounded spectral calculus. The second generator is positive, local to the same sites and has norm at most $2\pi$. Both have the same exponential after one complete pulse. For a link, both are diagonal in the positions. For a meter, the reduced action need not be smooth. No Taylor expansion of that new action is used.

## 2. Put the program in the apparatus

The first two versions use the following schedule. Section 4 modifies it to use one extra neutral helper qubit per site.

Give each site $i$ a $D$-level clock with basis $n=0,\ldots,D-1$, number operator $N_i$ and free Hamiltonian $2\pi N_i$. Represent its basis by $e^{2\pi i n y}$ on the unit circle, with $P_D$ the orthogonal projection onto those modes. Let $d$ be the shortest circular distance and define

```math
w=1/2048,\qquad f_c(y)=w^{-1}(1-d(y,c)/w)_+,\qquad
F_c=P_D f_c P_D .
```

Here $f_c$ acts by multiplication. This area-one tent gives a finite positive matrix with entries

```math
(F_c)_{mn}=e^{-2\pi i(m-n)c}
\left[\frac{\sin(\pi(m-n)w)}{\pi(m-n)w}\right]^2
```

with diagonal one. Each gate has one controlling site $i(g)$, a fixed center $c_g$ and a relative area error $e_g$. A link from $i$ to $i+1$ uses clock $i$. Each delivery SWAP uses the sender's clock. The remaining gates use their own site's clock. Put $a=1/8192$. Allow independent static rates $|r_i-1|\le a$ and offsets $|\delta_i|\le a$. The autonomous program is

$$
H=\sum_{i=0}^{63} r_i\left[2\pi N_i+
\sum_{g:\ i(g)=i}(1+e_g) F_{c_g}^{(i)}\otimes Q_g\right].
$$

The physical matter term generates $e^{-i\tau z H}$. This bounded positive operator uses on-site and nearest-neighbour terms only. The factors $r_i$ mean that local activity is calibrated to the local clock. The $e_g$ test residual mismatch. We assume that fixed calibration and a prepared initial phase band. No station needs the actual clock offsets, speed of the wave, launch amplitude, split parameter or shared momentum to decode.

### The 78 layers

Set $t_n=1/64+\log(1+n/64)$ for $0\le n\le16$. The initial $1/64$ allows time for preparation. These numbers are parameters of constant matrices. The Hamiltonian never receives $t_n$ as an input during the run.

| Operation | Centers $c_g$ | Number of actions |
|---|---|---:|
| Prepare both meters | $1/128$ | 2 |
| Sense at 8 then 0 | $t_8,t_{16}$ | 2 |
| All links | $t_n+1/512$ | 1088 |
| First radial, angular, second radial drifts for $n<16$ | $t_n+j/512$, $j=2,3,4$ | 3072 |
| Write the two local results | $t_{16}+2/512$ | 2 |
| Move the first copy from $8-j$ to $7-j$ for $0\le j<8$ | $t_{16}+(3+j)/512$ | 8 |
| Compare, duplicate label, set flag | $t_{16}+11/512$ | 1 |

For a comparison calculation, let the clocks translate freely and replace each $F_{c_g}$ by $f_{c_g}(\delta_i+r_i x)$. For $0\le x\le7/8$ the argument differs from $x$ by at most $1/4096$. Hence the comparison pulse is confined to $|x-c_g|\le3/4096$. Adjacent layer centers are separated by at least $1/512$ because $t_{n+1}-t_n\ge1/80$ and the last drift is only $4/512$ past $t_n$, so even the extreme offsets leave a gap of at least $1/2048$. No periodic image enters. The [script](check.py) verifies the gaps, gate count and message route. All pulses finish by $x=0.260986$.

Within a layer the actions commute. Link operators on touching edges commute because both are functions of common position variables. Each full coefficient integrates to $1+e_g$ because $`r_i\,dx=d(\delta_i+r_i x)`$. At zero mismatch the comparison calculation therefore gives exactly the intended circuit. The eight successive SWAPs move the already copied word eight links. There is no direct interaction between stations 8 and 0.

## 3. Bound the error without making the clocks passive

Start each clock in

$$
|\chi_\delta\rangle=\sqrt{\frac2{D+1}}
\sum_{n=0}^{D-1}\sin\left(\frac{\pi(n+1)}{D+1}\right)
e^{-2\pi i n\delta}|n\rangle .
$$

The coefficients are normalized by summing the cosine series for $\sin^2$. Free evolution at rate $r$ translates this packet to $\chi_{\delta+rx}$. For $\theta=\pi/(D+1)$ the real amplitudes at offset zero obey $a_{n-1}+a_{n+1}=2\cos(\theta)a_n$ with zero values just outside the range. Multiplying by $a_n$ and summing gives nearest-neighbour overlap $\cos\theta$. Consequently

```math
16\int d(y,\delta)^2|\chi_\delta(y)|^2\,dy
\le \int |e^{2\pi i(y-\delta)}-1|^2|\chi_\delta(y)|^2\,dy
=2-2\cos\theta\le\theta^2 .
```

The first inequality uses $2\sin(\pi d)\ge4d$ on $[0,1/2]$. Projection is contractive and the tent has Lipschitz constant $w^{-2}$, so

```math
\|(F_c-f_c(\delta))\chi_\delta\|
\le \frac{\pi}{4(D+1)w^2}.
```

This controls a joint state error. Let $\Psi_{\rm ref}(x)$ be the freely translated product of all clocks times the data evolution with the scalar pulses, still including the $e_g$. Pull it back by the **actual** unitary, forming $e^{ixH}\Psi_{\rm ref}(x)$. Differentiation cancels the free clock terms. Every residual is a matrix minus its scalar comparison on one free clock, tensored with a bounded data generator. Unitarity, the preceding inequality and the triangle inequality give, with $`B=\sum_g\|Q_g\|`$ and $e=\max_g|e_g|$,

```math
\|e^{-ixH}\Psi(0)-\Psi_{\rm ref}(x)\|
\le x(1+a)(1+e)B\,\frac{\pi}{4(D+1)w^2}
\le E_c,\qquad 0\le x\le7/8 ,
```

where $E_c$ uses $x=1$ on the right. The true clocks may become entangled and disturbed. The estimate uses free clock localization only on the comparison side. It holds uniformly for arbitrary normalized data, including an untouched reference system. It requires an initially separate product of the prepared clocks.

Changing the scalar pulse areas back to their ideal values costs at most $E_b=eB$ in norm. This follows by telescoping the gates and using $|e^{-iu}-e^{-iv}|\le|u-v|$ in their spectra, also for partly traversed pulses. In the original model take

$$
B\le4160M+8G+13\cdot 2\pi,\qquad
G=\pi 10^6 (N-1)/16384 .
$$

In the reduced model take $B\le4175\cdot2\pi$. The [interval bounds](results.txt) give $E_c<5\times10^{-10}$ and $E_b<10^{-9}$ in both rows.

### What reaches the receiver

For the fully traversed ideal pulses, the [two-station analysis](../../R72/Limit/Two.md) bounds the bad-component norm by

```math
E_0=2T(16384,0.02)+4160\cdot2M10^{20}\sqrt{60}\,\sigma^3
+4G\sigma+13\cdot2\pi\,2^{-136}<1.8\times10^{-8},
\qquad \sigma=10^{15}/\sqrt M .
```

Here $T$ is the [Fourier tail amplitude](../../R72/Cone/Quantum.md). This includes the earlier station's disturbance of the later measurement. Retaining the old control term is conservative at calibrated $z=1$. Appending the completion bit to the reversible comparison adds no imperfect external measurement to the protocol.

For any one read at $\tau\in[5/16,13/16]$, all allowed $z$ put $x$ inside $[9/32,7/8]$. The bad component includes a missing flag, wrong or invalid label, failed copy, delivery or reset. Contractivity of its projector gives

$$
P_{\rm fail}\le(E_0+E_c+E_b)^2<4\times10^{-16}.
$$

This holds after averaging over the conserved momentum. It uses neither statistical independence of the readings nor a projection on either meter before delivery.

### The apparatus says when it has finished

Choose an involution $W$ that retains both inputs, adds the encoded answer into two blank registers by bitwise XOR and flips a separate ready bit. Include an invalid label. Use $Q=\pi(I-W)/2$ for this last gate. If only a fraction $A$ of its ideal pulse has elapsed then

$$
e^{-iAQ}=e^{-i\pi A/2}
[\cos(\pi A/2)I+i\sin(\pi A/2)W].
$$

The ready branch has probability $\sin^2(\pi A/2)$ and already contains the complete comparison. Before that pulse the ideal flag is always blank. Thus at any one time $0\le x\le7/8$ the probability of **ready and wrong** is below $4\times10^{-16}$. This includes early false triggers and the finite-clock errors. If readiness has probability at least one half, the conditional failure probability is below $8\times10^{-16}$. The same statement holds for a mixture of read times in this range with the same total readiness condition. No exact outside choice of a tick is needed. This is a single read guarantee. A continuous invasive monitoring procedure would need a new analysis.

## 4. Tests the construction can fail

**The flag places a lower bound on clock size.** Require the actual ready probability to track the partly elapsed ideal comparison to within $10^{-8}$ at its center. This is an additional timing specification, satisfied here since $2(E_c+E_b)<10^{-8}$. Fix all rates to one, $z=1$ and all other inputs. Change only the initial offset of clock zero between $\pm a$. At the same comparison center the two elapsed areas are $9/32$ and $23/32$, from integrating the tent. The ideal readiness gap is $\sin(7\pi/32)>0.63439$.

Any fixed unitary followed by a binary test distinguishes the two inputs by at most their trace distance. For a pure clock with spectrum $0,\ldots,D-1$ in cycles, this distance is at most $2\pi(D-1)a$. To see this, center the spectrum at $(D-1)/2$ by removing a common phase. The norm difference across a shift of $2a$ is at most $2a\cdot2\pi(D-1)/2$, and pure-state trace distance is bounded by that norm. All other inputs are identical. Hence

$$
2\pi(D-1)a\ \ge\ \sin(7\pi/32)-2\cdot10^{-8},\qquad D\ge829 .
$$

This excludes a nine-qubit equally spaced translating clock for that timing test. It gives no such lower bound for the final label alone or for clocks with a different bandwidth.

**Exact silence before arrival is lost.** At fixed $z$ the generator is bounded, so every bounded readout probability is real analytic in elapsed time by the norm-convergent exponential series. If it vanished on an open interval it would vanish at all times. The ready flag cannot be exactly dark before the final pulse. Likewise a signal-dependent probability difference that becomes nonzero cannot have a perfectly sharp onset. The spatial interactions are local. The strict layer cone belongs to the comparison circuit. For two data preparations with identical ideal early probabilities and the same prepared clocks, the actual probability difference is at most $4(E_c+E_b)$ on the covered interval by the norm estimate. We make no claim of permanent storage beyond the first pass of the clocks.

**Calibration of the large actions matters.** An original clipped radial gate has generator $M\min(c p^2,1)$ for some $c>0$. Put half the probability in the clipped momentum band and half in a disjoint packet arbitrarily near zero. A relative area error $\pi/M$ reverses the phase on the high band and leaves the low band arbitrarily close to unchanged relative to the target gate. The two output states can approach orthogonality. This rules out a uniform guarantee for much looser calibration on arbitrary states. These packets differ from the selected signal family, so it does not establish the necessary tolerance for that family.

**Order matters.** A small independent test in [the script](check.py) exponentiates a static Hamiltonian for two finite clocks and two data qubits initially $|00\rangle$. Clock A directs a flip on the first qubit. Clock B directs a nearest-neighbour SWAP. Both use the same tent matrices with $w=1/8$, centers $1/4,5/8$ and a read at $7/8$. At 32 levels each, $|01\rangle$ has probability about 0.99594. Reversing the programmed order gives about 0.000023. These are floating-point checks on a small system. The full bound uses the analytic argument and interval arithmetic.

### Continuity rules out cheap uniform action reduction

The 68-qubit construction pays another price. Consider its radial gate in the momentum representation. Write $K(p)=M\min(c p^2,1)$ with $c>0$. Suppose a continuous real scalar generator $R(p)$ produces a full gate with uniform error strictly less than two,

$$
\sup_p |e^{-iR(p)}-e^{-iK(p)}|<2 .
$$

Then $R-K$ never reaches an odd multiple of $\pi$. Continuity on the connected momentum line confines the difference to one interval of length $2\pi$. Comparing $p=0$ with $p=1/\sqrt c$ yields

$$
R(1/\sqrt c)-R(0)>M-2\pi .
$$

For exact equality of the gates the difference $R-K$ is constant, so the required swing is exactly $M$. This obstruction concerns a single continuous scalar action on the same momentum line. It does not cover more elaborate implementations with auxiliary systems.

The reduced generator crosses this obstruction by jumping. At the first interior wrap, $K(p)=2\pi$, the partial multiplier $e^{-iA Q(p)}$ has unequal one-sided limits for $`0<A<1`$. Acting on a Gaussian nonzero there, this isolated partial gate produces a jump in the momentum wave function. Its weak derivative contains a point mass and is outside $L^2$. Therefore the second moment of the conjugate radius is infinite for that example. The jump disappears at a complete pulse. This example concerns a partial scalar pulse, with no inference about the moments of the full autonomous state. The small error estimate controls probabilities of bounded tests. Unbounded moments require separate estimates. The cheap version should be used as a circuit model with that restriction.

### One extra bit removes the scalar discontinuity

There is a third implementation. Give each controlling site one neutral helper qubit initialized to zero. For every gate except the final comparison set $U=e^{-iK_g}$ and use two Hermitian involutions on the helper and data, in the order $X$ then $W_U$,

```math
X=\begin{pmatrix}0&I\\I&0\end{pmatrix},
\qquad W_U=\begin{pmatrix}0&U\\ U^\dagger&0\end{pmatrix},
\qquad W_U X=\begin{pmatrix}U&0\\0&U^\dagger\end{pmatrix}.
```

Each involution $J$ is realized by the positive action $\pi(I-J)/2$ of norm at most $\pi$. The product applies $U$ and returns the helper to zero even for entangled data. The two operations preserve the original charges and stay on the same sites. Adjacent link operations still commute in a sublayer, since the shared position variables are diagonal and the helpers are different. A delivery operation can temporarily act on both sides of a link. Its completed result is still exactly one nearest-neighbour SWAP.

For a continuous radial phase these matrix entries vary continuously with momentum. At any partial area the unitary is a linear combination of $I$ and the corresponding involution. There is no jump at a phase wrap. The matrix follows the full oscillatory phase of the original gate, so small action norm still demands fine structure in the coupling. In particular this construction does not independently derive $U$ or implement it using simple laboratory forces.

For this variant halve $w$ and $a$, split the centers into $c_g-1/2048$ and $c_g+1/2048$, and leave the final comparison at its original center with its original involution. There are 155 layers, 8349 actions and $B\le8349\pi$. The gap check and norm comparison apply to this enlarged data space with the new $w,a$. Include unsuccessful helper resets among the failures. With $D=2^{72}$ and $e=2^{-46}$ the joint risk is below $3.32\times10^{-16}$. The [calculation](results.txt) checks the timing, costs and errors. The readiness test with the halved offset still gives the same ideal gap. Its dimension inequality now uses half the prior phase displacement.

## 5. Why the matter record does not settle the gravity source

Use the [R72 averaged constraint](../../R72/Cone/Gravity.md) with $`\mathcal V=64M\,4096^2`$, $p_\sigma=-\mathcal V\lambda$, $z=1/\lambda$. Retain any independent homogeneous clock term as $H_T=p_T^2/(2\mathcal V)$ or omit it. The reduced generator is $\lambda\mathcal V/4+z(H+H_T)$. None of the program coefficients depends on $p_\sigma$. The entire program energy is conserved because $H$ is constant. Differentiating the propagator in momentum gives on smooth interior packets

$$
\Delta\sigma=-\tau/4+\tau z^2(H+H_T)/\mathcal V .
$$

Initially every scalar comparison pulse vanishes. The norm argument bounds the expectation of all initial interactions together between zero and $E_c$. Symmetry of the packet gives $\langle N_i\rangle=(D-1)/2$. Therefore

$$
64(1-a)\pi(D-1)\le\langle H\rangle
\le64(1+a)\pi(D-1)+E_c .
$$

With the displayed clock choices the original implementation has $\langle H\rangle/\mathcal V$ between $1.38\times10^{13}$ and $1.39\times10^{13}$. The reduced one is below $1.62\times10^{-143}$. Most of this difference is the chosen clock energy. These costs belong to the displayed constructions. They do not imply a universal lower energy bound of that size. Neither implementation retains the old time-dependent source simply by reproducing the ordered gates.

There is an exact ambiguity even at fixed clock size. Add $C I$ with $C>0$ to $H$, keeping the rest of the constraint fixed. At each $z$ every matter record is unchanged because the additional factor is a common phase. The shift of the conjugate geometry changes by $\tau z^2C/\mathcal V$. A matter-only record diagonal in the shared momentum cannot select that energy offset. A geometry-sensitive observation or a separate law fixing the source would be needed.

### Energy spread survives a change of zero

One can also bound the initial standard deviation, which no constant offset can remove. Put $j=n+1$. In the band $`D/8<j\le D/4`$ and its reflection $j\mapsto D+1-j$, each level has probability at least $1/[8(D+1)]$. Indeed $\sin(\pi j/(D+1))\ge2j/(D+1)\ge1/4$ on the first band. The two bands together contain $D/4$ levels. Their total probability is at least $1/64$, all at distance at least $D/4$ from the mean. Thus

$$
D/32\le\mathrm{sd}(N_i)\le(D-1)/2 .
$$

The freely translating clock terms have independent initial number statistics. Their variances add. The standard deviation of the interaction on that same initial state is bounded by its state norm $E_c$. Applying the triangle inequality and its reverse to the centered operators on the initial vector gives

$$
\pi(1-a)D/2-E_c\le\mathrm{sd}(H)\le 8\pi(1+a)(D-1)+E_c .
$$

The program energy distribution is conserved. The original example has $\mathrm{sd}(H/\mathcal V)>1.07\times10^{11}$, while the reduced example has $\mathrm{sd}(H/\mathcal V)<2.02\times10^{-144}$. For the helper implementation the mean of $H/\mathcal V$ is below $2.58\times10^{-142}$ and its standard deviation below $3.23\times10^{-143}$. At fixed shared momentum, multiply these bounds by $z^2$ for the standard deviation of the **program contribution** to the rate of change of $\sigma$. This is a statement about the homogeneous model. It does not describe a measured distribution of cosmic expansion.

This construction supplies autonomous local timing, gated transport and a finite ready signal for one specified family of inputs. It assumes the initial synchronization band and its calibration, together with ideal local interactions and isolated memories. It gives no local Einstein constraint solution, no gate synthesis from a more microscopic force law and no empirical identification of the field-space curvature.

## Verification

Run [check.py](check.py) with Python, python-flint, NumPy and SciPy. [Stored output](results.txt) includes the 200-bit bounds and the small two-clock simulation. The [16 Lean statements](Clock.lean) verify the packet overlap recurrence, concentration and timing inequalities, the norm comparison from its derivative hypotheses, risk and conditional arithmetic, level bound and expansion identities. [Compiler output](Lean-log.txt) records the axioms. The operator construction, spectral arguments, differentiation of the actual evolution and physical interpretation are written proofs. The incoming signal analysis is inherited from [R72](../../R72/Limit/Two.md).
