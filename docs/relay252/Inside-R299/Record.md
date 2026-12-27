[Reading edition](../README.md) · [R299 overview](../R299.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R299/Record.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R299/index.html)

# How much of an apparently irreversible event can the device itself remember?

Daniel John Murray · Bounded Observer · R299 · 27 December 2026 UTC

[Guide](README.md) · [Interactive experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R299/index.html) · [Lean](../../../papers/relay-2026-12-28/Inside-R299/Record.lean) · [Examples](../../../papers/relay-2026-12-28/Inside-R299/record.py) · [Results](../../../papers/relay-2026-12-28/Inside-R299/record.txt)

Imagine a sealed device that takes a qubit, removes its interference in a specified basis and gives it back. Repeat this with three incoming qubits. From outside, even the best coordinated experiment using the returned signals may see precisely three fresh acts of dephasing. Can an observer inside the device recover which three bits went through?

**With four internal states, the best possible chance of recovering all three uniformly random bits while returning them correctly is one in four.** With eight internal states the device can keep the whole word. With four states used for four bits, exact dephasing leaves the device itself no better than a blind guess, one in sixteen. There is an exact tradeoff if a small deviation from fresh dephasing is allowed.

This is a statement about two kinds of access in a quantum model. It does not equate dephasing with a conscious observation. The incoming systems, the external experimenter and the preparation of the device are explicit parts of the problem.

## 1. Two experiments on the same fixed device

Let the signal have $d\ge2$ basis states. A run consists of $N\ge1$ calls. Write $K=d^N$. The device has $D$ active private dimensions $E$, starts in $\rho$ independently of the inputs and applies the same unitary on the current signal and $E$ at every call. A purification $R$ of $\rho$ never interacts. A new run starts from the stipulated state. There is no internal reset between calls. Fresh signals and all laboratory instruments are supplied by the experimenter. This definition counts every hidden control that participates in the device.

**Channel experiment.** The target is fresh basis dephasing $\Delta(A)=\sum_j P_j A P_j$ each time, with $P_j=|j\rangle\langle j|$. The tester can retain outputs and references, intervene adaptively and finally ask any binary question. Let $\epsilon_{\rm act}$ be the largest absolute difference in event probability from the ideal experiment. The tester has no private-memory access.

**Record experiment.** Supply a uniformly random basis word $w$. At the end, a decoder measures $E$ alone and guesses the whole word. No reference, returned signal, external copy or advance information is supplied to the decoder. Score one only if the guess is right **and** all the returned signals pass a separate test for that same word. Denote the best success probability by $P$. Without the return check a swap could place the signal in the memory while changing the output. With exact dephasing the check is automatic.

An upper limit $\epsilon$ on $\epsilon_{\rm act}$ refers to the same device and initialization. No hidden flag tells the device which experiment is running.

## 2. Sharp finite result

Write $a=D/K$ and $`b=\mathrm{rank}\,\rho`$. Every such device satisfies

```math
 \epsilon_{\rm act}\ge\max(0,1-Db/K),\qquad
 P\le\min\{1,\ a\min(1,a+\epsilon_{\rm act})\}.
```

For $D=d^k$, $0\le k\le N$, the minimum possible error and the largest achievable score at each feasible tolerance are

$$
 \epsilon_{\min}=\max(0,1-D^2/K),\qquad
 P_{\max}(\epsilon)=a\min(1,a+\epsilon)\quad(\epsilon\ge\epsilon_{\min}).
$$

For $D\ge K$ a pure cyclic register attains $P=1$ and zero error. Between powers of $d$ the inequalities still hold. We do not assert attainment there. [Mixed](Mixed.md) gives additional exact cases and a rounding obstruction.

| Binary calls | Active states | Minimum error | Best whole word at that error |
|---:|---:|---:|---:|
| 2 | 2 | 0 | 1/4 |
| 3 | 2 | 1/2 | 3/16 |
| 3 | 4 | 0 | 1/4 |
| 3 | 8 | 0 | 1 |
| 4 | 4 | 0 | 1/16 |
| 4 | 8 | 0 | 1/4 |

Counting a purifying system changes the resource statement. Exact service requires $Db\ge K$. The construction can attain $Db=K$ whenever $D=d^k$ lies between $\sqrt K$ and $K$. In that case the joint system can distinguish all the word states. The decoding score above is for active memory alone.

## 3. Why the bound holds

Prepare every input in the equal superposition and retain all outputs. Fresh dephasing produces $I/K$. The actual signal state $\sigma$ has rank at most $Db$ by purification. Its support test yields the first bound.

