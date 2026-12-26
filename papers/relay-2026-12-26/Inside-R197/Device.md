# An autonomous device can prepare and read a protected clock

**Daniel John Murray · The Bounded Observer · R197 · Local quantum counterexample**

[Guide](README.md) · [Calculation](device.py) · [Results](device.txt)

A moving particle arrives with its clock switched off. A local interaction prepares the clock. A second interaction reads its phase into a stationary memory and returns the moving particle to its initial internal state. The clock travels faster than either constituent of a cheaper pair and its energies lie inside the pair continuum. Everything evolves under one time-independent nearest-neighbor Hamiltonian on a line of finite-state sites.

R196 transferred a separate degenerate bit. Here the **clock phase itself** determines the recorded bit. Two incident momenta give opposite ideal readings with the same device. Narrow packets give a controlled error. The energy to excite the clock comes from motion. Two stationary quantum markers supply the locations. The special feature that makes all this work is that the device acts on the molecule and on its co-located pair in precisely matched ways. Section 6 identifies a different measurement that does disturb the protected clock.

This is a lattice counterexample to an inference from autonomous preparation and readout alone. The momentum is periodic and the speeds compared here are group velocities. It does not supply a positive local continuum field theory at arbitrarily high momentum.

## 1 · Local ingredients

Use lattice spacing, the molecular hopping magnitude and $\hbar$ as units. Start in the sector containing either one molecule $A$ or one particle each of $B,C$. These alternatives carry the same two charges $N_A+N_B$ and $N_A+N_C$. The molecule and $B$ each carry four internal labels $(t,j)$ with $t,j=0,1$. The two states with $t=0$ are inactive routes. States with $t=1$ are the lower and upper clock states. Only $(1,1)$ has extra energy $h>0$. The particle $C$ has no internal label.

First describe the Hamiltonian in convenient coordinates. The free bands, before adding this internal cost, are

$$
 A(k)=6-2\cos k,\qquad
 B(k)=C(k)=2.6-0.625\cos k .
$$

Thus the hopping matrix elements for $A,B,C$ are $-1,-5/16,-5/16$. The common internal energy is carried by the molecule or by $B$.

A start marker occupies site 0 and a detector occupies site $L$, with $L$ a positive multiple of six at least 18. Their positions are quantum labels with zero hopping and flat energy. The detector has two degenerate bits, the result $M$ and the arrival flag, both initially zero. A marker on site $x$ modifies **only** the molecular hopping from $x$ to $x+1$ and its Hermitian reverse. Define

```math
 H_2=\frac{1}{\sqrt2}\begin{pmatrix}1&1\\1&-1\end{pmatrix},\qquad
 S=X_t\otimes H_{2,j},\qquad
 R=X_{\rm flag}\,\mathrm{SWAP}_{j,M}\,S ,
```

where $X$ exchanges the basis states. Replace the forward hop $-I$ by $-S$ at the start and $-R$ at the detector. Reverse hops use their adjoints, including reversing the order of operations. These matrices specify Hamiltonian coefficients. No sequence of external pulses occurs.

The gate rules refer only to the presence of a marker on the starting site of a bond oriented to the right. If both markers occupy one site choose the product $RS$ there. This extension is invariant under translating all sites including the markers. A definite marker configuration fixes a spatial reference. Joint crystal momentum is conserved modulo $2\pi$ in the full translation-invariant model. The markers can accommodate recoil at no energy cost because their dispersion is flat. They are an ideal resource. Conditioning on fixed locations does not conserve the carrier momentum separately.

For a finite-site realization use one hard-core occupation register per species at each site with the stated internal labels. A hop requires the destination to be empty of that species. In the one-molecule sector the hopping energy is bounded below by $-2$ since each bond links its endpoint amplitudes by a unitary. The two free constituents have total hopping energy at least $-1.25$. This gives a common lower bound $3.95$ in the declared sector. The same bond inequality, $`2|\langle u,Vw\rangle|\le\|u\|^2+\|w\|^2`$ for unitary $V$, counts each occupied endpoint at most twice and gives positivity in the other finite-particle sectors as well.

## 2 · Which physical states carry the clock?

At each site rotate the active molecule and co-located active pair by

$$
 W|A,j\rangle=\frac{2|A,j\rangle-|BC,j\rangle}{\sqrt5},\qquad
 W|BC,j\rangle=\frac{|A,j\rangle+2|BC,j\rangle}{\sqrt5}.
$$

Here the active label is implicit. Act as identity on inactive states and on the remaining local configurations. Write $W$ also for the product of these rotations. The **physical Hamiltonian** is $W H_{\rm gates}W^\dagger$, where $H_{\rm gates}$ was defined in section 1. Each term keeps its one-site or two-site support. The conjugation is a prescription for fixed coupling constants. It does not require applying a rotation to the system before and after the run.

