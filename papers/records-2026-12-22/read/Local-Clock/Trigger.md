[All studies](../../ORDER.md) · [Original source](../../collection/Local-Clock/Trigger.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# A flying clock can write its own three-branch test

[Chapter guide](README.md) · [Chapter 20 witness](../Expanding-Clock/Certificate.md) · [Controlled evolution](../Expanding-Clock/Three.md) · [Checks](../../collection/Local-Clock/trigger.py) · [Output](../../collection/Local-Clock/trigger.txt)

A clock can carry a quantum signal to a waiting observer, yet the observer may have too few energy levels to see it. Here a three-level clock passes a field qubit and then a detector. A spectator qubit at the detector initially shares entanglement with the field. It is left untouched until the clock arrives. With a coherent three-level battery the recorded probability approaches **7/12**, against a separable ceiling of **1/2**. With only two battery energies **every allowed bit statistic of this source can be matched by a separable state**. The spectrum, the interaction class and the available phase reference matter.

This is a local lattice model with one fixed Hamiltonian. The same detector design reads the witness from chapter 20 **if given its output state** and the clock energies at $a=3$. There is a specific obstruction to placing a matching battery inside that expanding model from the start, proved in §6. Exchanging the clock and battery labels then leaves the field history unchanged, hiding the signal from the detector.

## 1. Exactly which bit is written

Let $R$ denote a spectator with zero Hamiltonian, $C$ a flying clock with energy labels $E_i$, $B$ a separate battery and $M$ a degenerate bit starting at zero. Take any unit vector $v=\sum_i w_i\otimes |i\rangle$ on $RC$. Use transpose on $R$ in the chosen basis and set

$$
O=(vv^\dagger)^{\Gamma_R},\qquad F=(I-O)/2,\qquad q=\mathrm{tr}(\rho_{RC}O).
$$

A separable input has $q\ge0$ because transposing one factor of each product state preserves positivity. We will measure the effect $F$, with one probability $(1-q)/2$. This determines an outcome probability. It need not preserve the tested entanglement after writing.

**Construction.** Take $`p_i=\|w_i\|^2`$, $u_i=\overline{w_i}/\sqrt{p_i}$ when $p_i>0$, and any unit $u_i$ otherwise. Assign the battery energies $E_i-\min_j E_j$. Prepare it independently in $\beta=\sum_i\sqrt{p_i}|i\rangle$. On $RCB$ use the operator

$$
W=\sum_{ij}|u_j\rangle\langle u_i|\otimes |i,j\rangle\langle j,i|.
$$

It exchanges labels while rotating the selected spectator component. It is Hermitian and commutes with $H_0=H_C+H_B$. Its square in block $(i,j)$ is the orthogonal projector onto $u_j$, so $W^3=W$ even for nonorthogonal vectors. The $(i,j)$ clock block of $\langle\beta|W|\beta\rangle$ is $\overline{w_j}w_i^T$, exactly the block of $O$. Consequently $Z=(I-W)/2$ is an effect and the gate in bit order zero, one

```math
U=\begin{pmatrix}\sqrt{I-Z}&\sqrt Z\\ \sqrt Z&-\sqrt{I-Z}\end{pmatrix}
```

is a Hermitian unitary conserving $H_0$. It gives the desired bit for **every** input, including a state entangled with an untouched environment. One may implement the first square root as $(W^2+W)/2+(I-W^2)/\sqrt2$ and the second by replacing $W$ with $-W$. This explicitly specifies the local matrix. A synthesis into elementary laboratory couplings remains an engineering input.

Relative phase is a resource. A common free time translation of $\rho_{RC}\otimes|\beta\rangle\langle\beta|$ has no effect on the statistics. Dephasing the battery alone for distinct $E_i$ leaves only the diagonal clock blocks of $O$, all positive. The signal above one half disappears. No external oscillator is used during readout. Preparing aligned states, restoring a fresh battery and erasing a used bit are outside this single run.

## 2. Why a smaller detector fails

Consider any conserved joint readout on $RCB$ with a fresh neutral pointer and an independent battery state, possibly mixed. This includes additional zero-energy controls. The joint effect must commute with $H_0$. We exclude using the motional energy of the flying carrier as an extra battery. An effective block between clock energies $E_i,E_j$ can be nonzero only when an opposite energy difference is supplied by a battery coherence. This follows by taking matrix elements of the commutator and then tracing against the battery.

* **Implementing the calibrated effect.** A missing gap forces operator-norm error at least $\sqrt{p_i p_j}/2$ by restricting to that off-diagonal block. For $k$ distinct battery energies there are at most $k(k-1)/2$ positive gaps. If all $d(d-1)/2$ clock gaps are distinct and all $p_i>0$, exactly $d$ battery levels are necessary and sufficient. The battery span must also cover the clock span.
* **Detecting entanglement by any such bit.** Suppose the clock starts independent of $R$ and a field, and a single controlled unitary $\sum_i |i\rangle\langle i|\otimes V_i$ acts on clock and field. Trace the field. With three distinct positive gaps a two-energy battery can see at most one clock pair. Pinch away the coherences between this pair and the remaining label. No allowed detector can distinguish the result from the original output. The lone diagonal block is separable. The two-label block is separable too. Factor out the first field unitary and spectrally decompose the sole remaining relative unitary. Conditional on its phase, the clock just acquires a phase while the spectator has the conditional state for that spectral outcome. Averaging gives a mixture of products. If no gap matches, pinch all labels. Thus a separable explanation survives for **all** the allowed measurements together on single copies with the same two battery energies.

The second statement uses the [two-level result](../Expanding-Clock/Three.md) and the distinct gaps together. Equal spacings, several differently tuned batteries, collective measurements and exchange with the carrier fall outside this lower bound.

At $a=3$ chapter 20 has $E=(2/3,38/3,14/3)$. Drop the common offset on the one-carrier sector. The energies $(0,12,4)$ give gaps $4,8,12$. Its given vector, normalized, requires battery weights

$$
(p_0,p_1,p_2)=(22349322,26108406,51545439)/100003167 .
$$

Mean battery energy is $57720292/11111463\simeq5.195$ with span 12. A missing gap costs at least $0.1207754336$ in worst-case effect error. This is a state-independent calibration limit. The original particular signal is much smaller.

## 3. A local source saturating a three-branch bound

Put the two-level field $D$ by the first edge and the waiting spectator by the detector edge. Supply the pair $RD$ initially in $(|00\rangle+|11\rangle)/\sqrt2$, with both local Hamiltonians zero. The clock carries the three energies above in equal superposition. On the first crossing it applies $V_0=I,V_1=X,V_2=Z_{\rm P}$ to $D$, where $X$ interchanges the basis states and $Z_{\rm P}=\mathrm{diag}(1,-1)$. This gate $S$ conserves energy because it is diagonal in the clock label. It does not touch the spectator or battery. The prior Bell pair is supplied, so this is a test of **transfer**.

In the free interaction picture, after tracing $D$, the $(i,j)$ clock block of $\rho^{\Gamma_R}$ is $V_j^\dagger V_i/6$. For

$$
v=\big(-|1\rangle|0\rangle+|0\rangle|1\rangle-|1\rangle|2\rangle\big)/\sqrt3
$$

one finds $\rho^{\Gamma_R}v=-v/6$. Thus $q=-1/6$ and the ideal bit has probability $7/12$. The battery weights are uniform. Dephasing it changes the ideal bit to $5/12$. The spectator is untouched until the joint detector gate, which is a trusted readout.

**Sharpness.** Keep the maximally entangled two-dimensional input, allow any three controlled field unitaries, any pure clock amplitudes $c_i$ and any unit test vector with columns $w_i$. With $`b_i=|c_i|\,\|w_i\|`$, the diagonal terms and the contraction bound on each off-diagonal block give

$$
q\ \ge\ \tfrac12\left(2\sum_i b_i^2-(\sum_i b_i)^2\right)
\ \ge\ -\tfrac16(\sum_i b_i)^2\ \ge\ -\tfrac16 .
$$

The last steps use Cauchy–Schwarz twice. This optimum is for this family of witnesses and preparations. It says nothing about the optimum over general detectors or fields with different initial entanglement.

## 4. No externally switched pulse

Let the carrier start at site zero on a chain of $L$ sites. At any site its internal degree of freedom is $C$. Each site allows a vacuum or one carrier. Restrict to the one-carrier sector. On an oriented hop from $x-1$ to $x$, apply $U_x$, with $U_1=S$, $U_d=U$ for $`1<d<L`$, and otherwise identity. The reverse hop applies the inverse. For a supplied input to be measured directly take $S=I$. In units with $\hbar=1$ the fixed Hamiltonian is

$$
H=H_0+2J I-J\sum_{x=1}^{L-1}
\left(|x\rangle\langle x-1|\otimes U_x+|x-1\rangle\langle x|\otimes U_x^\dagger\right),\qquad J>0 .
$$

All terms have local support. A hop moves one occupied site to its empty neighbor and touches only the registers at that edge. The constant $2J$ is an on-site cost per carrier. The field and the spectator never directly interact. This assumes graph adjacency, with no spatial metric required. It uses ordinary finite quantum mechanics and an evolution parameter.

**Exact propagation.** Put $D_0=I$, $D_x=U_x\cdots U_1$, and conjugate by the block diagonal unitary with blocks $D_x$. Since $[D_x,H_0]=0$, the transformed law $D^\dagger H D$ is the sum of the free internal Hamiltonian and the plain path Hamiltonian with all hops equal to identity. Thus the internal state at site $x$ is the freely evolved state with $D_x$ applied, with position weight independent of the entire input. This includes any entanglement with a distant environment. In the middle region the state has only seen $S$. Before $d$ there is exactly zero detector disturbance conditional on position. All paths ending beyond the detector have the same net single application, irrespective of backtracking.

The hopping part including $2J I$ has spectrum in $[0,4J]$ and initial mean $2J$. Each individual edge term has norm $J$. In the local example $J=1$ gives $0\le H\le28 I$ after dropping the offset. The initial mean there is $2+2(16/3)=38/3$. This budget belongs to the lattice model. It cannot be compared directly to a peak energy in a gravitational constraint.

Writing $P_d(t)$ for the plain path probability on sites $x\ge d$, the **unconditional** bit probability is exactly

```math
\Pr(M=1;t)=P_d(t)\,(1-q)/2.
```

There is no discarded trial. A return across the detector unwrites the bit. The following bound gives a long storage window, with no claim of permanent records in a finite reversible chain.

### One certified interval

On the half-line the path amplitude, with $z=2Jt$ and $\mathcal J_n$ the Bessel function of the first kind, is

$$
a_x=e^{-iz}i^x\left[\mathcal J_x(z)+\mathcal J_{x+2}(z)\right]
=e^{-iz}i^x\frac{x+1}{Jt}\mathcal J_{x+1}(z).
$$

For a direct check use $\mathcal J_n(z)=(2\pi)^{-1}\int_{-\pi}^{\pi}e^{i(nu-z\sin u)}du$. Differentiating verifies the hopping equation, the image term cancels the amplitude at $-1$, and initial data are supported at zero. Integrating a derivative in $u$ gives the second equality. Hence $|\mathcal J_n|\le1$ bounds the probability on $`x<d`$ by $\sum_{k=1}^d k^2/(Jt)^2$.

Remove the common scalar phase and extend the finite path by isolated sites. The two adjacency powers applied at zero agree through order $L-1$ and each adjacency norm is at most two. For $Jt\le b$ and $`2b<L+1`$ the norm error is at most

$$
T=2\frac{(2b)^L}{L!}\frac{1}{1-2b/(L+1)} .
$$

The probability error is at most $2T$. With $L=4096,d=4,b=640$, one has $T<10^{-200}$ and throughout **$320\le Jt\le640$**,

$$
1-P_d(t)\le30/320^2+2T<0.0003 .
$$

At $0\le Jt\le1/4$ the probability at or beyond $d$ is below $10^{-5}$ by squaring the series tail from order four with argument $1/2$. There is a small early tail. A finite Hamiltonian gives analytic probabilities, so exact vanishing for an initial open interval would imply vanishing forever.

### Strict arrival if the rule is discrete

An alternative puts two lanes on a finite ring. Each tick, interchange the right lane of site $x$ with the left lane of $x+1$ on disjoint lane pairs, then interchange the lanes on each site. A right mover advances one site. Decorate the first swap on a marked edge with its gate on right transfer into vacuum and the inverse on reverse transfer, with identity on the doubly occupied sector. Include the same free internal phase step every tick. Each layer preserves total bare energy. A single right mover from zero triggers exactly at tick $d$, with an unchanged stored bit through tick $L-1$. This repeated local rule assumes discrete ticks as primitive. It supplies no continuous finite Hamiltonian with a sharp delay.

## 5. Numerical targets for a calibrated test

For the continuous chain, throughout the stated window the separable ceiling is $1/2$. The table applies the conservative factor $0.9997$ to the ideal alternative probability. A positive result means a fraction of ones strictly above threshold.

| Input | Stored one probability at least | Threshold | Independent runs | Margin used |
|---|---:|---:|---:|---:|
| [Chapter 20 output](../Expanding-Clock/Certificate.md) supplied as input | 0.5021659696 | 0.50115 | 2,700,000 | 0.001 |
| Local three-branch example | 0.5831583333 | 13/24 | 1,600 | 0.041 |

Under the stated preparations and calibration, the one-sided Hoeffding bound $`\exp(-2N\,\mathrm{margin}^2)`$ is below $1/200$ for each error. The first row assumes the certified incoming $q\le-0.0046333293$. It does not use the old pulse or its error budget. A systematic shift of at most $\epsilon$ in each probability reduces the usable margins by $\epsilon$. For instance, an independent battery preparation error in trace distance contributes at most that distance. At the local source, removing battery coherence predicts $`P_d(t)\,5/12`$ in place of $`P_d(t)\,7/12`$. That comparison tests the detector model, with ordinary quantum theory making the same prediction.

## 6. A failed route to including the battery in gravity

Suppose a battery is carried through the homogeneous history with the same branch-dependent energy profiles as the clock, up to a common offset. Let the premeasurement evolution on clock and battery labels $i,j$ be a field unitary $A_{ij}$ with spectator untouched. Any dynamics depending on those two labels only via their energy sum at every scale has $A_{ij}=A_{ji}$. This includes the chapter 20 square root with an added matched battery. Even noncommuting field generators at different scales respect this exchange symmetry.

The complete controlled evolution $A$ then commutes with $W$. Consequently a joint readout of $(I-W)/2$ gives its **initial** probability for every history. If the initial $RC$ marginal was separable and the battery independent, the result cannot exceed $1/2$. Although the clock and field may change, the matched detector has lost access to the signal.

**Changing the readout cannot rescue this matched three-level design.** The six unordered pairs of clock and battery labels have six distinct final sums $0,4,8,12,16,24$ after removing offsets. The only degeneracy in the ordered pairs is exchange. Hence within each total-energy eigenspace the full history acts as identity on the apparatus times a single common field unitary. Every field-blind, energy-conserving apparatus effect commutes with that history. This includes extra neutral pointer registers. The same conclusion holds whenever the field evolution is constant on all groups of equal final energy.

More generally, $`\|[W,A]\|\le\max_{ij}\|A_{ij}-A_{ji}\|`$ by the orthogonal block exchange. The change in one probability is at most half that maximum. For the ideal chapter 20 signal the difference must therefore reach at least $0.0046333293$ in operator norm somewhere. A difference alone need not suffice. Even if symmetry is broken, a battery correlated during the history can invalidate the independent-battery separability calibration. A joint model must re-establish that calibration or bound its failure. Matching only the endpoint energies avoids the symmetry argument but does not solve that problem.

## 7. What about any other binary question?

The preceding three-level battery is tailored to a special witness. Here is a construction for any effect $0\le F\le I$ on a finite $D$-dimensional stationary system, or on a clock and spectator together. Use its energy basis. For each positive distinct excitation energy $\delta_k$ above the ground, give the battery a ladder with that spacing and labels $0,\ldots,n-1$. Let $e_i$ denote the unit vector for label $i$'s excitation, or zero for a ground label. The battery product state has amplitudes $\sqrt{2/(n+1)}\sin((r+1)\pi/(n+1))$ on each ladder. Its energy range is $(n-1)\sum_k\delta_k$.

Group joint basis vectors $(i,r)$ by $y=r+e_i$. A group has constant total energy, even with incommensurate gaps. Each allowed $i$ occurs once in that group. Use the principal submatrix of an effect $G$ on the allowed labels, independently in each group, and dilate to a bit as in §1. A principal compression is still an effect. Coincident total energies of different groups cause no problem.

The effective matrix is $K_{ij}G_{ij}$ entry by entry, where $`K_{ij}=c^{\|e_i-e_j\|_1}`$ and $c=\cos(\pi/(n+1))$. Indeed the dot product of the ladder amplitude vector with its one-step shift is $c$, by the sine addition formula with zero endpoints. Thus $K_{ij}\ge c^2$ for $n\ge2$.

* Taking $G=F$ gives operator-norm error at most $D(1-c^2)\le D\pi^2/(n+1)^2$ by the maximum absolute row sum.
* If $\mu I\le F\le(1-\mu)I$ for $\mu>0$, take $G_{ij}=F_{ij}/K_{ij}$. For $D(c^{-2}-1)<\mu$ it is an effect by the same row bound. This realizes $F$ **exactly** at finite cost.
* A sharp projector $P$ that fails to commute with the system Hamiltonian $H_s$ cannot be realized exactly this way, or by any energy-conserving readout with an independent finite battery and neutral pointer.

For the last assertion, let $V$ append the battery state, purified with a zero-energy register if necessary. Let $Z$ be the joint conserved effect, $F'=V^\dagger ZV$, $`\epsilon=\|F'-P\|`$ and $L=(I-VV^\dagger)ZV$. Then $L^\dagger L\le F'-F'^2\le\epsilon I$ since each eigenvalue of $F'$ lies within $\epsilon$ of zero or one. The off-diagonal part $(I-VV^\dagger)(H_s+H_B)V$ has norm $\sigma_B$, the battery energy standard deviation. Compress the zero commutator with $Z$ and bound the two cross terms. Centering $H_s$ at its spectral midpoint gives

```math
\|[P,H_s]\|\le(\max H_s-\min H_s)\epsilon+2\sigma_B\sqrt{\epsilon}.
```

This rules out zero error and shows that for a fixed noncommuting projector and battery energy span growing linearly in $n$, the inverse-square order above cannot be improved. With $k$ distinct positive excitation energies the construction uses $n^k$ battery states. A bound on energy alone says little about the cost of building that many states.

## Relation to earlier work and reproduction

Conservation restrictions on measurement have a substantial literature, including [Loveridge and Busch on the Wigner–Araki–Yanase theorem](https://arxiv.org/abs/1012.4362) and [Navascués and Popescu on energy-limited devices](https://arxiv.org/abs/1211.2101). The hopping identity is a [Feynman circuit Hamiltonian](https://arxiv.org/abs/2309.09331), related to the [earlier path construction](../Inside-Experiment/Internal.md). Here the carrier brings the clock to two stationary registers, and the observable, finite battery, energy conservation, failure of smaller references and writing window are specified together. None of this derives a unique dynamics from bounded observation.

Run **python -B trigger.py** here with Python 3.10 or later and NumPy. [Saved output](../../collection/Local-Clock/trigger.txt) separates exact rational bounds from numerical checks. The latter include the full 576-dimensional two-link evolution without the propagation shortcut, a standing-wave calculation on 4,096 sites, and the ladder construction. The earlier input certificate is imported as a stated inequality. No laboratory observations or machine-checked proof of the general theorems are claimed.
