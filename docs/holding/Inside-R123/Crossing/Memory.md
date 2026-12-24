[All studies](../../README.md) · [Original source](../../../../papers/records-2026-12-25/Inside-R123/Crossing/Memory.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# How much can a memory tell you at an unknown time?

[Research overview](../README.md) · [Density witness](Pointer.md) · [Examples](../../../../papers/records-2026-12-25/Inside-R123/Crossing/memory.py) · [Output](../../../../papers/records-2026-12-25/Inside-R123/Crossing/memory.txt) · [Formal algebra](../../../../papers/records-2026-12-25/Inside-R123/Crossing/Memory.lean)

A perfectly isolated qubit can keep an unknown quantum state indefinitely. A memory that forgets all but one component can be more useful to successive readers who must preserve everything that lasts. The distinction depends on exactly what the memory is required to preserve.

## 1. Experiment and result

Two preparations give a finite-dimensional memory in states $\rho_+,\rho_-$ with priors $\pi_+,\pi_-$ summing to one. Between writing and reading, an arbitrary unknown number $n\ge0$ of steps of a known quantum channel $L$ elapse. The waiting time is common to the alternatives. Use the same binary instrument for all waits. Its outcome is the estimate and its unread channel is $\mathcal N$. Allow general finite-dimensional instruments, with no restriction on the cost of implementing them.

Fix a budget $d\in[0,1]$ on the trace distance $`\tfrac12\|\mathcal N(\omega)-\omega\|_1`$ for **every stationary state** $L(\omega)=\omega$. This protects the whole stationary memory. Protecting only the two known inputs or all transient states leads to other questions.

Write
$$
 R=\lim_{m\to\infty}\frac1m\sum_{n=0}^{m-1}L^n,\qquad
 \Delta=\pi_+\rho_+-\pi_-\rho_- .
$$
$R$ is a quantum channel with $LR=RL=R^2=R$. Power boundedness excludes nontrivial Jordan blocks on the unit circle and the averages kill all eigenvalues other than 1. We use the [finite-dimensional fixed-state decomposition](https://arxiv.org/abs/1006.1358). On the joint support of stationary states, fixed states are exactly direct sums $\bigoplus_j \sigma_j\otimes\tau_j$ of arbitrary positive matrices $\sigma_j$ of combined trace one and a specified normalized state $\tau_j$ in each block. The remaining transient subspace need not be empty. Use the full matrix blocks, including any coherences between equivalent copies.

Write $R\Delta=\bigoplus_j H_j\otimes\tau_j$ and let $A_j,B_j$ be the traces of the positive and negative parts of $H_j$, both nonnegative. Put $h=\max(1-2d,0)$.

**Theorem.** The maximum of the worst-wait probability of a correct decision is

```math
 \boxed{\displaystyle p_*(d)=\frac12+\frac12\sum_j
 \sqrt{(A_j+B_j)^2-4A_jB_j h^2}.} \tag{1}
```

The same optimum holds if the budget is strengthened to include arbitrary reference systems on stationary inputs. The achieving reader also satisfies $`\tfrac12\|R\mathcal N-R\|_\diamond\le d`$. This last inequality alone also gives (1) if the disturbance test uses only the final stationary projection. Discrete steps can be replaced by a continuous finite-dimensional quantum dynamical semigroup with arbitrary waiting time, using continuous averages.

| Allowed change | What the answer depends on |
|---|---|
| $d=0$ | $`p_*=\tfrac12(1+\sum_j\lvert A_j-B_j\rvert)`$. Only the classical block weights matter. There is an optimal reader that can be repeated indefinitely without changing the answer. |
| $`0<d<1/2`$ | Each block containing both signs gives a continuous gain that depends on its two masses. |
| $d\ge1/2$ | $`p_*=\tfrac12(1+\lVert R\Delta\rVert_1)`$. All sign information in the stationary projection is available. |

## 2. Upper bound

For a binary decision effect $E$ the score at wait $n$ is $\pi_-+\mathrm{Tr}(E L^n\Delta)$. Its infimum is bounded by its time average, $\pi_-+\mathrm{Tr}(E R\Delta)$. This step still allows a reader that would exploit oscillations at particular times.

In one block choose a positive eigenvector $u$ and a negative eigenvector $v$ of $H_j$. Regard their span as a qubit. Encode it into that subspace tensored with $\tau_j$. Decode the output by tracing the auxiliary factor and projecting back to that span, replacing leakage by a fixed qubit state to make the decoder trace preserving. If disturbance is tested after $R$, put $R$ before decoding. The induced unread qubit channel $M$ is within trace distance $d$ of each pure qubit input by contractivity. The binary answer probabilities on $u,v$ are unchanged by decoding. Denote the probabilities of guessing plus on these two inputs by $p,q$.

The key inequality is
$$
 \sqrt{pq}+\sqrt{(1-p)(1-q)}\ge h. \tag{2}
$$
For $|\psi_z\rangle=(|u\rangle+z|v\rangle)/\sqrt2$, $z=1,i,-1,-i$, measure the quadrature $X_z=\bar z|u\rangle\langle v|+z|v\rangle\langle u|$ after $M$. Its expectation is at least $1-2d$ since it had value one on the input and has norm one. Average over the four phases. Only $`\mathrm{Re}\,\langle u|M(|u\rangle\langle v|)|v\rangle`$ remains. For Kraus operators $K_{bl}$ of the two instrument branches after decoding, this matrix element is

```math
 \sum_{b,l}\langle u|K_{bl}|u\rangle\,\overline{\langle v|K_{bl}|v\rangle}.
```

Within each outcome Cauchy–Schwarz bounds its contribution in absolute value by the square root of the product of the two outcome probabilities. This proves (2) without assuming a nondemolition read or excluding leakage.

Set $A=A_j$, $B=B_j$. Consider the two normalized amplitude vectors $(\sqrt p,\sqrt{1-p})$ and $(\sqrt q,\sqrt{1-q})$. The trace norm of the difference of their projectors weighted by $A,B$ is $`\sqrt{(A+B)^2-4AB\,|\text{overlap}|^2}`$ by the two eigenvalues. The binary decision on their first coordinate cannot beat the positive part, so
$$
 2(Ap-Bq)\le A-B+\sqrt{(A+B)^2-4ABh^2}. \tag{3}
$$
Average (3) over the positive and negative eigenvectors independently with weights proportional to their absolute eigenvalues. It bounds the entire block contribution. If one mass vanishes, the bound follows by a constant decision. Summing and using $\sum_j(A_j-B_j)=\pi_+-\pi_-$ proves the upper bound.

## 3. One reader that attains the bound for every wait

Apply $R$ as a channel, read the orthogonal block label, and within that block split into the nonnegative and negative spectral spaces of $H_j$ with projections $P,Q$. Copy just this sign coherently to a fresh pointer using
$$
 |\psi\rangle\mapsto P|\psi\rangle|e\rangle+Q|\psi\rangle|f\rangle,\qquad
 \langle e|f\rangle=h.
$$
Use unit pointer states and the optimal binary measurement on $A_j|e\rangle\langle e|-B_j|f\rangle\langle f|$. Its positive spectral projection attains (3) in the block objective. No action on $\tau_j$ is needed. The score is the same for every wait by $RL^n=R$. Although $R$ was defined as a limit, it is a finite-dimensional channel with a finite Kraus realization. Availability of those controls is an assumption. Waiting a large but fixed time need not realize it.

Ignoring the answer leaves each stationary block under the channel
$$
 \omega\longmapsto\tfrac{1+h}{2}\omega+\tfrac{1-h}{2}(P-Q)\omega(P-Q).
$$
Combine all block reflections into one unitary on the recurrent support. The change is a mixture with weight $(1-h)/2\le d$ of a unitary difference, even with a reference. The output stays stationary on the memory side. This proves all claimed disturbance bounds.

At zero budget the pointer states coincide and the decision is the sign of the block weight difference. Choose a deterministic rule on ties. The unnormalized conditional memory states are direct sums of complete stationary blocks selected by that rule. Later waiting and any number of repeat readings leave the same answer certain once obtained. At intermediate budgets (1) addresses one decision with a preservation guarantee. Repeating a weak read can accumulate disturbance.

## 4. What optimality uniquely selects

Suppose $A,B>0$ and $`0<d<1/2`$. Let $D=\sqrt{(A+B)^2-4ABh^2}$. On the support of $H_j$, after inserting $\tau_j$, every optimal binary reader has the same compressed plus effect
$$
 pP_++qP_-,\qquad
 p=\tfrac12\left(1+\frac{A+B-2Bh^2}{D}\right),\qquad
 q=\tfrac12\left(1-\frac{A+B-2Ah^2}{D}\right)
$$
with $P_+,P_-$ the strict positive and negative spectral projections. No uniqueness of individual Kraus operators or of the effect on the kernel is implied.

**Proof.** All upper bounds must be saturated since the uniform construction attains the final number. In the averaging argument decompose each normalized sign part into arbitrary pure states. Each prescribed unit vector in its support can appear with positive weight by subtracting a sufficiently small multiple of its projector. Thus (3) is tight for *every* opposite pair. Tightness forces overlap $h$ in (2) by strict decrease in overlap. The weighted two-vector difference then has one strictly positive and one strictly negative eigenvalue. Its unique optimal binary effect is the positive projection. Taking its two expectations gives the displayed probabilities, for example by differentiating $(A-B+D)/2$ with respect to $A$ and $-B$ at fixed vectors. Both probabilities are interior. This fixes the diagonal blocks by polarization.

In the proof of (2) both outcome bounds must also be equalities. For each answer, the sum of squared diagonal amplitudes must equal the full output probability on each input, since both probabilities are positive. Every decoded Kraus operator in this pair therefore sends $u$ into its own span and $v$ into its own span. Its answer effect has zero matrix element across this pair. Decoding preserves that effect. Varying the pair proves the selection claim.

## 5. A test with identical preparations and different storage physics

For the [sign witness](Pointer.md) take equal priors and incoming states $(I+xX\mp yY)/2$, $y>0$. Try three memories. Require preservation on their entire stationary state sets.

* **Isolated spin.** For $L=I$ the whole qubit is stationary. Equation (1) gives $`p_*=\tfrac12[1+y\sqrt{1-h^2}]`$. At zero disturbance this is chance. A sign measurement with full score is possible if one is free to erase coherence between the two answer spaces.
* **Dephasing about $Y$.** With any positive probability per step of complete $Y$ dephasing, the only stationary matrices are diagonal on the $Y$ axis. Now $`p_*=(1+y)/2`$ even at zero disturbance. The optimal decision on the two stationary sectors is unique. The $-Y$ projection immediately realizes the repeatable answer. Any nonzero dephasing probability suffices because the wait is unbounded.
* **Dephasing about $Z$.** The two projected states coincide. Every budget gives chance. Even an arbitrarily good initial sign can be lost in this storage law.

These discrete dephasing channels are extra hypotheses. The [same-clock continuation](Storage.md) separately derives a limiting dephasing map from a specified change in the density law. At zero budget a different pointer can be physically selected by a different environment. An instrument reading only one specified pair need not respect every stationary state. A finite retention deadline, uncertain channel, restricted charge reference or active maintenance changes the feasible set. The theorem identifies what follows once that set is specified. It supplies no law making one microscopic apparatus inevitable or selecting a single outcome in a superposition.

## 6. An exact extension to a conserving reader with unknown inputs

Now impose a different physical restriction. A memory is a finite or countable sum of finite-dimensional total energy spaces. Each allowed binary instrument acts within these spaces using energy-degenerate ancillas. There is no additional waiting channel here. An arbitrary nuisance label $l$ chooses a pair of states with equal priors. For each label, both alternatives have the **same probability in each total energy**. A single reader must work for every label.

Let $p_{\rm free}$ be the supremal guaranteed binary success among these conserving readers with no preservation test. Require instead that, after ignoring the answer, every pure state in each energy sector survives its own projection with probability at least $1-d$. The exact guaranteed optimum is

```math
 \boxed{p(d)=\tfrac12+\sqrt{1-h^2}\,(p_{\rm free}-\tfrac12),\qquad h=(1-2d)_+.} \tag{4}
```

The same value holds for the stronger requirement of trace distance at most $d$ for **every** input jointly with any reference, including superpositions of different energies. The survival projection concerns the whole prepared state on that input, with no condition on which decision was made.

**Necessity.** In each sector take eigenvectors of the answer effect for its largest and smallest eigenvalues $p,q$. Use the four superpositions in section 2. Survival of each gives the same quadrature lower bound $1-2d$, since the quadrature dominates twice the input projector minus the identity. Thus (2) holds and $p-q\le c=\sqrt{1-h^2}$ by (3) with equal masses. A one-dimensional sector has zero diameter. When $c>0$, subtract the smallest eigenvalue times the identity in each sector and divide by $c$ to obtain a valid unrestricted conserving effect. The subtracted constants vanish from every score difference by energy matching. Consequently the original advantages are $c$ times unrestricted advantages for the same reader across every label. At $c=0$ every advantage vanishes.

**Sufficiency.** Given any conserving effect $F$, set $V=2F-I$ and use the Hermitian unitary on a degenerate auxiliary bit

```math
 W=\begin{pmatrix}V&\sqrt{I-V^2}\\ \sqrt{I-V^2}&-V\end{pmatrix}.
```

It acts separately within total energies. Initialize the auxiliary bit in its first state and use the two operators

```math
 K_\pm=(\sqrt{1-b}\,I\pm\sqrt b\,W)/\sqrt2,\qquad b=\min(d,1/2).
```

The answer observable compresses to $2\sqrt{b(1-b)}V=cV$. Discarding the auxiliary bit and answer leaves a mixture of identity with weight $1-b$ and a channel with weight $b$. This costs at most $b$ in trace distance even with an arbitrary reference. The construction scales **every** advantage simultaneously. Taking suprema proves (4), including when an optimizer has not been specified. All operations use bounded operators, with arbitrary sector controls assumed.

A physical consequence is that optimal hardware rankings under this uniform preservation test cannot change at any positive budget when the feasible reader class and energy matching are as above. Requiring a correct guess and a successful return on the same trial is a different score. Allowing a sign-dependent energy population adds a classical way of distinguishing the inputs and also changes the formula.

## Context and reproduction

The fixed-state decomposition and the classical information accessible without disturbance have precedents in [Blume-Kohout et al.](https://arxiv.org/abs/1006.1358), [Koashi and Imoto](https://arxiv.org/abs/quant-ph/0101144) and [Kuramochi](https://arxiv.org/abs/1710.01599). See also [general information and disturbance tradeoffs](https://arxiv.org/abs/1802.09893) and [binary qubit measurement tradeoffs](https://arxiv.org/abs/1808.07882). The question solved here combines unknown waiting time, an arbitrary weighted binary pair, preservation on stationary sectors and a reader that must work at every wait. No priority claim is made.

[Matrix and scalar checks](../../../../papers/records-2026-12-25/Inside-R123/Crossing/memory.py) · [Transcript](../../../../papers/records-2026-12-25/Inside-R123/Crossing/memory.txt) · [Lean algebra](../../../../papers/records-2026-12-25/Inside-R123/Crossing/Memory.lean) · [Axioms](../../../../papers/records-2026-12-25/Inside-R123/Crossing/Memory-log.txt)