An incoming inactive molecule is a bare particle. The starting hop prepares the dressed clock doublet. Its freely propagating components have visible molecular weight $4/5$. In the physical basis there is a genuine on-site conversion amplitude of magnitude $2(6-5.2)/5=0.32$ between the active molecule and co-located pair, as well as correlated hops. The total projection onto the rotated molecular sector is conserved. This is the protection. The existence of lower energies at the same declared charges does not mean the clock can decay into them.

At fixed total wave number $p$ the pair energies in the homogeneous region cover

$$
 5.2+h j+[-1.25|\cos(p/2)|,\ 1.25|\cos(p/2)|].
$$

This follows by summing the two cosines at momenta $p/2\pm u$. A dressed level lies strictly inside this interval when $|0.8-2\cos p|<1.25|\cos(p/2)|$. In particular this holds throughout $[\pi/9,\pi/2]$. For $c=\cos p$ the squared inequality is a convex quadratic in $c$ which is strictly satisfied at both endpoints. Also $2\sin p\ge2\sin(\pi/9)>0.625$ there. The detector and start are defects in the fixed-marker description, so these continuum comparisons refer to the homogeneous bands between and away from them.

## 3 · Exact reduction to a phase measurement

In the convenient coordinates the relevant state has two amplitudes $f=(f_0,f_1)$ at each molecular position. The left and right bases are chosen so that both marker hops become the identity in these amplitudes.

| Position | Carrier | Detector |
|---|---|---|
| $x\le0$ | Inactive, $j$ amplitudes $H_2 f$ | Blank |
| $1\le x\le L$ | Active, $j$ amplitudes $f$ | Blank |
| $x>L$ | Inactive, $j=0$ | Flag 1, result amplitudes $H_2 f$ |

Applying $S$ and $R$ verifies the table in both directions. The flag records the side of the detector on this subspace, so the replay omits its redundant coordinate. In physical coordinates apply the local dressing to the middle row. The two effective chains obey

```math
 (H_j f_j)(x)=6f_j(x)-f_j(x-1)-f_j(x+1)
     +j h\,\mathbf1_{1\le x\le L} f_j(x).
```

An incident inactive molecule with $j=0$ enters these coordinates with equal amplitudes. The lower component propagates freely. The upper one borrows energy $h$ from its kinetic motion over $L$ sites. It returns that energy on transmission. There is no classical pulse clock and no initial coherence between different internal energies.

For incident wave number $k$ take an interior upper wave number $q\in(0,\pi)$ with

$$
 \cos q=\cos k+h/2 .
$$

The upper-arm transmission relative to the lower arm is

$$
 T=\frac{e^{-ikL}}{\cos(Lq)-i D\sin(Lq)},\qquad
 D=\frac{1-\cos k\cos q}{\sin k\sin q}.
$$

Indeed on the inside the map taking adjacent values forward is $`F=\begin{pmatrix}2\cos q&-1\\1&0\end{pmatrix}`$. Its power is $F^L=(\sin(Lq)F-\sin((L-1)q)I)/\sin q$. Matching $F^L(u+r\bar u)=Te^{ikL}u$ for $u=(e^{ik},1)^T$ gives the formula. This counts all repeated internal reflections.

The two successful record probabilities and the missed probability are

$$
 P_0=|1+T|^2/4,\qquad P_1=|1-T|^2/4,\qquad
 P_{\rm miss}=(1-|T|^2)/2 .
$$

A detector reading includes the flag. Reflection cannot masquerade as a zero. The output distinguishes the real part of a relative amplitude. It is a binary phase comparison. It cannot recover an arbitrary unknown phase in one shot.

## 4 · Opposite readings under one Hamiltonian

Choose $h=2\sin(\pi/L)$. These two inputs then satisfy the dispersion relation exactly.

| Incoming $k$ | Upper $q$ | Relative phase $e^{i(q-k)L}$ | Recorded bit |
|---|---|---|---|
| $\pi/2$ | $\pi/2-\pi/L$ | $-1$ | 1 |
| $\pi/6+\pi/L$ | $\pi/6-\pi/L$ | $+1$ | 0 |

Both values of $Lq$ are multiples of $\pi$. Thus there is zero reflection and $T=e^{i(q-k)L}$. Both momenta inside the clock lie in the interval of section 2. Neither gate, gap nor detector state depends on the choice of input. The two readings are exact scattering limits for monochromatic waves.

**Finite bandwidth.** For $L=18$, any normalized incoming packet supported within $0.003$ of either listed $k$ has eventual correct capture probability greater than $0.994$ on the infinite chain. The statement is uniform over the packet shape. At fixed incoming energy both the incident and transmitted channels have the same group speed outside the device. Consequently the packet probabilities are the incoming spectral averages of the three probabilities above. This can also be seen by superposing the matched solutions. At early and late times the unwanted incoming or outgoing half-line tails vanish by integration by parts for smooth packets with strictly positive incident speed. The finite inner interval has vanishing asymptotic weight. Approximation in norm extends this to square-integrable incoming profiles on the specified bands.

