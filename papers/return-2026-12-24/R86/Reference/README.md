# Two waves can carry a relative clock and leave its reading on two pairs

[R86 overview](../README.md) · [Verification](../Checks.md)

[Calculation](check.py) · [Output](results.txt) · [R84 pair and writer](../../R84/Pair/README.md) · [R85 flight test](../../R85/Flight/README.md)

**The positive result.** A static Hamiltonian with seven independent separation coordinates and eight spins can prepare a comparison, let two collisions occur and store the answer. Every interaction uses the same unit of exchange and the same contact scale. Only the incoming packets differ between the two settings. After a sufficiently long separation of encounters, two archived binary flags carry a relative phase between two momenta. This comparison needs no measurement of an arrival time and no control pulse during the run.

**The obstruction.** If both sectors of the tested law acquire the same extra phase at each momentum, this comparison misses it exactly. The [R85 score](../../R85/Flight/README.md) changes under precisely that transformation. The construction below therefore does not reproduce the R85 absolute timing test without a separate physical hypothesis about the reference. It explains where that hypothesis enters.

## 1 · Exchange of two energy assignments

Suppose $A(k),B(k)$ are unit reflection amplitudes of a test and a reference. Compare positive momenta $h,l$. Two coherent alternatives have respective amplitudes

$$
d_a=A(h)B(l),\qquad d_b=B(h)A(l),\qquad
C=d_a\overline{d_b}=q(h)\overline{q(l)},\quad q=A/B .
$$

Each alternative carries the same pair of momenta, only interchanging which interaction sees the higher one. If the free kinetic laws of the two leads agree, their total energy is identical in both alternatives. Any unknown common time origin contributes the same phase to both. In the implementation below even the momentum on each individual lead stays fixed. A mixture of different spectral pairs is acceptable. Its observable is the corresponding average of $C$. Environmental records of the alternative or unequal propagation phases correlated with that alternative would spoil the cancellation.

There is a useful exact Hamiltonian form of the comparison. Take two copies of the same free lead space with nonnegative scattering Hamiltonians $h_A,h_B$ on that space. Let $P$ exchange the two lead states. Use an independent degenerate marker pair with triplet and singlet projectors $T,S$. With tensor identities implicit, set

$$
H_d=h_A^{(1)}+h_B^{(2)},\quad W=T+P S,\qquad
H_{\rm routed}=W H_d W^\dagger
=T H_d+S\big(h_B^{(1)}+h_A^{(2)}\big).
$$

$W$ is a unitary involution commuting with the free total energy. This is a time-independent direct sum. In each marker sector the evolution factors, so the asymptotic map on a momentum pair is $d_aT+d_bS$. There is no call to an externally timed swap. This construction requires physical access to both conditional assignments. It is stronger than permission to apply an unknown scattering operation once. For arbitrary $h_A,h_B$ we have supplied this coupling explicitly.

There is a way to implement these assignments with ordinary pair interactions when $A,B$ are the two sectors of the same exchange rule. No direct coupling between the two incident waves is needed.

## 2 · Two disjoint pairs and one collective flag

Let $P_{ij}$ now denote a spin swap and $S_{ij}=(I-P_{ij})/2$, $T_{ij}=I-S_{ij}$. In the four-spin subspace with one down spin let $e_i$ place it on site $i$. Use

$$
a=(e_2-e_1)/\sqrt2,\qquad b=(e_4-e_3)/\sqrt2.
$$

The state $a$ is a singlet on 12 and two up spins on 34. The state $b$ reverses their roles. On pairs 12 and 34 use the same scattering rule $A S+B T$, with momenta $h,l$ respectively. Their product is exactly diagonal with entries $d_a,d_b$ on this code space. The initial superposition $(a+e^{i\varphi} b)/\sqrt2$ becomes $(d_a a+e^{i\varphi}d_b b)/\sqrt2$.

Now pair the spins across the two devices, testing 13 and 24 for singlets. In the one-down sector they cannot both be singlets. The probability of at least one singlet is the expectation of

$$
D=S_{13}+S_{24}=(I-P_{13}P_{24})/2
$$

on that sector. The equality follows since $P_{13}+P_{24}=I+P_{13}P_{24}$ there. As $P_{13}P_{24}$ exchanges $a,b$, the probability is

$$
p_\varphi=\tfrac12(1-\mathrm{Re}(e^{-i\varphi}C)).
$$

This is an invariant spin measurement. No macroscopic transverse axes or absolute carrier phases enter.

## 3 · Preparing and recording the phase with the same interaction

The [R84 unit](../../R84/Pair/README.md) has $B=1$, $A=(k-i\gamma)/(k+i\gamma)$ with $\gamma>0$. Write $\alpha(k)=2\arctan(\gamma/k)$. Up to a scalar phase, each encounter is $\exp(i\alpha P_{ij}/2)$.

