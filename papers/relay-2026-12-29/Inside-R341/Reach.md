# How far can a change reach?

**Daniel John Murray · Bounded Observer · R341 · Finite reconstruction from return weights**

[Guide](README.md) · [Finite waits](Waits.md) · [Formal core](Reach.lean) · [Calculation](reach.py)

R340 took as input a list of interactions and which readers each one could disturb. That list is ambiguous. One may split an interaction into many terms or add two large terms that cancel. We can remove that choice. The result concerns how a generator acts on **declared questions**. Which questions nature makes available remains a physical issue.

## 1. Start with the whole return law

The [founding theorem](https://github.com/thantiklermcirony/bounded-observer/blob/0fdb27c6de50bc2a17bbd9c55c30078ebb478dbc/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean) supplies a finite matrix representation in which a loop weight $W$ is the ordinary trace. Use $W(1)=D>0$ and $\tau=W/D$. All claims concern this represented algebra, identifying elements of zero squared length. We may compute $\tau(X^\dagger X)$ by linear combination of loop weights if their values are supplied. A laboratory procedure to sample these weights is an additional resource.

Take a fixed family of mutually exclusive readings with projections $P_i$ summing to identity. One source is commuting yes/no questions. Take an available operator $A$. Define

$$
g_{ij}(A)=\tau((P_i A P_j)^\dagger(P_i A P_j)).
$$

This is nonnegative and strictly positive exactly when the block from $j$ to $i$ is nonzero. It is **invariant under all realizations of the same return data** on these words, since it is itself one of the weights. Degenerate readings and hidden multiplicities are allowed. For a unitary $A$, sample the maximally mixed input, read $j$, perform $A$, then read $i$, counting joint occurrences. This gives $g_{ij}(A)$ exactly in the ideal model. There is no assumption of where $i$ and $j$ sit in space.

For Hermitian $A=H$ draw a link if $g_{ij}>0$ for distinct labels. For a unitary tick retain directions. If every path from $j$ to $i$ needs at least $n$ links, then $P_i A^r P_j=0$ for $`r<n`$, by inserting the resolution of identity between factors. The exact word statement permits loops at a label. A missing path rules out transfer. A path can be present and its contributions cancel. If two complete launches $x,y$ evolve by the same isometry $U$ commuting with $A$ into labels $i,j$, then

$$
\langle x|A^r|y\rangle=\langle Ux|P_i A^r P_j|Uy\rangle .
$$

[Reach.lean](Reach.lean) checks the path implication, the nonnegative tail criterion and the transport with the stated detection and projection assumptions. For any real score $c$ on labels put $b=\max_{g_{ij}>0}|c_i-c_j|$, using zero for an empty maximum. Then $rb<|c_i-c_j|$ forces a zero block. For Hermitian $H$ the **best** bound over scores changing by at most one on links is exactly shortest-path distance. Every score is bounded by that distance by summing along a shortest path, and taking distance from $j$ attains it on the component. On distinct components differences can be made arbitrarily large. This yields an operational graph, not a physical space or a background speed.

### The theorem stated entirely in the old language

For monoid words $u,v$ put $`N(u)=W(u^*u)`$ and write $u\simeq v$ when $`N(u)+N(v)-W(u^*v)-W(v^*u)=0`$. These tests require no subtraction operation inside the monoid. The subtraction is on the returned numbers. Choose a finite list of words $p_i$ satisfying

```math
p_i^*\simeq p_i,\qquad p_i^2\simeq p_i,\qquad
N(p_i p_j)=0\ (i\ne j),\qquad \sum_i W(p_i)=W(1).
```

For a fixed word $a$ write down a directed edge from $j$ to $i$ when $N(p_i a p_j)\ne0$. Then **$N(p_i a^r p_j)\ne0$ requires a walk of length $r$ from $j$ to $i$**. Self edges count. Consequently if each nonzero step increases any assigned score by at most $b$, the returned number is exactly zero when $`rb<c_i-c_j`$.

The two theorems law_path and law_forbidden in [Reach.lean](Reach.lean) use the actual one_law_iff_quantum theorem. It converts the old tests into equalities and orthogonality in a representation. The missing complement to the sum of the projections has squared length zero by the weight sum, so the list resolves identity. The matrix argument then applies. The final result refers only to loops, repeated operations, the observed zeros and optional real scores. It gives no assurance that a particular choice of $a$ is the evolution of the universe. If $a$ is a whole finite tick, its links are those of that tick. Replacing them by infinitesimal generator links requires the separate sampling argument.

## 2. How much of a reader can one term disturb?

Let $M_1,\ldots,M_m$ be commuting projections. Let $P_x$ be their joint projections with labels $`x\in\{0,1\}^m`$, possibly zero. For a term $B$ say it touches reader $j$ if $[B,M_j]\ne0$. This tests the declared answer only. A diagonal coupling might disturb other information in the hardware.

**Exact minimum.** The smallest $k$ for which $A$ can be written as a sum of terms touching at most $k$ readers each is

```math
\boxed{k_*=\max_{g_{xy}(A)>0} d_{\rm Hamming}(x,y).}
```

Indeed $P_x[M_j,B]P_y=(x_j-y_j)P_xBP_y$. Any term contributing to a block that changes $r$ answers touches all $r$. Conversely the blocks themselves form a decomposition touching exactly the indicated sets. For a Hermitian generator group each block with its adjoint to keep the terms Hermitian. The squared distance in normalized Hilbert–Schmidt norm to the entire class of generators with limit $k$ is **exactly** $\sum_{d(x,y)>k}g_{xy}$. Distinct blocks are orthogonal and deleting the forbidden ones is the least-squares projection. This need not preserve unitarity for a tick.

The score $C=\sum_j M_j$ loses information. Flipping $01$ into $10$ changes two answers and leaves their sum fixed. The full block rule detects it. A term that reads all answers as controls but changes none has $`k_*=0`$. Inferring physical support on whole subsystems would require richer local tests. The score method of [Speed](Speed.md) works even for noncommuting effects by using spectral projections of the sum. A sum is then a mathematical observable and need not be the result of a simultaneous ballot.

## 3. Do the bits really exist separately?

An observer might count the same switch $m$ times. The graph exposes this case. There are just two nonempty strings and a change of the switch changes all $m$ answers at once. No gain in minimum path length follows.

An independent check demands a reversible operation $V_j$ for each bit that turns that bit over and leaves every other answer unchanged. The identities $V_j M_i V_j^\dagger=M_i$ for $i\ne j$ and $V_j M_j V_j^\dagger=I-M_j$ can themselves be checked by the squared norm of each difference. They imply $V_jP_xV_j^\dagger=P_{x\oplus e_j}$. All strings now have equal positive rank, hence $D=2^m r$. Choose one basis of the all-zero subspace and transport it by one fixed word per string. This identifies the record algebra with the diagonal bit tests on $(\mathbb C^2)^{\otimes m}\otimes\mathbb C^r$. The individual transports need not commute. Different paths can move information inside a block. No independent control of all quantum phases follows.

Even imperfect toggles give a capacity cost. Write $\pi_x=\tau(P_x)$ and let $\epsilon_j$ be the probability, under the two-reading test, that $V_j$ fails to map the entire string to $x\oplus e_j$. The initial and final marginals both equal $\pi$ by unitarity. Hence the total variation between $\pi$ and its bit-flipped distribution is at most $\epsilon_j$ by coupling. The conditional entropy of bit $j$ given the others is at least $1-\epsilon_j$ bits. Indeed the average absolute conditional bias is exactly that total variation, and binary entropy lies above the tent $1-|2p-1|$. The chain rule and conditioning give

$$
\log_2 D\ge H(\pi)\ge m-\sum_j\epsilon_j .
$$

This result involves no tensor assumption. It costs commuting readouts, a faithful whole trace and actual reversible tests. It concerns distinct answer capacity. It cannot count conscious observers.

## 4. Reading changed sets without full strings

When each involution $Z_j=I-2M_j$ is physically available, let $Z_S$ be their product over any subset $S$. A unitary tick $V$ has return

$$
f(S)=\tau(V^\dagger Z_S V Z_S)=\sum_D(-1)^{|S\cap D|} w_D,\qquad
w_D=\sum_{x\oplus y=D}g_{xy}(V).
$$

Here $D$ in the summation denotes a set of changed bits. This follows by inserting the joint projections. Inverting uses the same signs and division by $2^m$, since the average of any nontrivial character vanishes. Equivalently $f(S)=1-2d(V,Z_S)$, where $d$ is the antisymmetric output probability in the two-order experiment of R340. No phase of a whole operation survives. Different settings must still implement the same tick.

For a selected group $J$, average $(-1)^{|S|} f(S)$ over uniform subsets $S$ of $J$. Each bit in $J$ not changed cancels the term, leaving exactly the probability that **every bit in $J$ changed**. A randomly sampled subset and one signed binary reading give a bounded unbiased estimator. Full reconstruction can be exponentially expensive, whereas testing one suspected group need not be. A high-order probability for a long tick can arise from many short changes. [Waits](Waits.md) separates generator and tick.

Fourier methods on binary observables have a substantial history, including [Montanaro and Osborne](https://arxiv.org/abs/0810.2435). Here only commutation with the declared answers is charged. A fully diagonal many-body term is a direct counterexample to identifying this count with a Pauli support degree.

## 5. Where the reconstruction can fail

An observer confined to one prepared sector may never encounter a second sector in which every bit changes at once. Append such a sector by direct sum and put the initial state wholly in the old sector. Every available experiment confined to that preparation is unchanged. The global graph is different. Access to the faithful whole trace in the reconstruction is a serious premise.

Even with that trace, two repeated tests at a single waiting time can miss entire cycles between readings. The [sampling proof](Waits.md) gives a finite rule with an independently bounded spectral width. Finally, the choice of readouts is part of the problem. Conjugating the whole experiment together changes none of these results. Changing the questions alone can change the graph. A derivation of one universal dynamics or a preferred geometry has to explain why particular questions and couplings are available.
