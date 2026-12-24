# Where a phase reference can come from inside the experiment

**R80 · Daniel John Murray · Bounded Observer programme · 24 December 2026 · Local study**

[Conserving preparations and meter tests](check.py) · [Numerical results](results.txt) · [Lean steps](Source.lean) · [Compiler report](Lean-log.txt)

The two meters in R79 were calibrated with signals that could point in agreed phase directions. How can they agree when the entire source starts at a single energy?

**There is an exact construction.** Five consecutive energies in an isolated remainder suffice for four output qubits. They reproduce the complete ordered notebook of R79 for all 36 pairs of labelled probes, including the reset experiment, with a sharp total energy throughout. No timing phase or orientation is imported during the measurement. The couplings inside a degenerate sector, the initial energy, blank registers and the order of operations are supplied.

**There is also a sharp trap.** A three-level remainder can fool every test of any three of those four equatorial qubits. It passes even the complete two-meter experiment when the reference travels. On reset, multiplying two signs already recorded by the meters exposes the substitution. Under the stated device calibration the predicted mean of that product is **3/32** for the honest source and **zero** for the smaller source.

The reason to test the source is substantive. Another stationary preparation can give all six optimal marginal responses and **no trace of the first input**. It breaks R79's source assumption. It does not violate the theorem for genuinely independent inputs.

## 1. Supply the phase relation, count its cost

Measure energy in units of the qubit gap. Use four outgoing slots in order $S_1,R,S_2,F$ for the first probe, initial reference, second probe and fresh replacement. The two probe tags independently select eigenstates of $X,Y,Z$ with signs $\pm1$. Initially choose both reference slots along $+X$. To prepare the matched replacement later, flip the phase of $F$ by $Z$ with probability $(1-c)/2$, where $c=\sqrt3/2$. That gives the R79 average $I/2+cX/2$ in the conventional common frame.

A sharp-energy source begins at level 4 with all four slots empty. For intended amplitudes $(a,b)$ in one slot, each pair $|n,0\rangle,|n-1,1\rangle$ for $1\le n\le4$ has the two-column rotation

```math
\begin{pmatrix} a&-\bar b\\ b&\bar a\end{pmatrix}.
```

Leave the singletons alone. There is enough energy before each slot. Each rotation commutes with total excitation. No tag register or private notebook is passed to a meter. Only the intended qubit slots are sent. For example, independent uniform tags can be made in two degenerate six-state registers by equal-amplitude rotations followed by copying the basis labels to isolated registers. Use the tags as controls, leave the labels untouched and trace the copies when scoring. The random phase flip can likewise use a prepared degenerate control. The initial purity of these cells is a resource.

At the end the joint ket for fixed labels is

```math
|\Psi\rangle=\sum_x \psi_x |x\rangle|4-|x|\rangle,\qquad
\psi_x=\prod_i (a_i,b_i)_{x_i} ,
```

where $|x|$ counts excitations. The remainder is never accessed again. For $N$ the output excitation count, tracing the remainder gives
$$
\mathcal T(|\psi\rangle\langle\psi|)
=\sum_k\Pi_k|\psi\rangle\langle\psi|\Pi_k
=\int_0^{2\pi}e^{-iN\phi}|\psi\rangle\langle\psi|e^{iN\phi}\frac{d\phi}{2\pi}.
$$
Here $\Pi_k$ projects onto count $k$. Every readout effect commuting with $N$ has exactly its original product-state expectation. This applies separately to every ordered transcript. Compose the conserving Kraus maps for a particular record, including a late random switch between reuse and swapping in $F$. Its squared effect commutes with $N$. Preparing a superposition within a given total-energy sector has no dependence on a global time origin. The construction specifies rotations within the sector. A clock that enacts those rotations and protects the notebook is another requirement.