Let $p$ be the largest eigenvalue of $\rho$. The component starting in a corresponding pure private eigenstate contributes a positive operator of trace $p$ and rank at most $D$ to $\sigma$. The support of that component has probability at least $p$ in the device experiment and at most $D/K$ in the ideal one. Therefore $p\le a+\epsilon_{\rm act}$. This argument holds even for devices that disturb basis inputs.

In the second experiment, condition on all returned signals having the right labels. Before normalization the private state for word $w$ is $A_w\rho A_w^\dagger$, with $A_w$ the word-to-same-word block of the joint unitary. It is a contraction. Hence $A_w\rho A_w^\dagger\preceq pI$. For decoder effects $M_w$ summing to identity,

```math
 P=\frac1K\sum_w\mathrm{tr}(M_w A_w\rho A_w^\dagger)
 \le\frac{p}{K}\sum_w\mathrm{tr}\, M_w=ap
```

for an optimal decoder. Combining the inequalities proves the converse.

**Formal interface.** In [Record.lean](../../../papers/relay-2026-12-28/Inside-R299/Record.lean), the theorem `record_converse` takes $XX^\dagger=\sigma$ and $YY^\dagger$ equal to the weighted component above. The matrix $M$ in that theorem is a positive slack of trace at most $\epsilon$, with $\sigma\preceq I/K+M$. One may use the positive part of $\sigma-I/K$ because the probe is allowed and the trace distance from $I/K$ is the sum of the positive eigenvalue differences. The factors $F_w$ satisfy $M_w=F_w^\dagger F_w$. Lean proves the rank and scoring inequalities from this matrix interface, including the spectral support bound. The translation from an arbitrary experiment to these matrices is given here.

## 4. One repeated interaction attains the boundary

First suppose $1\le k\le N$. Use $k$ private cells of dimension $d$ in a cyclic queue. For every call, if the signal basis index is $x$, apply $X^x F$ on the first cell and rotate it to the back. Here $X|j\rangle=|j+1\bmod d\rangle$ and $F_{uv}=e^{2\pi i uv/d}/\sqrt d$, with the imaginary unit understood in the exponential. The signal is the coherent control and stays in its basis state on basis inputs. This fixed gate has no external setting schedule. It can be the exponential of a static Hermitian matrix for the contact duration. This does not give a local apparatus implementing that matrix.

Set $l=\min(k,N-k)$, $H=d^l$, $J=K/(DH)\ge1$. Exactly the first $l$ cells are visited at least twice. If cell $i$ receives $n_i$ visits, prepare it in $F^{-n_i}|h_i\rangle$. The first $l$ digits of $h$ vary, the rest are zero. The mixed state has probabilities $p_h$ on these $H$ orthogonal seeds. Preparation can depend on the fixed horizon. There is no random redraw of $h$ within a run.

**First, an ideal comparison ensemble.** Uniform $h$ makes the first $l$ cells maximally mixed. Up to the first $k+l$ calls each mixed cell is used twice and each remaining cell once. For the two visits the conditional product is $X^y F X^x F=X^yZ^xF^2$, with $Z|j\rangle=e^{2\pi i j/d}|j\rangle$. These products are trace-orthogonal for distinct input pairs. A once-used pure cell returns the input index in its private basis. Consequently the purified word vectors are orthogonal. Tracing these vectors out removes exactly the cross-word terms in any coherent adaptive experiment, as proved in [Mixed](Mixed.md).

For the remaining $N-k-l$ calls average independent phase shifts $Z^j$ on each outgoing signal. This supplies precisely fresh dephasing on those calls. Projecting the output onto its diagonal leaves each private block unitarily conjugated, with unchanged partial trace on the laboratory, including any earlier correlations. Induction gives the ideal tester law. The $J$ possible phase lists and uniform $h$ are a mathematical decomposition of the **ideal** experiment. The actual machine applies none of those extra phase shifts.

**Then bias the preparation.** The actual law draws $h$ with distribution $p_h$ and uses the zero extra phase list. The ideal comparison gives each pair of seed and list probability $1/(HJ)=a$. No adaptive event can separate those two mixtures by more than

$$
 1-\sum_h\min(p_h,a).
$$

Indeed, condition on the shared part of the two probability laws. On that part even a tester retaining a quantum reference sees identical actions.

