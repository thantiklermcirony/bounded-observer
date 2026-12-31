# Can an observer tell whether the world keeps a record?

**Daniel John Murray · Bounded Observer R485 · 31 December 2026 · Local research draft**

[Overview](../Where-we-stand-R485.md) · [Try the experiment](Return.html) · [Proof ledger](Kernels.md) · [Index](README.md)

An observer encounters a box with buttons. Each press acts on a carrier and on the same unseen environment. The carrier returns. The environment stays inside. Perhaps the box has a permanent setting that the observer happens not to know. Perhaps pressing a button changes what a later press can do. **What would separate those possibilities without opening the box, resetting it, or choosing a coordinate system inside it?**

Our main result concerns a particular alternative. Each setting specifies one fixed reversible motion for each button. A label chosen once for the entire run selects the setting. It can correlate all the observations. We call this a *fixed table of unitaries*, possibly sampled once from a mixture. This class includes an unknown orientation convention. It excludes fresh random noise on each visit.

## 1. Two signs

Take three fresh independent carriers, each fully mixed. Use two as bookends and one as an optional intervening probe.

1. Measure the sign of the swap of the two bookends.
2. Press button $a$ on the first bookend. Either do nothing between, or press any one button $b$ on the intervening probe and discard that probe.
3. Press $a$ on the second bookend. Measure their swap sign again.

Record one bit, whether the sign changed. No detector needs to know how the box acts. There is no inverse call, controlled choice of order, prepared direction or common external frame. The first measurement uses the projections $(I\pm S)/2$ with the Lüders update. The two signs are recorded on the same pair. These are not independent tests on separately prepared pairs.

**Three-call criterion.** Let the hidden register have arbitrary finite dimension $h$, initially in a full-rank state independent of the observer. A button applies its fixed joint unitary on one $D$-level carrier and the register. More generally it may apply any fixed joint completely positive, trace-preserving **unital** channel, with all persistent degrees of freedom included in the register. The unobserved system does not drift between calls except as represented by buttons. The choice of button is classical and may be adaptive. Interventions between calls can be quantum. Coherent control over which button is pressed lies outside this model. Assume ideal storage and tensor product slots. Then the following statements are equivalent.

* Every adjacent test $aa$ and every interrupted test $aba$ has zero probability of a sign change.
* For all lengths and even for arbitrary interventions and reference systems, the visible process is a mixture of fixed tables of unitaries. The label is drawn once before the interventions. There is a representation with at most $h$ labels.

The criterion uses at most $s+s^2$ conditional probabilities for $s$ buttons. One can instead sample the tests with any full-support distribution and ask whether the single resulting alarm probability is zero. One button needs only the adjacent test. Two or more can require three calls, even for a two-level hidden register. Exact zero is a statement about probabilities. A finite run of equal signs cannot certify it.

[Weaker condition](Balance.md). The exact criterion and the continuing test also hold if each button separately admits a full-rank stationary hidden state when fed mixed carriers. The states may differ. A single equilibrium for randomly chosen buttons can fail.

**Scope.** A sign change in a perfectly controlled experiment rules out every such fixed table. It could come from ordinary fresh irreversible noise. With joint unitary laws and no other hidden system, a change forces a failure of the fixed-table description of the visible dynamics. The test alone does not attribute a change to a particular environment, identify a quantum origin for its records or exclude measurement error.

## 2. A box that requires the third call

Let a hidden bit start uniformly mixed. Button $a$ applies a phase flip $Z$ to the carrier if the hidden bit is one. Button $b$ leaves its carrier untouched. In box A it does nothing else. In box B it flips the hidden bit. Both are joint unitary models.

Every protocol of length at most two agrees in the two boxes. Two uses of $a$ see the same bit. A single use of $a$ sees a uniform bit, even if preceded by $b$. Two uses of $b$ return both carriers unchanged. These equalities hold as processes with open input and output ports, so include arbitrary interventions between the calls.