Start from $a$. Apply the commuting encounters on 13 and 24 with momentum $\gamma$. On the one-down sector their product is proportional to $\exp(i\pi P_{13}P_{24}/4)$, giving $(a+i b)/\sqrt2$. Next an encounter on 12 at momentum $k_c$ gives relative phase $\varphi=\pi/2+\alpha(k_c)$. Choose the two settings

| Setting | $k_c/\gamma$ | $\varphi$ | Probability of at least one archived singlet |
|---|---:|---:|---:|
| $+$ | $\sqrt2+1$ | $3\pi/4$ | $`\big[1+(\mathrm{Re}\,C-\mathrm{Im}\,C)/\sqrt2\big]/2`$ |
| $-$ | $\sqrt2-1$ | $5\pi/4$ | $`\big[1+(\mathrm{Re}\,C+\mathrm{Im}\,C)/\sqrt2\big]/2`$ |

After the comparison on 12 and 34, feed the pairs 13 and 24 to separate [six-term R84 writers](../../R84/Integer/README.md) using fresh singlets on 56 and 78. Each writer preserves and copies the incoming pair label in the scattering limit. In particular the pullback of each archive singlet projection to the input with fixed blank is the incoming singlet projection. This follows from perfect transfer of either sector into orthogonal flag subspaces and holds for superpositions and entanglement with the other pair. The two writers act independently. Reading the union of the two archive singlet events therefore has exactly the probability in the table even though the final triplet orientations can change.

The rates give

```math
\mathrm{Re}\,C=\sqrt2(p_++p_--1),\qquad
\mathrm{Im}\,C=\sqrt2(p_--p_+).
```

For $h=3\gamma$ and $l=\gamma/3$, $C=(-7+24i)/25$. The two predicted rates are **0.06159380 and 0.74041631**. The [replay](check.py) operates on all 256 spin amplitudes, including both four-spin writers. These are model predictions.

The preparations themselves use the specified R84 phase and a known sign. If the prep laws are unknown, the two quadratures cannot be assigned from these two rates alone. The momenta in the table correspond to isolated swap probabilities $(2\mp\sqrt2)/4$, which establish the magnitude calibration within the stated model. Conjugating all exchange amplitudes is invisible to all real input and output tests and reverses the phase convention.

## 4 · One static Hamiltonian, with ordered packets instead of timed gates

The sequence above describes a scattering limit. Here is a single time-independent realization and a justification of the order. Take the spin space of eight spin halves and seven half-line coordinates $r_j$. For each coordinate choose an angular operator $M_j$. Use the positive closed form

```math
2\mathcal H[\Psi]=
\sum_{j=1}^7 \left(
\|\partial_j\Psi\|^2+
\|M_j^{1/2}\Psi/r_j\|^2+
\gamma\|\Psi|_{r_j=0}\|^2
\right)
```

on $H^1$ functions for which all terms are finite. The trace norm integrates the other six coordinates. Compactly supported smooth functions away from all faces give density in the Hilbert space. The trace maps are continuous in the $H^1$ norm and each multiplication operator is closed, which proves closedness in the form norm. The associated nonnegative self-adjoint operator is fixed throughout the experiment. Domain restrictions from different faces need not commute.

For a pair $ij$ use $M=2T_{ij}$. For a writer with signal $ij$ and blank $mn$ use $M=2(T_{ij}+2T_{im}+2T_{jm}+T_{mn})$. Each coordinate has one of the independent incoming packets below. The times are the translation parameters of the **initial state** relative to a common origin. None is a switch in the Hamiltonian.

| Packet centres | Coordinates | Angular operators | Incoming momenta |
|---|---|---|---|
| $-2L$ | 1, 2 | Pairs 13 and 24 | $\gamma,\gamma$ |
| $-L$ | 3 | Pair 12 | $k_c$ |
| $0$ | 4, 5 | Pairs 12 and 34 | $h,l$ |
| $L$ | 6, 7 | Writers 13 to 56 and 24 to 78 | Any smooth packets as below |

Choose normalized incoming wave numbers with smooth compactly supported amplitudes strictly inside $(0,\infty)$, translated in scattering time by the listed centres. Let $L$ increase with packet shapes fixed. Within a row the active operators commute because the spin sets are disjoint. Between rows they generally do not.

### Why the noncommuting encounters separate

For an active coordinate resolve its finite angular matrix spectrally. In the zero sector the normalized incoming and reflected waves are plane waves related by the Robin amplitude. For a positive eigenvalue $\lambda$ the regular wave is a constant multiple of $\sqrt{kr}J_{\sqrt{\lambda+1/4}}(kr)$. The [R84 one-coordinate derivation](../../R84/Pair/README.md) gives the packet phase. The corresponding solution at large negative or positive time agrees in norm with its single incoming or outgoing free packet, respectively. One way to see this is to split the radial integral at a fixed large radius. On a bounded interval the compact momentum integral tends to zero by integration by parts in $k$, with regular behaviour at zero. On the exterior the Bessel expansion has a remainder bounded by a constant times $1/r$, uniformly on the chosen momentum support, so its squared norm tail can be made arbitrarily small. The unwanted travelling direction tends to zero in the half-line norm by nonstationary phase. These arguments apply to every spin component. Unitarity between finite times and the incoming limit fix the normalization.

