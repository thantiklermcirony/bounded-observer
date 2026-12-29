# Can an observer detect exchange with a hidden system?

**Daniel John Murray · Bounded Observer R404 · 30 December 2026 · Working mathematical result**

[General bound](Arc.md) · [Local inputs](Port.md) · [Synthetic checks](charge.py) · [Results](charge.txt)

A device may change a phase while keeping its visible charge fixed. It may also transfer charge to an unseen part while conserving the total. A short experiment can separate these possibilities under stated controls. In a two-step example both classes can produce a final answer that is certainly wrong. The lowest possible mean error in the local test is **one half** if the visible charge is separately preserved. One device with exchange gives **0.421433** using the same pulse twice.

## 1. A finite experiment within a single total charge

Assign each qubit charge $Q=(I+Y)/2$ with $Y$ the Pauli matrix. The proposed real rotation $`U=\cos\phi\,I-i\sin\phi\,Y`$ commutes with $Q$. The example takes $\cos\phi=1/\sqrt3$. Write $s=(|01\rangle-|10\rangle)/\sqrt2$ for the singlet and $s_j=(U^j\otimes I)s$. Each has total charge one. Indeed the singlet is antisymmetric in any common orthonormal basis up to phase, so exactly one member has charge one.

Use four matched qubits $A,R,P,S$. Launch the device's visible qubit $A$ paired with its isolated reference $R$ in $s$. The spare pair $P,S$ starts in another independent singlet. The device acts on $A$ and hidden memory $H$. The same operation acts in every round. A time-dependent rule is allowed if its internal clock is included in $H$. Here the evolution is lossless.

* **Local trial.** Choose $t$ uniformly from $0,\ldots,N-1$ independently of the device. After $t$ ordinary rounds exchange $A$ with $P$. Keep the displaced qubit away from the device. Apply one more round and test $A,S$ against $s_1$. Let $p_t$ be the probability of the orthogonal outcome and $p$ its mean over requested ages.
* **Endpoint trial.** Leave the launch pair untouched by exchanges. After $N$ rounds test $A,R$ against $s_N$. Write $q_N$ for the probability of the orthogonal outcome.

Both trials begin with the same hidden preparation, independent of the two pairs. A swap of equal charges commutes with their sum. Each singlet can be prepared from a product of opposite charge eigenstates by a unitary within the charge-one sector. Its target projector can be read with a degenerate two-state pointer by flipping the pointer on the orthogonal subspace. No phase coherence between different total charges is required. With a charge-invariant input and operations preserving total charge, every isolated qubit marginal commutes with its charge by partial trace. Thus such resources alone cannot prepare the individual real rays of [Port](Port.md) on a bare qubit.

For the two-round experiment, reserve a neutral trial register, an independent fair age bit, a pointer and a three-position neutral clock. At position zero, exchange for age-zero trials, apply the pulse and copy the age-zero answer if requested. At position one, exchange for age-one trials, apply the pulse and copy the age-one or endpoint answer as requested. On age-zero trials the second pulse leaves the old pointer isolated. Each stage is a controlled unitary $G_j$ commuting with total charge. A single finite step operator
$$
 F=\sum_{j=0}^2 |j+1\bmod 3\rangle\langle j|\otimes G_j,\qquad G_2=I,
$$
implements this schedule. The record is available at position two. A logarithm chosen separately in each total charge sector gives a time-independent Hamiltonian for this step at a specified interval. This construction supplies neither a preferred interval nor a locality bound on that Hamiltonian. Repeated independent trials require new preparations and record storage.

The apparatus must isolate the two references, carry out a calibrated exchange, and prevent the age and trial controls from reaching the device by any other route. Its pulses must have the same action for both schedules. An extra wire announcing the trial type would invalidate the inference. An unknown common rotation of a pair leaves the singlet unchanged up to phase. The apparatus therefore needs a calibrated **relative** reference. The assignment of $Q$ is a model assumption. Identifying this conserved quantity with a particular physical charge or energy would need additional evidence.

## 2. Exact range when the visible charge is fixed

Assume the evolution preserves the two visible charge sectors separately. Allow arbitrary hidden memory, including timekeeping, and purify any mixed launch by an untouched auxiliary system. After removing the proposed visible phase the step has the form
$$
 P_+\otimes W_+ + P_-\otimes W_-
