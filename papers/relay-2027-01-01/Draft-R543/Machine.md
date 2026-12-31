# A finite reader that can decline, retain evidence and check its work

**Daniel John Murray · Bounded Observer R543 · A single reversible evolution**

[Optimal bank size](Savings.md) · [Routing and clock checks](machine.py) · [Results](machine.txt)

One previous triple improves a guess. Two can occasionally settle a comparison. A larger device should also tell its next user what it settled, which questions it left unanswered and which outside information would be needed to check its conclusion. Here is an explicit example. A refusal is a stored outcome.

## 1. Preparation

Use three labs, a common centered three-level spectrum $g$ with distinct levels, a named mode basis and additive bare energy. Mode indices and digits wrap modulo three. Each physical triple of type $i$ has one copy of each energy, placed at the labs in the order $|i,i+1,i+2\rangle$. Abbreviate that triple by $[i]$. It has zero energy globally. The $m$ targets are

$$
 |A_{r_j}\rangle=\frac1{\sqrt3}\sum_i\omega^{ir_j}[i],
 \quad \omega=e^{2\pi i/3},\qquad j=1,\ldots,m.
$$

For counts $k=(k_0,k_1,k_2)$ of sum $s$, let $R_s(k)$ be the canonical string of $2s$ triples made of $k_i$ repetitions of $[i+1][i+2]$ for each $i$ in increasing order. Each lab can recognize the string from its local mode word. Each symbol $i$ occurs $s-k_i$ times before the lab's label shift. Prepare the bank

$$
 |B_s(q)\rangle=K_s^{-1/2}\sum_{|k|=s}\omega^{-q(k_1+2k_2)}R_s(k),
 \qquad K_s=\binom{s+2}{2}.
$$

Launch with $s=m$. The support is the optimal one at the minimum cyclic bank size proved in [Savings](Savings.md). The comparison stage has access only to the prepared states and blank work. Separate neutral source digits $q,r_1,\ldots,r_m$ are sealed until the report is committed. They may be independent uniform classical inputs, or coherently prepared in an equal superposition with a retained label register. A unitary controlled on those labels can prepare the indicated states from fixed zero-energy product words, extending each prescribed unit-vector map in the same energy block. The preparer is a supplied **joint** operation before separation. It does not commute with each lab's energy separately.

## 2. A local step that leaves the next bank intact on success

At remaining size $s$ each lab acts on its own symbols in $R_s(k)[i]$, where $[i]$ denotes the current target. With a neutral flag, implement the following local basis injection.

* For $k_i=0$ retain the input word and mark failure.
* Otherwise output $R_{s-1}(k-e_i)$ followed by the three symbols $[i][i+1][i+2]$ and mark success.

The decision is the same at all labs on every branch. The successful output recovers $i$ and $k$ uniquely. The unsuccessful input stays available. The flag separates the two images. The local multiset of modes is unchanged, so the map extends to a local unitary conserving energy for **every** choice of the three level values. It is a coherent controlled map. Measuring $k$ would destroy the required phases.

On success write $k=k'+e_i$. The input phase is now a product of the smaller bank phase and $\omega^{i(r_j-q)}$. Each $k'$ of sum $s-1$ occurs with all three choices of $i$. Thus, conditional on success, the output factors exactly into $B_{s-1}(q)$ and a three-branch state on the released slots. Each lab's three released symbols are a permutation of its three different modes, a degenerate local energy space. Label its three local arrangements by $i$.

Each lab applies the inverse Fourier transform to this label. The resulting trits $a,b,c$ are uniformly distributed over the nine triples satisfying

$$
 a+b+c=r_j-q\pmod3 .
$$

The first two labs relay $a,b$ to the third on two separate neutral three-valued carriers. Their local outcome slots are retained. Copying those orthogonal labels gives classical statistics to a recipient unable to recombine the source slots. Only basis-controlled addition is used on the relayed labels. No messenger carries an extra timing reference. A success flag is already available locally. On the first refusal all later steps idle. A padded schedule prevents timing of the relays from serving as a fourth message.

## 3. What is paid and what is stored

The conditional success probability is $K_{s-1}/K_s=s/(s+2)$. If $J$ is the number of certified digits before stopping, then

$$
 \Pr(J\ge j)=K_{m-j}/K_m,\qquad
 \Pr(J=m)=1/K_m,\qquad
 \mathbb E J=m/3 .
$$

The last equality sums the prefix probabilities. The chance of settling all questions equals the best possible joint no-error rate at this size. Every new successful step consumes two bank triples. The ideal probability is conditional on the preparation and specified operations. Full-support noise removes literal guaranteed correctness, as discussed in [Confidence](Confidence.md).