Divide the evolution at the midpoints between consecutive rows. In each window take the **exact active solutions** for that row. For all inactive coordinates use outgoing free packets for completed rows and incoming free packets for future rows. Cut off every such free packet with the same smooth function, zero on $[0,1]$ and one on $[2,\infty)$. The cutoff keeps these trial states in the physical domain at all inactive singular faces. The active solutions obey the active boundary conditions. The spectator factors commute with these conditions because the spectator motion is free there. One can first expand the finite spin amplitudes and the other packets as finite sums of products. The asymptotic reflection matrices introduce only smooth bounded multipliers on the chosen momentum supports, so this description suffices after every completed row.

For an inactive packet a time $s$ from its centre, $|s|\ge L/2$. Its freely travelling support is concentrated at radii of order $|s|$. More precisely, below $`r<k_{\min}|s|/2`$ the phase derivative in $k$ has magnitude at least $k_{\min}|s|/2$. Repeated integration by parts bounds both the packet and its first radial derivative by $O(|s|^{-N})$ there for arbitrary $N$. This controls the kinetic commutator of the cutoff and the potential on $`1\le r<k_{\min}|s|/2`$. Above that region $r^{-2}=O(|s|^{-2})$ and $M_j$ is bounded on the finite spin space. Thus the residual in the full Schrödinger equation from each inactive coordinate has norm $O(|s|^{-2})$. No commutation between its angular matrix and the active dynamics was used. The Duhamel integral of this residual is $O(1/L)$ over all the distant portions of its motion.

At a midpoint the incoming free approximation for the next row and outgoing free approximation for the previous row differ from their exact counterparts by $o(1)$ in norm by the one-coordinate argument. All cutoffs there remove vanishing norm. Since there are only three joins, unitarity and the residual estimates give total error $o(1)$ in norm as $L\to\infty$. For example one can start at $-3L$ with the normalized cut-off incoming state and read at $2L$ or any later time, with the same asymptotic conclusion. This is an existence and separation argument. It does not provide a numerical value of $L$ sufficient for a specified laboratory accuracy.

### Finite momentum width

At large separation the spin probabilities average over the incident momentum densities. For the R84 unit, $|d\alpha/d\log k|=2\gamma k/(k^2+\gamma^2)\le1$. If each of the five pair packets is supported within log half-width $\eta$ of its designated centre, each spin transformation has operator-norm error at most $\eta$ from its central value. Telescoping gives norm error at most $5\eta$. The difference in probabilities of a projection on two normalized pure states is at most their norm distance, so each table entry has error at most $5\eta+o(1)$. The writer phases are momentum independent. The numerical replay checks the endpoint choices at $\eta=0.002$. This is a diagnostic of the calculation. The bound over the interval follows from the derivative argument.

## 5 · What an internal clock still cannot know

For the specified R84 pair dynamics the triplet reflection is exactly one in the chosen convention, giving a physical comparison with a constant phase **within that model**. For arbitrary channels the measured quantity is the relative phase difference. The transformation

$$
(A(k),B(k))\mapsto(e^{if(k)}A(k),e^{if(k)}B(k))
$$

leaves $C$ invariant for every real function $f$. More generally every experiment in which each coherent history traverses the same multiset of momenta through the same unknown interaction picks up exactly the same product of such scalar factors. Linear combinations, extra spin operations and subsequent records cannot reveal it. This conclusion requires that the final measurement not interfere histories with different multisets. The [R85 arrival comparison](../../R85/Flight/README.md) explicitly uses such information. In particular $f(k)=\tau E(k)$ adds a common time shift $\tau$ there.

One may use the routed Hamiltonian of section 1 with a separately justified fixed-phase branch $B$ and the test sector $A$. This gives a phase difference modulo $2\pi$ against the reference. Converting it to a unique slope requires control of possible windings between the settings, and implementing that routed coupling for an unknown target is an extra resource. It is not a consequence of the identical two-pair construction. A common time origin drops out. A common unknown delay cannot be recovered by declaring one of the affected sectors to be a clock.

The seven-coordinate example assumes the graph, the allocation of independent motions, prepared incoming packets with ordered relative launch times, a contact law, three singlets including both blanks, and unbounded room. These waves carry the timing information in their initial state. A source that prepares them repeatedly and restores the used blanks is still to be derived. The joint-Hamiltonian argument is written mathematics. The replay verifies the limiting spin algebra and neither simulates the seven-dimensional wave equation nor establishes the physical assumptions.