$$
where $P_\pm$ are the two charge projectors and $W_\pm$ are hidden isometries. They may act differently in different rounds. No hidden dimension enters the bound.

**Theorem.** For $N\ge1$ and $z=\arcsin\sqrt{q_N}\in[0,\pi/2]$, the full allowed interval of mean local errors is

```math
 \boxed{\sin^2(z/N)\le p\le \cos^2(z_*/N)},\qquad
 z_*=\begin{cases}z&N\ \text{even},\\ \pi/2-z&N\ \text{odd}.\end{cases}
```

In particular $`q_N\le\sin^2(\min\{\pi/2,N\arcsin\sqrt p\})`$. The endpoint probability and local error are defined on separate launches.

**Proof.** In a frame with the proposed phases removed, the singlet's two terms carry unit hidden vectors $a_t,b_t$ starting equal. They advance by $W_+,W_-$ respectively. Let $`D(a,b)=\arccos\mathrm{Re}\,\langle a,b\rangle`$ be the ordinary angle on the real unit sphere of the complex Hilbert space. Inner products are preserved within each isometry. Then

```math
 q_t=\|a_t-b_t\|^2/4=\sin^2(D(a_t,b_t)/2).
```

The hidden marginal after exchange is the equal mixture of the two hidden rays. Hence

```math
 p_t=\frac18\big(\|(W_+-W_-)a_t\|^2+\|(W_+-W_-)b_t\|^2\big).
```

The triangle inequality through either $W_+b_t$ or $W_-a_t$ gives
$$
 \frac{D(a_{t+1},b_{t+1})}2
 \le\frac{D(a_t,b_t)}2+\arcsin\sqrt{p_t}.
$$
Indeed the smaller single-ray discrepancy is at most their mean, and a unit-vector chord of length $d$ subtends half-angle $\arcsin(d/2)$.

Sum and, if necessary, decrease the nonnegative angles $\arcsin\sqrt{p_t}$ until their total is $z$. This can only decrease the sum of squared sines. For any two remaining angles $x,y$,
$$
 \sin^2 x+\sin^2 y-2\sin^2((x+y)/2)=\cos(x+y)(1-\cos(x-y))\ge0
$$
because $x+y\le z\le\pi/2$. Averaging the largest and smallest repeatedly converges to equal angles, proving the lower bound. Multiplying the second sector by $-1$ at each step replaces $p$ by $1-p$ and replaces $b_N$ by $(-1)^N b_N$. Applying the lower bound again gives the upper bound.

A constant extra rotation by $z/N$ gives the lower endpoint with no hidden memory. Apply the sector sign change to the lower-endpoint device for $`z_*`$ to attain the upper endpoint at the original $q_N$. A hidden, conserved, neutral flag selecting between these devices realizes every intermediate $p$ while preserving $q_N$. This proves sufficiency as well as necessity.

## 3. A charge-preserving pulse outside that range

Use hidden space consisting of a scalar $|0\rangle$ and a vector with basis $|1\rangle,|2\rangle,|3\rangle$. Define two isometries with orthogonal ranges,
$$
 L\psi=\psi\otimes|0\rangle,\qquad
 \Omega\psi=\frac1{\sqrt3}\sum_{j=1}^3 \sigma_j\psi\otimes|j\rangle
$$
for $\sigma_j=X,Y,Z$. Rotate these copies through $\epsilon$ by
$$
 V=I+(\cos\epsilon-1)(LL^\dagger+\Omega\Omega^\dagger)
 +\sin\epsilon(\Omega L^\dagger-L\Omega^\dagger).
$$
Leave the other states unchanged. Let $D_U$ fix the scalar and act on the vector by the coefficients of $U\sigma_j U^\dagger$ in the Pauli basis. The physical pulse is $W=(U\otimes D_U)V$.

Both $L$ and $\Omega$ intertwine a qubit rotation with the simultaneous qubit and vector rotations. For $\Omega$ this follows by orthogonality of the real coefficient matrix under conjugation. Thus $V$ commutes with all simultaneous rotations. In particular $W$ conserves $Q_A+J_y$, with hidden generator $J_y=i(|1\rangle\langle3|-|3\rangle\langle1|)$. It exchanges visible and hidden charge for the pulses used here. The initial hidden scalar has charge zero. With all four qubits the trial stays in the sector of total charge two. The [script](charge.py) checks the commutators and the charge sector before and after exchange and evolution.

