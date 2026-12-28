[R362 review draft](README.md) · [Reading guide](../README.md) · [Archived source](../../../papers/relay-2026-12-29/Draft-R362/Access.md) · [Lean index](../../../proofs/relay334.md) · [Rebuild](../build.py)

# Can two laboratories establish when their records evolve locally?

**R362 · Reconstruction from ordinary probabilities · Written theorem with an algebraic Lean core**

[Clock design](Clock.md) · [Hidden interactions](Rank.md) · [Lean](../../../papers/relay-2026-12-29/Draft-R362/Access.lean) · [Log](../../../papers/relay-2026-12-29/Draft-R362/Access-log.txt) · [Calculation](../../../papers/relay-2026-12-29/Draft-R362/access.py) · [Output](../../../papers/relay-2026-12-29/Draft-R362/access.txt)

Each laboratory has a sealed compartment. Its operator can tell whether a signal is in the compartment and shift its phase there. Once the signal is out, the operator can prepare and read it in any basis. Can they exclude an invisible channel between them using only their own controls?

**They can classify the ambiguity exactly under a reachability condition.** One waiting interval is insufficient in general. Two suffice. Up to local changes of convention, the invisible freedom is a joint change of basis where both signals are sealed. It can itself be an entangling operation.

## 1. The experiment

Use finite complex quantum mechanics with a known tensor split and dimensions. Each local space is $Z\oplus F$. A permitted operation has matrix in $\mathcal A_i=\mathbb C I_{Z_i}\oplus\mathcal B(F_i)$. Set $\mathcal A=\mathcal A_L\otimes\mathcal A_R$. Write $P_j$ for the four sector projections $ZZ,ZF,FZ,FF$ and $Q=P_{FF}$. Use $Q$ also for the inclusion of its range with the rectangular matrices below.

The reference wait is $U$, typically a known product $U_L\otimes U_R$. The candidate is any unitary $V$ of the same size, the same on every repetition. Require

```math
S=UQ,\qquad S_j=P_j S:\mathrm{ran}\,Q\longrightarrow\mathrm{ran}\,P_j
\quad\text{onto for all four }j .
```

For a product wait it suffices that each local map from $F$ to either sector be onto.

Prepare product inputs on $Q$. On each factor use a basis and normalized pairwise sums with relative coefficients $1$ and $i$. Their projectors span all Hermitian matrices. Compare the two sides' ordinary records.

1. Wait once. Read local sector flags and, on released sectors, a spanning set of local effects. Products of these effects span $\mathcal A$ by complex linearity.
2. Wait once. Each lab chooses one of $P_Z,P_F,I,P_Z+iP_F$. Then wait again and read **only the two sector flags**. For a projection use the unconditional probability of the selected branch and terminal flags, retaining failures too. There are sixteen intermediate pairs.

The exact theorem concerns probabilities. The number of preparations and readings grows with dimension. No coherent comparison of two laboratories' amplitudes is required. The local controls do require calibrated relative phases.

## 2. Classification

The two menus agree exactly if and only if
$$
V=e^{i\alpha}DUD^\dagger,\qquad D\ \text{unitary},\quad [D,E]=0\quad(E\in\mathcal A).
$$