Put $p_0=\min(1,a+\epsilon)$ and distribute the remainder equally over the other seeds. For $H>1$ each other weight is at most $a$ precisely because $\epsilon\ge1-Ha=\epsilon_{\min}$. For $H=1$ use the single seed. Thus the expression above is $p_0-a\le\epsilon$. Also $p_0\ge1/H$ and it is the largest weight. The eigenstate probe proves the reverse bound, so the actual error is exactly $p_0-a$. With $k=0$, identity service has the same formula by averaging phase lists on all $N$ calls. No memory is required beyond dimension one.

**Decoding.** After all visits on a cell the product is a shift times a diagonal phase times $F^{n_i}$. Its action on the chosen seed yields a computational basis state up to phase. For fixed $h=0$ every final cell label is reachable because its last input acts by a free shift. Thus all $D$ private basis labels are reachable. Assign one distinct word with seed zero to each label. Measure in that basis and output the assigned word. The score from seed zero alone is $Dp_0/K$. All output labels are correct. The converse proves optimality.

No intervention is needed to witness the channel error of this device. In the all-superposition probe the $D$-dimensional contributions for distinct seeds are mutually orthogonal and each is flat on its support. To see this, process the first $k+l$ calls. Uniform single-visit inputs depolarize the once-used pure cells. On each twice-used cell uniform independent input digits average the complete shift and phase family, which acts as the completely depolarizing map, also on off-diagonal seed operators. Later averages are unital and preserve this property. Therefore the reduced private channel on the seed subspace takes $|h\rangle\langle h'|$ to $\delta_{hh'}I/D$. Expanding the joint output in the private basis gives $D H$ orthogonal signal vectors of equal norm before the probability weights. The nonzero spectrum of the probe consists of $p_h/D$ repeated $D$ times for each positive weight. This also verifies the error formula directly.

## 5. A two-copy check without learning the device's eigenvectors

Let $M=\min(K,D^2)$ with $`D<M`$. The largest $D$ eigenvalues of the probe state $\sigma$ have total weight $v\ge p\ge P/a$ by the support test. Since the rank is at most $M$, summing squares separately on these $D$ entries and the remaining $M-D$ entries gives

```math
 \mathrm{tr}\,\sigma^2\ge
 \frac{u^2}{D}+\frac{(1-u)^2}{M-D},
 \qquad u=\max(D/M,P/a).
```

The right hand side increases for $u\ge D/M$. The register construction with one heavy seed and a flat remainder attains this purity at its optimal score. The case $M=D$ gives the elementary lower bound $1/D$.

In particular take three qubits and four active private states. If the whole-word joint success is at least $3/8$, then the output purity on the equal-superposition probe is at least $5/32$. Ideal dephasing gives $1/8$. The mean sign of a swap measurement on two independently prepared probe outputs equals the purity by expanding the swap in a product basis.

As a prospective test, choose the higher-purity alternative above a mean sign of $9/64$. Under either specified hypothesis the error is at most $\exp(-n/8192)$ for $n$ independent pairs, by the bounded-sum inequality for signs in $[-1,1]$. At $60000$ pairs this is below $0.001$. This is a consequence of a population-level record guarantee. Certifying that guarantee or the dimension cap needs separate evidence. Resetting the device to the stipulated state between trials matters. A shared hidden seed across two preparations can bias the swap test. There are no hardware data in this calculation.

## 6. Where the information goes

Now assume only that every basis word is returned unchanged. No exact dephasing assumption is needed. Use independent uniform letters $X_1,\ldots,X_N$. Let $E_t$ denote the private register after $t$ letters and $R$ its untouched purifying reference. Entropies below use base two and the average over the random input words. Define

$$
 L_t=\sum_{j=1}^t I(X_j:E_j),\qquad
 h_t=S(\sigma_t),\qquad
 C_t=2S(\rho)-I(E_t:R).
$$

Here $I$ denotes quantum mutual information. For a classical label and a quantum register it equals the Holevo information. This quantity bounds accessible classical information. In general a single measurement need not attain it. The state $\sigma_t$ is the retained output of the all-superposition probe through time $t$.

**Exact balance**

$$
 h_t=L_t+C_t,\qquad
 L_t=I(X_1\cdots X_t:E_t),\qquad
 C_t=I(X_1\cdots X_t:R\mid E_t).
$$

All three quantities are nondecreasing from zero. The information associated with $C_t$ is available in correlations with the purification. The marginal on $R$ alone is unchanged for every input.

**Proof.** On each reachable private support, conditioning on the new label applies an isometry, since there is no probability of returning a different label. The same is true on the span of earlier reachable supports. Thus

$$
 I(X_j:E_j)=S(E_j)-S(E_{j-1}).
$$