For $aba$, A applies the same unitary to both bookends and preserves the swap sign. B applies $I,Z$ in one of two orders. With fixed bookend unitaries $U,V$, the mean product of signs is $|\mathrm{Tr}(U^\dagger V)|^2/D^2$. Thus B changes the sign with probability $1/2$. The two calls bound is sharp for a single button too. Swapping a carrier with a mixed hidden qubit gives the same first channel as a fixed uniform Pauli choice. The second use returns the first input in the swap model. Its two-sign mean is $1/4$ and its alarm probability is $3/8$, whereas the fixed choice never alarms. [Five-qubit experiment](Bench.md) · [Matrix calculation](signs.py) · [Results](signs.txt)

## 3. What zero probability implies

A fixed table immediately passes because $U_a\otimes U_a$ commutes with swap. We prove the converse. The proof includes irreversible joint unital channels.

### 3.1 From a comparison to an operator identity

For an adjacent or interrupted test let $F$ be swap of the two bookends, acting trivially on the hidden register and any middle slot. Let $P_\pm=(I\pm F)/2$. Include every carrier in the input at the outset and defer discards to the end. If $K_\ell$ are the Kraus matrices of this whole sequence before the final measurement and $\omega$ is its full-rank input, then

```math
 p_{\rm change}=\sum_{s=\pm1,\ell}
 \|P_{-s}K_\ell P_s\sqrt{\omega}\|_2^2.
```

Thus a zero forces every off-diagonal block to vanish, or equivalently $FK_\ell=K_\ell F$ separately for each $\ell$. It suffices to use the Kraus products indexed by the calls. The identity then holds for every hidden input. For a fully mixed total input of dimension $N$ the probability is also $`\sum_\ell\|[F,K_\ell]\|_2^2/(4N)`$.

### From the original law to the two signs

In the reversible case assume that the swap and the whole scheduled evolution are histories $s,t$ of one and the same joint return table $W$, including the environment and all the slots. In particular $s$ must act as the physical bookend swap in the realized factorization. Assume $N=W(1)>0$, reversal is inverse on both histories, and the full input is maximally mixed. With $F,U$ their reconstructed matrices,

```math
  p_{\rm change}
   =\frac{\|FU-UF\|_2^2}{4N}
   =\frac12\left(1-\frac{\mathrm{Re}\, W((st)^*(ts))}{W(1)}\right).
```

The first equality follows from the two-sign calculation. The second expands the norm and uses the trace representation. [LawSign.lean](LawSign.lean) imports the original exchange law and proves the zero condition. In a common reconstructed representation, the real part of the reverse-order overlap attains the identity value exactly when the two represented histories commute. This is equality of operators on the whole tested device. Separate unobserved phase choices for $s$ and $t$ cancel. The theorem gives a matrix criterion from the law. The accessible factorization, mixed start and the decision to implement a swap are additional physical assumptions. For general joint channels use the Kraus sum of section 3.1 instead.

### 3.2 One button

Write a joint Kraus matrix in carrier blocks,
$$
              K_{a,r}=\sum_{u,v}|u\rangle\langle v|\otimes A_{a,r,uv}.