**First interval.** Put $S'=VQ$. The measurements imply $S'^\dagger E S'=S^\dagger E S$ for every $E\in\mathcal A$. At $E=P_j$ the Gram matrices agree. Thus $`S_j x\mapsto S'_j x`$ is a well-defined isometry on the entire sector, hence a unitary $D_j$. Using all sector effects and surjectivity gives $D_j^\dagger E_j D_j=E_j$. Consequently $D=\bigoplus D_j$ belongs to the commutant. Its $Q$ block is scalar $\eta I$ because the accessible algebra there is full. Replace $V$ by $\bar\eta D^\dagger V D$ so that now $VQ=UQ$. All probabilities stay unchanged.

**Second interval.** For each terminal sector $a$ put $L_a=V^\dagger P_a V-U^\dagger P_a U$. The measurements give $S^\dagger M^\dagger L_a M S=0$ for each intermediate pair $M$. On one side the coefficient vectors are $(1,0),(0,1),(1,1),(1,i)$. Their outer products span the Hermitian two by two matrices. Tensoring and extending linearly isolates every block
$$S_j^\dagger L_a S_k=0.$$
As the $S_j$ cover their sectors, $L_a=0$. Hence $VU^\dagger$ commutes with all four flags. It fixes $S$ and therefore every $P_j S$, so it is identity. [Access362.two_intervals](../../../papers/relay-2026-12-29/Draft-R362/Access.lean) checks the reconstruction from these compressed forms, the aligned first column and sector right inverses. The polarization and first interval are written steps.

**Converse.** Every adjacent $D^\dagger D$ cancels across a permitted operation. Initial inputs on $Q$ and terminal effects are unchanged. This works on every branch of any finite adaptive experiment. [Access362.telescope](../../../papers/relay-2026-12-29/Draft-R362/Access.lean) checks the cancellation for a word. Two calibration lengths thus suffice to characterize all lengths.

**One interval can fail.** Take a qubit per lab with zero sealed and one released, and a Hadamard on each. Change the sign of the joint input $00$ before each wait. All inputs supported on $11$ give identical one-interval observations. After two waits with no intervention the reference returns to $11$ with probability one and the rival with probability $1/4$.

## 3. Where a hidden interaction can live

Commuting with flags and matrix units gives the following blocks. On $FF$ a scalar, on $FZ$ identity tensored with a unitary on the sealed right space, on $ZF$ the analogous left unitary, on $ZZ$ any joint unitary. Remove the scalar and absorb one-sided changes into the two separate generators of a product reference. What remains is
$$
D_G=I+P_{ZZ}(G^\dagger-I)
$$
with $G$ on the double sealed sector. The form used in the [autonomous construction](Clock.md) is thus **forced by calibration equivalence** in this finite model. Agreement with a product reference is an experimental condition. The observer axioms alone do not supply it.

For a commitment state outside $ZZ$, the residual $D_G$ acts as identity. All later allowed records then agree with local continuation from that same state, even on paths returning to contact. For a state starting in $ZZ$ the records instead agree with local dynamics from the transformed initial state. The released calibration cannot certify how that state was prepared.

Access to all operations on just **one** entire laboratory removes the joint ambiguity. The commutant then consists of identity on that laboratory tensored with a one-sided commutant. The same proof uses the larger measurement menu and the original coverage. [A rank counterexample](Rank.md) explores more restricted controls.

## 4. Continuous time and aliasing

One duration $\tau$ identifies only a sampled map. Shifting an energy on a spectral subspace by an integer multiple of $2\pi\hbar/\tau$ leaves this wait unchanged. Assume now fixed time-independent Hamiltonians. Keep the first interval $\tau$ and add a second duration $\sigma$ with irrational ratio $\sigma/\tau$. For this extra menu use the same masks and the full first-interval family of terminal effects. No coverage is required at $\sigma$.

After the first alignment $V_\tau=U_\tau$ up to a phase. Polarizing the intermediate masks gives $V_\sigma^\dagger E V_\sigma=U_\sigma^\dagger E U_\sigma$ for every $E\in\mathcal A$. Thus $R=V_\sigma U_\sigma^\dagger$ is in the commutant. It commutes with $U_\tau$ because each description has a fixed generator. It is scalar on $Q$, hence the same scalar on every $P_j U_\tau Q$. These span the whole space. The two conjugation channels agree at all integer combinations of the waits. Density and continuity give all times. Differentiating at zero identifies the Hamiltonian up to a scalar and the same fixed conjugation. This is an exact idealization. Arbitrarily close aliases remain possible without an energy bound at finite precision.

## 5. Finite error for one sampled map

Use errors on **reconstructed matrices**. Raw frequency uncertainties must first be propagated through linear tomography.

Let $T=[S_1\ S_2\ S_3\ S_4]$, a map from four copies of $Q$ onto the full space, and $M$ its candidate analogue before alignment. Write $s=\sqrt{\lambda_{\min}(TT^\dagger)}>0$. Both maps have norm at most one. Assume both errors below are bounded by $`\delta<s^2`$ in operator norm.

* $`\|M^\dagger E M-T^\dagger E T\|`$ uniformly for $E\in\mathcal A$ with norm at most one. These block diagonal forms come from the first interval.
* $`\|M^\dagger V^\dagger P_i V M-T^\dagger U^\dagger P_i U T\|`$ for each $i$, obtained by the second polarization.

Set
$$
e=\delta/s^2,\quad u=1-\sqrt{1-e},\quad a=e+(1+\sqrt{1+e})u,\quad b=2(u+\sqrt\delta).
$$
Then some exact commutant unitary $D$ satisfies, up to an overall phase of $V$,

```math
\|V-DUD^\dagger\|\le 4a+2(2a+b)/s.
```

**Proof.** Put $T^+=T^\dagger(TT^\dagger)^{-1}$ and $B=MT^+$. The maps respect the sectors. Multiplying the first forms by $T^+$ and its adjoint gives $`\|B^\dagger E B-E\|\le e`$. The unitary polar factor $W$ of $B$ differs by at most $u$, is block diagonal and satisfies $`\|W^\dagger E W-E\|\le a`$. The second forms give $`\|W^\dagger V^\dagger P_i V W-U^\dagger P_i U\|\le a`$. Also $`\|M(I-T^+T)\|\le\sqrt\delta`$ by the Gram error at identity on the kernel of $T$. Thus $`\|WT-M\|\le u+\sqrt\delta`$, giving $`\|WS-S'\|\le b`$ by summing four columns. Multiply $W,V$ by the same phase so that $W_Q$ has an eigenvalue one. All other eigenvalues of that block are within $a$ of one by testing matrix units between eigenvectors.

Put $Z=VWU^\dagger$. Then $`\|[Z,P_i]\|\le a`$ and $`\|ZS-WS\|\le a+b`$. Since $W$ is block diagonal, $`\|(Z-W)P_i S\|\le2a+b`$. Concatenation followed by $T^+$ gives $`\|V-WUW^\dagger\|\le2(2a+b)/s`$. Average $W$ over conjugation by the unitaries of $\mathcal A$. The result lies in its commutant and differs from $W$ by at most $a$. For $a<1$ its unitary polar factor $D$ stays in the commutant and differs from $W$ by at most $2a$. For $a\ge1$ the stated bound is trivial. This proves the estimate.

A sequence of $k$ sampled waits accumulates at most $k$ times this norm budget in event probability by dilation and the triangle inequality, with allowed interventions and released input. The bound can be capped at one for probabilities. The result supplies a class of descriptions. To infer isolation after a handoff still requires a calibrated handoff state, control restrictions and a stable link between calibration and experiment. Compare [return reconstruction](../../../papers/relay-2026-12-29/Inside-R348/Returns.md) and [one detector](../../../papers/relay-2026-12-29/Inside-R356/Events.md).