Summing gives $L_t=S(E_t)-S(\rho)$. Conditioning on the full word leaves private entropy $S(\rho)$, proving the second equality. Each conditional $E_tR$ state is pure. Its mixture is exactly the reduced state obtained by tracing the returned signals out of the coherent probe. Hence $h_t=S(E_t R)=I(X_1\cdots X_t:E_tR)$. Subtracting $L_t$ and using the chain rule gives the stated $C_t$. The marginal entropy of $R$ equals $S(\rho)$, giving the displayed expression as a **decrease** in $I(E_t:R)$ from its initial value.

The increment of $h_t$ is $I(X_t:E_tR)$ by the same conditional-isometry argument. It dominates the increment of $L_t$ by data processing. This proves monotonicity of $C_t$ as well. The arrow in this statement comes from independent new letters, unchanged basis outputs and retention of earlier signals outside the device. It is compatible with global unitary reversibility. Feeding back old signals, resetting the register, or dropping the label-preservation condition changes the inference.

**Tight bound.** Put $B=\log_2 D$. Subadditivity gives $h_t\le S(E_t)+S(\rho)$. Consequently

$$
 0\le L_t\le\min(h_t,2B-h_t),\qquad
 h_t\le\min(t\log_2 d,2B).
$$

For $D=d^k$ and a fixed horizon $N$ the upper envelope is attained at every allowed final $h_N$. For $h_N\le\min(B,\log_2 K)$ use a pure initial memory, so $C_N=0$. Vary the fixed controlled unitaries continuously from identity to the cyclic gate above with a pure seed. At the latter endpoint $S(E_N)=\min(B,\log_2 K)$ by uniform shifts on the visited cells. For $k>N$ choose the first $N$ visited cells in $F^\dagger|0\rangle$. Continuity supplies every intermediate entropy. For $B\le h_N\le \min(2B,\log_2 K)$ use the register construction and continuously vary the initial seed entropy from zero to $\log_2 H$. The final private register is maximally mixed and independent of $R$. Thus $h_N=B+S(\rho)$ and $L_N=B-S(\rho)$. The lower envelope $L_N=0$ is attainable throughout as well. Use the maximally mixed register and vary the controlled unitaries from identity to the cyclic gate. A cell visited once produces one digit of joint entropy with the reference and a cell visited twice produces two. The endpoint is $\min(2B,\log_2 K)$.

**A record that is readable now.** Suppose exact dephasing is supplied and at certain agreed calls the current basis label can be recovered perfectly from the active memory alone, for every prefix. Each such call contributes $\log_2 d$ to $L_N$ even if the observer never actually reads it. For $D=d^k$ with $k\le N\le 2k$, at most $2k-N$ calls can have this property. The queue attains the count with its singly visited pure cells. Their labels remain individually readable. A device required to make every new letter immediately readable therefore needs $D\ge K$, even if no one explicitly asked it to keep the old letters. Equivalently, two words differing at their last different position become perfectly distinguishable at that position and remain so under the common subsequent isometries.

## 7. Relation to prior work and to the programme

The distinction between dephasing and a readable pointer has a substantial literature. [Zwolak, Quan and Zurek](https://arxiv.org/abs/0911.4307) study information acquisition in imperfect environments. [Guryanova, Friis and Huber](https://arxiv.org/abs/1805.11899) analyze faithful pointer correlations and rank requirements. [Boes and colleagues](https://arxiv.org/abs/1804.03027) give the orthogonal-unitary method underlying the mixed-memory saving. The applied dimension constraint is related to [deterministic dense coding](https://arxiv.org/abs/quant-ph/0512169).

[Douglas, especially Proposition 7.2](https://arxiv.org/pdf/2609.18267#page=12) studies closed repeated channels against adaptive users, gives a general asymptotic dimension and entropy region and describes an exact qubit construction with a counted clock. The present finite problem adds a separate decoder of the internal register, a joint requirement to return the inputs correctly, and a finite error allowance. The shift with a Fourier transform realizes the different visits by one repeated unitary. The treatment here claims neither invention of dephasing by mixed registers nor priority for its asymptotic cost.

R298 separates coherent recurrences from apparent irreversible population changes. Here the same signal can instead be returned to a testing laboratory, along with every later output. The other papers compare this with [a passive binary test](Sectors.md), [vacuum decay](Escape.md) and [full dephasing under intervention](Mixed.md).

This analysis assumes a calibrated basis, signal boundaries, new independent inputs, and control of the inspection protocol. A physically closed account of the source of those inputs and the fate of the records remains a further requirement. In particular the monotonicity proved here cannot on its own explain the cosmological arrow of time, biological self-maintenance or subjective experience.