$$
For a single joint **unitary**, the adjacent identity states exactly that every two hidden blocks of that unitary commute. Their normalized family $A_{a,uv}/\sqrt D$ has sum of adjoint squares equal to identity. [Fraas's theorem](https://arxiv.org/abs/2308.05450) then makes the blocks simultaneously unitarily diagonalizable. Thus button $a$ applies a fixed unitary conditional on a hidden label.

For multiple Kraus matrices one must keep the hidden outcomes attached to their times. The actual identity is $A_{a,s,i}A_{a,r,k}=A_{a,s,k}A_{a,r,i}$ for visible matrix indices $i,k$. Exchanging the Kraus labels too would be an unjustified step. Here is a proof covering this case.

Drop the button subscript. Average a single use on a mixed carrier and discard the output. This produces a unital trace-preserving hidden channel $G$ with Kraus matrices $A_{r,uv}/\sqrt D$. Use the [finite unital algebra decomposition](../Draft-R484/Noise.md) on the hidden register. On a block $H_c\otimes B_c$ each $A_{r,uv}$ acts only on $H_c$, and these actions generate the full matrix algebra there. Work on $H_c$ alone, with dimension $n$ and initial state $I/n$. The restriction of $G$ has only scalar fixed points. Hence its Cesàro averages converge to $X\mapsto\mathrm{Tr}(X)I/n$. Power boundedness and trace preservation give this even for a periodic channel.

For the proof, imagine feeding half of a normalized maximally entangled pair to each of many consecutive presses. Retain the output and its reference as one pair at each time. This defines the joint Choi state. The actual sign test has no need to prepare these pairs. Every adjacent output swap can be moved backwards through the two Kraus matrices to the corresponding input swap by section 3.1. On the initial pairs the latter acts like a swap of the references. Consequently the final state is supported on the symmetric subspace of the pairs. This holds for every adjacent swap and hence every transposition. In particular the expected swap of any two pairs is one.

The marginal state of a pair is the normalized Choi state $J_c$ of the one-call visible channel in this block. Discarding intervening pairs applies $G$ to the register. Averaging over their number replaces $G$ by its Cesàro limit and therefore makes the two-pair state approach $J_c\otimes J_c$. The expected swap in that limit is $\mathrm{Tr}(J_c^2)$. It must be one. A pure normalized Choi state of a trace-preserving channel with equal input and output dimensions corresponds to one unitary $U_c$.

Expanding the mixed hidden input and tracing the hidden output gives visible Kraus matrices $\langle j|K_r|k\rangle/\sqrt n$. Rank one of the Choi state forces every such matrix to be proportional to $U_c$. Thus on each block
$$
                         K_r=U_c\otimes L_{r,c}
$$
with the unused multiplicity included in the hidden factor. The hidden channel in this block is unital and trace preserving by the two joint normalizations.

### 3.3 Why the middle press matters

For a fixed $a$ group its hidden blocks by equality of visible unitaries up to scalar phase. Move those phases into the hidden factors. Call the resulting projections $P_c$. They belong to the algebra generated by the hidden blocks of button $a$. In the unitary shortcut one may instead use the full construction above.

Use the $aba$ test starting with the hidden state $`P_c/\mathrm{Tr}\,P_c`$. This is legitimate for the proof because section 3.1 made the vanishing independent of the initial hidden state. The first press of $a$ leaves that hidden state unchanged, separately from the action on the first bookend. The middle press acts by its averaged hidden channel $G_b$. At the second press of $a$ only diagonal hidden blocks contribute after the final trace. The conditional probability of a change is therefore

```math
 \sum_e\mathrm{Tr}\!\left[P_e G_b(P_c/\mathrm{Tr}\,P_c)\right]
       \frac{1-|\mathrm{Tr}(U_e^\dagger U_c)|^2/D^2}{2}.
```

Every fraction for $e\ne c$ is strictly positive by the equality case of Cauchy–Schwarz and the grouping. Thus there is no transition to another group. The transition weights are sums of squared norms of $P_e A_{b,r,uv} P_c$, divided by $`D\mathrm{Tr}\,P_c`$. All these cross blocks vanish separately. Every $P_c$ therefore commutes with the hidden entries of every button and their adjoints.

Each button's projections belong to its own hidden algebra and commute with all the others. Take their common refinement. The resulting nonzero orthogonal subspaces label at most $h$ distinct tables. On each subspace every button applies one fixed visible unitary together with a channel on the hidden factor. The hidden factor can continue to evolve. Its changes are immaterial to every visible protocol since the table never changes. Off-diagonal coherences between distinct subspaces stay off diagonal and vanish on tracing out the register. The initial block weights give the claimed classical mixture for all visible experiments, including adaptive experiments with arbitrary quantum memory. This proves the criterion.

## 4. One observer, one continuing environment

A full-rank start can be replaced by a finite prefix test. Let the hidden initial state have support dimension $r$. Average over prefixes of lengths zero through $h-r$ with every word given positive probability and each carrier mixed and discarded. The support of the resulting state is the span of the original support under all products of at most $h-r$ hidden entries. This follows by summing positive terms. One equality of successive spans implies invariance forever. Otherwise each step adds at least one dimension. The final support is invariant under all entries. It reduces them because their normalized sum defines a unital trace-preserving hidden channel, as proved in [R484](../Draft-R484/Noise.md). Within this support the averaged initial state is faithful. Thus the same criterion works with at most $h-r+3$ calls from an arbitrary start, provided the initial state can be reproduced for estimating the probabilities. The resulting conclusion applies on the reachable part, including the initial state.

There is also a test that **requires no restart at all**. Independently draw each experiment from a single fixed distribution with positive weight on every adjacent and interrupted test and include a positive chance of simply sending one mixed carrier through each button separately, with no alarm for this branch. Keep only the first sign change if any. Choices do not depend on previous signs. Use new mixed carriers each time. Then, conditional on a hidden irreducible sector of the algebra of all hidden entries, either the visible action is one fixed table forever or there is eventually an alarm with probability one.

To see this, discard the measurement records temporarily. The first measurement averaged over its two signs leaves the mixed input unchanged. The final one and discards do not change the reduced hidden state. Thus the total hidden channel $M$ for a trial is a mixture of compositions of the $G_a$. Its fixed space on an irreducible hidden sector, after removing identical copies, is scalar because its Kraus list includes all individual $G_a$ entries. Let $Q$ be the completely positive map of the same trial with only no-alarm outcomes retained. The probability of silence for $n$ trials from $\rho$ is $`\mathrm{Tr}\,Q^n(\rho)`$.

If this decreases to a positive number, the Cesàro averages of $Q^j(\rho)$ have a nonzero positive fixed limit along a subsequence by compactness and telescoping. Call it $X$. Since $M-Q$ is positive and $M$ preserves trace, $(M-Q)(X)=0$. Then $M(X)=X$, making $X$ a positive scalar times identity. Every trial has zero alarm probability from this faithful state. The criterion yields a fixed table in that irreducible sector. The converse is immediate. In a general starting state the probability of silence forever equals the total initial weight on the sectors with one fixed table. No finite waiting time settles silence in the absence of a rate bound.

## 5. Three different meanings of a reliable observer

| Question | What the model implies |
|---|---|
| Could one unchanging table of reversible operations, possibly chosen at random once, explain all experiments? | The two-sign test above decides from exact probabilities for finite joint unital devices. [Small errors](Stability.md) have a quantitative consequence under an additional mixing bound. |
| Could each call instead draw fresh noise from the same channel? | [Horizon](Horizon.md) gives the sharp $h^2$ call length for a hidden register of dimension at most $h$. A stronger adjoint relation can reduce it to two calls. |
| Is information preserved and can two observers use it? | [Recurrent](Recurrent.md) detects storage in an irreversible memoryless device. [Correlations](Correlations.md) tests its use. [Transient](Transient.md) shows how an expendable level can reduce the number of travelling carriers. |

The first two questions are different. A freshly depolarizing channel can trigger the first alarm immediately. A randomly chosen permanent Pauli table can pass every such test yet retain a correlation between successive calls. A [stationary counterexample](Stationary.md) can erase every individual journey and still transmit almost a whole logical qubit per carrier with joint encoding. Its register grows with the delay and the desired rate. It already disagrees with a fixed table in the adjacent test.

## 6. Relation to the wider programme

The [exchange law](../Draft-R483/Kernels.md) gives a representation theorem, and [R484](../Draft-R484/Main.md) showed what an internal swap reader can infer **given** repeatable motions. Here repeatability in the stronger sense of a fixed reversible table becomes testable. A hidden reference is allowed to change, even irreversibly, provided its joint channel respects the hypotheses. Which part of the reference can affect a record becomes the issue. The result uses no spatial metric. It still assumes a finite persistent register, a stable set of joint actions, fresh mixed carriers, ideal comparison and a causal schedule. It supplies no selection of a particular Hamiltonian or geometry.

Related work includes [Rybár and Ziman on repeatable channels](https://arxiv.org/abs/0808.3851), [Fuchs, Schack and Scudo on exchangeable processes](https://arxiv.org/abs/quant-ph/0307198) and [Kribs on unital fixed points](https://arxiv.org/abs/math/0309390). Repeatability of one-call marginals is weaker than our all-interventions requirement. The argument obtains symmetry from a short experiment and proves the fixed-table form directly using finite dimension. No historical priority is claimed. The full physical arguments are written proofs awaiting outside review. The calculations use models.