For labels defined internally the same overall complex conjugation of preparations, gates and tests leaves these probabilities intact. An externally fixed sense of $+Y$ is not identified. The group averaging and relational description follow standard quantum reference-frame methods. [Bartlett, Rudolph and Spekkens](https://arxiv.org/abs/quant-ph/0610030)

### What independence means here

The emitted density matrix generally has correlations. A single common angle in the integral is a way to write it. Conditional on that angle the states factorize, and the probability of every allowed transcript is independent of the angle. No angle label has to be stored, communicated between meters or used to choose a gate. The switch acts after the first reading, without conditioning on the result. The reset experiment gives the same statistics as an independent replacement in the common frame. Following reset, separate interactions on the two pairs give independent records for each fixed label pair.

Requiring the **individual stationary marginals** of independently prepared slots to factorize literally would kill the effect. A single stationary qubit with a nondegenerate gap is diagonal. Independently averaging each slot's angle makes $+X$ and $-X$ indistinguishable and likewise for $Y$. The R79 six responses would then be impossible. One shared phase relation is physical. Its removal is testable. A source entangled with a reader, an accessible remainder, or any other common register used between the readings is outside this construction.

### The actual instrument

Take $q=\sqrt{3/32}$. Each meter has signs $s,r=\pm1$ and uses

```math
K_{sr}|i,j\rangle=\sum_{k=0}^1
\sqrt{\frac{1+s(-1)^k m}{4}}\,P_{ij,k}
(r e^{-is\pi/4})^i |k,i+j-k\rangle,
```

with $P_{00}=(1,0)$, $P_{11}=(0,1)$, $P_{01}=(\cos\alpha,\sin\alpha)$, $P_{10}=(\sin\alpha,\cos\alpha)$ and $m=q/\cos^2\alpha$. Omit zero terms. Use $\alpha=\pi/6$ then $\pi/4$. The first output qubit is spent and isolated. The second output qubit is the returned reference. Summing signs gives completeness, and each nonzero transition conserves energy.

The three responses are half-differences of means $s,sr,r$ on opposite $Z,Y,X$ probes. Hide the other probe's sign. All six responses are $q$. For the first signal at energy zero versus one, with the second signal averaged fairly, the difference $H$ in chances of a positive second sign is $q/4=0.07654655\ldots$ on reuse and zero on reset. These are conditional predictions of a quantum device.

## 2. How much of a source is actually necessary?

Count the number $D$ of consecutive integer energies spanning the **entire unseen complement** at the preparation cut. Fix the initial total energy. Degeneracies are allowed. Any discarded battery, controller or other body carrying energy is included. A mixture of different initial total energies would be a different assumption. This price concerns the output state available for invariant tests. It excludes the dimension of degenerate storage and the complexity of synthesis. For approximate or compressed preparations it allows joint rotations in a fixed sector and some output slots initially occupied.

Take $m\ge2$ equatorial slots. Local diagonal rotations encode their relative signs and axes. Before those rotations the exact target has count law $p_k=2^{-m}\binom{m}{k}$ and is a mixture of equal-amplitude count states $|D_m^k\rangle$ (Dicke states). Every count from zero to $m$ is possible. With fixed total energy the complement must span **$m+1$ levels**. The sequential source attains the requirement with total energy $m$.

For arbitrary $D$, the smallest worst-case difference in probabilities over all invariant binary tests is
$$
1-\max_a\sum_{k=a}^{a+D-1}p_k ,
$$
with zero weights outside the allowed counts. Test the omitted count subspace to get a lower bound. Retain the target sectors inside a maximizing window and renormalize for equality. A fixed-energy purification uses a different complementary energy for each retained count and a conserving rotation from a basis state in that sector. The maximizing interval is central by binomial symmetry and unimodality.

### Pair tests need much less

For the exact state of **every pair**, the sharp width is
$$
\boxed{D_{\rm pair}=1+\lceil\sqrt m\rceil .}
$$
If every pair has the correct four energy probabilities, the count $K$ has mean $\mu=m/2$ and variance $m/4$. On $a\le K\le b$, averaging $(K-a)(b-K)\ge0$ bounds the variance by $(\mu-a)(b-\mu)\le(b-a)^2/4$. This proves necessity.

For sufficiency put $d=\lceil\sqrt m\rceil$, $a=\lfloor(m-d)/2\rfloor$ and $b=a+d$. Use a distribution on $a,b$ with mean $\mu$. Its variance is $d^2/4$ or $(d^2-1)/4$ according to parity. In the latter case $d^2$ and $m$ have opposite parity, so this is still at least $m/4$. The two central integers bracketing $\mu$ give variance at most $1/4$. Interpolate the distributions to reach $m/4$. In each count sector use $|D_m^k\rangle$.

In a count state, the probabilities for $11,00$ are $k(k-1)$ and $(m-k)(m-k-1)$ divided by $m(m-1)$. Every entry in the middle pair block equals $k(m-k)/[m(m-1)]$ by counting strings of the remaining slots. The first two moments make all these entries $1/4$. Local phase rotations give every equatorial label. The standard two-qubit count-state reduction can also be compared with [this explicit calculation](https://arxiv.org/pdf/1306.6860#page=10).

| Equatorial slots | Every pair exact | All invariant tests within 0.01 | All invariant tests exact |
|---:|---:|---:|---:|
| 4 | 3 | 5 | 5 |
| 16 | 5 | 11 | 17 |
| 128 | 13 | 30 | 129 |
| 1000 | 33 | 82 | 1001 |

The width of this calibration source is different from the width of the reference passed between readers. That reference is always a single two-level system in the experiment below.

## 3. One product of signs sees what every triple misses

Work with four equatorial slots, before the spare is partially dephased. For the audit subset select $+X$ in both probes or undo local equatorial tags in the scores. Use
$$
\rho_{\rm odd}=(|D_4^1\rangle\langle D_4^1|+|D_4^3\rangle\langle D_4^3|)/2 .
$$
At fixed total energy three this uses complementary levels 2 and 0. A conserving unitary can prepare its purification from, for instance, a filled output slot and a remainder at level 2. Every three-slot reduction has count weights $(1,3,3,1)/8$ with the symmetric state within each sector. That is precisely the honest triple. Consequently every record on reuse, which acts only on $S_1,R,S_2$, is identical. On reset even the full single-meter statistics coincide.

Now on reset score $C=\mathbb E[r_1r_2]$. For fair independent $X$ signs $\sigma_i$ selected locally after source preparation, multiply by $\sigma_1\sigma_2$ before averaging. This gives the same value. For the honest source $C=q^2=3/32$. For the substitute it vanishes. Indeed the local observable of $r$ is an exchange between $|01\rangle$ and $|10\rangle$ with coefficient $\sin(2\alpha)/\sqrt2$. The spare phase damping contributes another $c$ to the second measurement. The product observable $O$ is therefore $3/8$ times the tensor of the two exchanges. It acts only at total count 2, absent in the substitute. Four of the six strings there have one excitation in each pair. Thus
$$
|C|\le 3p_2/8,\qquad
\langle D_4^2|O|D_4^2\rangle=1/4.
$$
Here $p_k$ denotes the actual total count law. This argument needs the calibrated product observable, including the late reset switch. It allows arbitrary input states in the indicated charge sectors. A hidden detector communication path can spoil the test.

### A direct lower bound with errors

On separate, randomly selected launches before local tags or damping, omit one uniformly random slot and measure the energy count of the other three. Write $T_j$ for its law. Counting the omitted excitation gives
$$
T_j=\frac{4-j}{4}p_j+\frac{j+1}{4}p_{j+1}.
$$
In particular
$$
p_0=T_0-T_1/3+p_2/6,\qquad
p_4=T_3-T_2/3+p_2/6 .
$$
If $T_0,T_3\ge0.115$, $T_1,T_2\le0.385$ and $|C|\ge0.08$, both $p_0,p_4\ge1/45$. Hence **five complementary energy levels are necessary** even with these tolerances. Use simultaneous bounds on the underlying quantities after accounting for the calibration errors of the product observable and for sampling. The five-level construction needs no approximation. The conclusion concerns support width, independent of how many states are occupied between the endpoints.

### How to identify the emitted density matrix

Check also the six two-slot antisymmetric projectors $(I-\mathrm{SWAP})/2$ with all equatorial phases aligned, and sum their probabilities to get $S$. At zero every transposition acts trivially on the support. For a stationary state the result must then be a mixture of symmetric count states. It follows that $C=p_2/4$. Together with the $T_j$ recurrence this fixes all five probabilities. If the values match the honest predictions exactly this identifies the whole emitted four-qubit state. It does not identify the state of the unseen complement.

For a quantitative statement let $e=\max_j|T_j-\binom3j/8|$ and $t=|C-3/32|$. Then the trace distance to the honest four-slot state is at most

```math
\min\{1,\ 5\sqrt{S/2}+8e/3+16t/3\}.
```

To see this, the sum of the six antisymmetric projectors is $3I-J^2/2$ for collective spin $`J=\sum_i\boldsymbol{\sigma}_i/2`$. The spin-two subspace is the symmetric subspace. The other spin values are one and zero, so at most $S/2$ weight lies outside it. Replace each stationary block by its symmetric pure state with the same count probability. By the trace-distance bound to a pure state and Cauchy–Schwarz, this costs at most $r=\sqrt{S/2}$. Equivalently, decompose each block into pure states and use the pure overlap identity for each term.

The replacement leaves $T$ unchanged. Its change in $C$ is at most $`2\|O\|r=3r/4`$. Thus $|p_2-3/8|\le4t+3r$. Besides the two endpoint equations above, $p_1=4T_1/3-2p_2/3$ and $p_3=4T_2/3-2p_2/3$. The total variation of the count law relative to the target is bounded by $8e/3+4|p_2-3/8|/3$. Add the initial distance $r$ to conclude. This bound can become uninformative for appreciable errors.

## 4. A stronger failure if the source is untrusted

The previous substitute needed no change of meter. Here allow a different instrument and a source whose labelled preparations have correlations exceeding the common-angle model. Start with $|D_4^2\rangle$. For $X,Y$ signs apply the ordinary local relative phases. For a $Z$ probe, swap in the proper energy eigenstate from separately prepared stock. One may use a pair of complementary energies so that this stock always adds one excitation per probe. The old slot and unused stock are isolated. This is a counterexample to inferring preparation independence from scores. It is outside the four-slot width comparison when this extra stock is used.

Every equatorial pair has middle exchange entry $1/3$ instead of $1/4$. At the first meter use the original coupling, then flip $r_1$ privately with probability $1/8$. This multiplies the transverse response by $3/4$ and leaves the unconditioned return unchanged. Its ground probabilities on $Z$ probes are still $5/8,3/8$.

At the second meter let the diagonal entries of effect $s,r$ on signal and reference basis $i,j$ be
$$
\frac{1+s(q(-1)^i+\tau(-1)^j)}4.
$$
The only off-diagonal entry above the diagonal is $r\kappa(1-is)/4$ between $01$ and $10$ where $i$ in this complex expression is the imaginary unit. Put $\kappa=3q/(2c)$ and take $\tau=0$ or $\tau=q$. These invariant effects sum to identity. The endpoint constraint is $q+\tau\le1$ and the central positivity condition is $(q-\tau)^2+2\kappa^2\le1$. Even the larger left side is only $21/32$.

After averaging the first meter's outcomes, the signal-reference exchange relevant to the second probe becomes $c/3$. In the first Kraus sum the opposite $r_1$ terms kill off-diagonal first-input entries. The two fixed first-input channels both multiply the surviving reference exchange by $c$. On reset the spare is damped by $c$ instead. Thus both transverse responses are $2\kappa c/3=q$. The energy response is $q$ and the first input's trace is $H=\tau/4$.

| Source and meter | Six responses | $H$ on reuse | $C$ on reset for $+X,+X$ | $\mathbb E[s_1s_2]$ on that reset |
|---|---:|---:|---:|---:|
| Honest source | 0.306186 | 0.076547 | 0.093750 | 0 |
| Odd count substitute on equators | 0.306186 | 0.076547 | 0 | 0 |
| Count two, $\tau=q$ | 0.306186 | 0.076547 | 0.140625 | −0.083333 |
| Count two, $\tau=0$ | 0.306186 | 0 | 0.140625 | −0.041667 |

For the odd-count row the exact width-three construction concerns the four equators. To compare all settings one can apply the same local $Z$ substitutions with the extra stock counted. For count two, each pair of distinct slot energies has signed product $-1/3$. On reset the two signed observables on the two disjoint pairs are $q Z_1+(q/3)Z_R$ and $q Z_2+\tau Z_F$, giving the last column. This test distinguishes the stated countermodels. It is not a proof against arbitrary uncalibrated detectors.

**What the comparison rules out.** Agreement on the marginal scores and even the predicted conditional trace can coexist with a wrong source. Merely seeing the trace disappear does not isolate a failure of the dynamics either. The experiment should reserve the cross-products and source checks before evaluating the claim. The state certification in section 3 assumes a protected choice of audit, known local phase rotations and a calibrated product observable. No internal experiment in this analysis distinguishes a common overall time phase.

## 5. What is checked

Run **python -B check.py** with NumPy. The [output](results.txt) records sector-preserving preparation, 648 complete transcript comparisons, both countermodels, the product observable, 300 perturbed stationary sources and the rational pair-width calculations through 1,000 slots. The four-slot comparisons use floating point matrices. No laboratory data appear here.

Run **lean -j4 -DwarningAsError=true Source.lean** in the R80 Mathlib environment. [Lean](Source.lean) covers 16 scalar statements including the variance-width bound, triple inversion, endpoint margins, exact extraction of the distribution, perturbation algebra and the counterfeit constants. The quantum reduction, shell construction and stationary state certification require the written arguments. This study supplies a conserving preparation protocol. It assumes a choice of gates, physical memory and an initial condition. It does not derive those resources from boundedness.