To bound the error let $\delta=0.003$ and $`T_*`$ be the ideal sign at the band center. On either band $\sin k>0.639$, $\sin q>0.33$ and $`0<q'=\sin k/\sin q<2`$. For the second band use $\sin k<0.646$, and for the first $\sin q>0.98$. Then $D^2-1=(h/(2\sin k\sin q))^2<0.69$ and $D-1<0.30$. It follows that

```math
 |\sin(Lq)|\le 2L\delta,\qquad
 1-|T|^2\le0.69(2L\delta)^2,\qquad
 |T-T_*|\le (1+2\cdot0.30)L\delta.
```

For the last bound, first compare $T$ to $e^{i(q-k)L}$ using the denominator of modulus at least one, then use $|q'-1|\le1$ for the phase. The total error including misses is

```math
 1-P_{\rm correct}=\tfrac12(1-|T|^2)+\tfrac14|T-T_*|^2<0.006.
```

**Time interpretation.** Stationary scattering measures a spatial phase. It is important to check when this gives elapsed clock time. With $L$ increasing through multiples of six and the gap chosen as above, for $k$ away from the band edges,

```math
 (q-k)L=-h\,L/(2\sin k)+O(1/L),\qquad D-1=O(1/L^2).
```

This follows from Taylor expansion of the cosine. The phase approaches minus the gap times the free flight duration. The estimates are uniform on compact interior momentum intervals. They compare a family of devices. The two exact readings at each fixed $L$ remain a test within one device. Setting $h=0$ would give $T=1$ and a constant zero result at every incident momentum.

## 5 · Uncomputation, costs and finite packets

On transmission both the clock activation and the internal route are reset. The outgoing motional state may still depend on the interaction. The meter retains the result. The entire dynamics is reversible. Since the Hamiltonian is real in this basis, sending the time reverse of the full outgoing state back implements the inverse scattering and restores the blank meter. At the perfect monochromatic readings the single output channel suffices. For a partly reflected packet the coherent reflected part is required too. This does not erase an unknown result for free. A later user of the record would need to keep a copy of a classical result or account for its disposal. The incident packet, marker separation, blank register, correlated Hamiltonian coefficients and initial direction of travel are supplied. No switching work is supplied during the passage.

The [replay](device.py) checks the full dressed molecule, pair and memory reduction in finite open boxes and compares the transmission formula with a separate transfer-matrix solve. It also evolves two localized incoming packets at $L=900$ on a 6,300-site open chain. Initial amplitudes are proportional to $\exp[-((x+450)/70)^2+ikx]$ on the left side and zero elsewhere. A Chebyshev expansion of the reduced propagator is checked for norm and energy conservation. Put $\tau=L/(2\sin k)$. From $-L/2$ the packet center should be halfway through the device at time $\tau$. The reported coherence is $2\sum_{x=1}^L\overline{f_0(x)}f_1(x)$ at that time, including the probability of being inside. Final capture is evaluated at $2\tau$.

| Intended bit | Midway weight inside | Midway coherence | Correct capture |
|---|---:|---:|---:|
| 1 | 0.999998 | $0.0019-0.9926i$ | 0.999997 |
| 0 | 0.999975 | $-0.9677-0.0236i$ | 0.993828 |

These are finite simulations, distinct from the narrow-band guarantee for $L=18$. Only the predicted flag and memory readings need to be measured at the end. The midway diagnostics use the simulated state.

## 6 · A measurement that breaks the protection

At a fixed site and fixed internal clock label the protected state is $(2|A\rangle-|BC\rangle)/\sqrt5$. Consider a separate local interrogation which preserves the two bare configurations but leaves normalized pointer states $a,b$ respectively. Projection onto the orthogonal combination $(|A\rangle+2|BC\rangle)/\sqrt5$ gives the exact lost weight

```math
 \ell=\frac4{25}\|a-b\|^2
 \ge\frac8{25}\left(1-\sqrt{1-d^2}\right),\qquad
 d=\sqrt{1-|\langle a,b\rangle|^2}.
```

Thus perfectly distinguishable bare tags eject **32 percent** of the weight from this protected state. The bound is tight for real nonnegative overlap. Ejection concerns the protected projector immediately after interrogation. It need not represent permanent radiative loss. This comparison specifies an operation on a state. Its physical implementation and energy supply are separate assumptions.

Suppose instead the pointer tries to read either of two orthogonal clock states by a nondestructive mark on the molecule alone. Let its two molecular pointer states be $a_0,a_1$ and its common pair state $b$. The same calculation holds for each input, with that clock basis replicated in both configurations. Zero loss on both requires $a_0=a_1=b$. No information is registered. The actual device avoids this obstruction through its matched action on both components. It recombines the amplitudes and resets the clock.

The distinction is operational. One would have to show that a physical observer must distinguish, perturb or couple differently to the two bare configurations in a specified way. Spatial locality, autonomous phase capture and internal reset by themselves do not impose this. The construction retains a hidden conserved sector. It does not establish robustness against uncontrolled perturbations or a common geometry at unbounded momentum.