After angle $x$ has accumulated, the scalar and vector parts of the launch have amplitudes $\cos x$ and $\sin x$. The vector part puts the visible pair into three orthogonal Bell directions, each perpendicular to the target. The hidden marginal is $`\cos^2x\,|0\rangle\langle0|+\sin^2x\,I_{\rm vec}/3`$. In the frame removing the proposed rotation the singlet-to-singlet amplitude on the replacement trial is the hidden operator $`\mathrm{Tr}_A V/2`$. This follows by tracing a maximally mixed qubit. It equals $\cos\epsilon$ on the scalar and $(2+\cos\epsilon)/3$ on the vector, since $\mathrm{Tr}(\sigma_i\sigma_j)/2$ equals one for $i=j$ and zero otherwise. The hidden rotation preserves these norms. Consequently

```math
 q_{t+1}=\sin^2(x+\epsilon),\qquad
 p_t=\cos^2 x\,\sin^2\epsilon+
 \sin^2 x\,\left[1-\left(\frac{2+\cos\epsilon}{3}\right)^2\right].
```

These are the attainable costs used in the [general bound](Arc.md).

Taking $N=2$ and $\epsilon=\pi/4$ in both pulses gives
$$
 p_0=\tfrac12,\quad p_1=\tfrac12-\tfrac{\sqrt2}9,\quad
 p=\tfrac12-\tfrac{\sqrt2}{18},\quad q_2=1 .
$$
Separate conservation would imply $q_2\le4p(1-p)=79/81$. The gap is $2/81$. At $q_2=1$ the mean local error misses the separate-conservation minimum by $\sqrt2/18$.

Allowing a programmed first angle $x$ and second angle $\pi/2-x$ gives $p=(1-4u^2/9-4u^3/9+8u^4/9)/2$ with $u=\sin x$. Its minimum on $[0,1]$ occurs at $u=(3+\sqrt{73})/16$, giving $p=0.421293822$ to nine decimal places. The simpler identical-pulse protocol below needs no programmed change in angle.

## 4. A finite rejection rule

This is a proposed experiment. All [checks](charge.txt) are synthetic. Assume independent identically distributed launches within each arm. Require that residual preparation, sampling and readout errors shift each observed Bernoulli mean from the corresponding ideal mean by at most $0.001$ in absolute probability. This is an external calibration requirement. It does not follow from the observed counts. There is no postselection. If a device loses trials or sends test information through a hidden route, the stated lossless comparison requires a new justification.

Use 3,500 local launches with a fresh fair age bit and 3,500 endpoint launches. **Reject the separate-charge model only if both counts hold.**

* At most 1,540 local trials return the orthogonal answer.
* At least 3,490 endpoint trials return the orthogonal answer.

Let $B(k,u)$ be the probability of at most $k$ events in 3,500 independent trials of rate $u$. Under separate conservation, either $p\ge0.46$ or $q_2\le4(0.46)(0.54)=0.9936$. In the first case the rejection probability is at most $B(1540,0.459)$. In the second case it is at most $B(10,0.0054)$ by counting endpoint answers **along** the target. The larger bound is below **0.019054**. This is a maximum because both counts must hold to reject.

The identical-pulse example has $p<0.4215$ and $q_2=1$. Its probability of missing rejection is at most
$$
 1-B(1540,0.4225)+1-B(10,0.001)<0.018433.
$$
The [intermediate-state witness](Hidden.md) gives a second interpretation of these counts. That interpretation permits loss with a specific rule for scoring all missing answers. The script uses integer arithmetic for the binomial probabilities. These guarantees concern the specified hypotheses and controls. Rejection can reveal a failure of separate conservation or a failed assumption in the apparatus. It cannot single out the scalar-plus-vector device among all possible explanations.

[Earlier singlet comparisons](../Draft-R390/Alias.md), [the Bell basis calculation](../Draft-R391/Heat.md) and [entanglement as a recovery test](../Draft-R398/Repair.md) give related uses of a retained reference. Here one experiment constrains the other across every allowed hidden size. The conserved charge and the calibrated apparatus remain physical inputs.