A ledger holding $J$ and the actual triples of reported trits needs $\sum_{j=0}^m27^j$ distinguishable values across all possible inputs. Every such prefix has positive probability for some input. This is the exact dimension for that ledger convention alone. Recording just the verdict word and its length uses $\sum_{j=0}^m3^j$ labels and loses the arithmetic audit. For example at $m=4$ the bank has eight earlier triples, the probability of a full report is $1/15$ and the complete raw ledger has 551,881 possible values.

A simple uncompressed implementation uses the following physical storage. There are $3m$ triples of three-level systems including the targets. The released modes serve as trit slots. Additional neutral slots include $m+1$ sealed source trits, three binary success flags per round (zero by default, the first zero ends the recorded prefix), two courier trits per round, three raw trits copied into the ledger per round and one committed result trit per round. The audit and late reader below can use two syndrome trits per round and one further copy of each result and flags. Fresh slots can be preallocated. The controller has $4m+4$ positions. No free erasure, minimum total size or finite-range synthesis of the required many-body gates is assumed.

## 4. Audit, truth and a surviving ambiguity

At the third lab write the received $a,b$, local $c$ and the sum $d$ into the ledger. Preserve the flags. After commitment compute, on each certified round, the two trits

$$
 u=d-a-b-c,\qquad v=d-r_j+q\pmod3 .
$$

The first check uses only the raw ledger. The second is done by a later verifier with access to the sealed source labels. The first tests consistency of arithmetic. The second can catch a wrong comparison even if the three raw entries agree with it. A final reader copies the certified digits and flags into its own neutral notebook. The verifier's access to the labels begins after the ledger is written. At no earlier stage may its labels control the comparison. A zero syndrome has meaning only alongside a certified-round flag.

**What can defeat both checks?** Suppose a source actually receives uniform $r_j$ but adds one before both encoding and writing its sealed label. Every combination of the accessible records, source tags and checks has the same distribution as in the honest world, after relabelling the uniform input. Every declared digit is wrong relative to that earlier input. This is an exact indistinguishability result for the stipulated access. A separately retained upstream observation or a controlled nonuniform intervention could break it. Multiple consistent copies of one mistake are still one source of evidence.

## 5. One Hamiltonian

Use one preparation gate, then four stages per round for routing, local Fourier transforms, courier copies and ledger writing. Use two more stages for the delayed checks and late notebook. Write $L=4m+3$ for the number of gates, $U_j$ for each unitary with its controlled idle cases, and $W_j=U_j\cdots U_1$, $W_0=I$. A neutral controller starts at 0. In units $\hbar=1$ define

$$
 H=H_{\rm bare}+\kappa\sum_{j=0}^{L-1}
 \sqrt{(j+1)(L-j)}
 \left(|j+1\rangle\langle j|\otimes U_{j+1}
       +|j\rangle\langle j+1|\otimes U_{j+1}^\dagger\right).
$$

The gates preserve global bare energy. The separated stages also preserve each lab's energy. The source coupling and the common controller are part of the model. This is an ordered circuit encoded in one autonomous generator, with the initial controller position and interactions supplied. We do not infer their physical origin from record keeping. The gate dependence disappears upon conjugating by the block unitary with blocks $W_j$. For a launch $\psi$ of zero bare energy the coefficient of $|j\rangle W_j\psi$ is

$$
 \sqrt{\binom Lj}(-i\sin\kappa t)^j(\cos\kappa t)^{L-j}.
$$

This follows from the symmetric subspace of $L$ identical flips and is the perfect-transfer construction of [Christandl and colleagues](https://arxiv.org/abs/quant-ph/0309131) applied to histories. The interaction norm is $\kappa L$. At $\pi/(2\kappa)$ the ledger, audit and notebook are complete. At any time with nonzero final-stage probability the conditional report has the same distribution. The mean probability to find the final stage at a uniformly sampled long time is $\binom{2L}L/4^L$. It multiplies the conclusive rate if the reader is allowed only one random visit. At $\pi/\kappa$ the original state returns up to phase. There is no permanent archive.

The common clock can order the computation without supplying a phase comparison between different local energy sectors during the separated logical operations. This statement is about the specified initial state and permitted reads. During reversal the circuit can undo the separation and eventually the preparation. A reader allowed arbitrary intervention on the clock or coupling into the source before commitment has a different experiment.

The [checks](machine.txt) cover all local word transitions through 16 questions, every message phase pair there, exact prefix probabilities, all one-round reported digits and sealed checks, a false-source control and the clock amplitudes. A 240-dimensional reduced matrix independently checks the transfer on one successful sector with the Fourier read and idle padding. It does not simulate the exponential full ledger.
