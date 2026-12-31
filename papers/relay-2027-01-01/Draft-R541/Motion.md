# Which motions let an observer check a record?

**Daniel John Murray · Bounded Observer R541 · Local research edition · 1 January 2027**

[What the test requires](Lists.md) · [Running counter](Record.md) · [Reference frame](Frames.md) · [Lean statements](Selection.lean) · [Matrix tests](transport.py)

## The inverse question

Consider thirteen batches of evidence and a physical device that selects eight or nine of them. Its list is an observable in the same finite world as the evidence. We demand a particular lower bound on an inspection score, for every pattern of decisive responses and every stationary preparation. What does this demand force on the device's dynamics?

In a class with reversible transport along links, the fewest possible links form **one cycle with equal strengths**. The ordered change of an internal state after a lap must have **neither +1 nor −1 as an eigenvalue**. This last requirement is essential. A ring with the wrong return phase can leave entire inspections out while remaining stationary.

The theorem concerns a graph of possible inspections. It assumes no position, distance, dimension or shape for physical space. It does assume a finite complex state space, a Hermitian generator, distinguishable list outcomes and a requirement on stationary states. Sparsity is an additional choice about cost.

## 1. The requirement

Let $L$ run over all $k$-subsets of thirteen labels. Write $M=\binom{13}{k}$, either 1287 or 715. A binary hit pattern $T$ marks the batches giving a correct conclusive answer. In R540 a reader guesses fairly if all are blank. To certify that fewer than one in twenty groups are blank, the reader can inspect the score $g(|L\cap T|)$ defined in [Lists §1](Lists.md). For the two unrestricted scores the exact requirement is

```math
 \mathbb E g(|L\cap T|)\ \ge\ a+c\,\mathbf1_{\{T=\varnothing\}}
 \quad\text{for every }T.
```

Here $(a,c)=(1/3,8/45)$ or $(4/13,9/13)$. We require a single selector Hamiltonian $H$ able to face **any** fixed pattern. For each stationary selector state $\rho$ the same list probabilities must pass this family of tests. By the [inverse theorem](Lists.md), this is equivalent to uniform list probabilities for each such state. Uniform sampling was not imposed separately. A different score, a different target or a restricted set of allowed states may select other dynamics.

This quantifier matters. If each pattern selects its own apparatus, or if only a single unconditioned list histogram is tested, the inverse conclusion need not follow. [Pairs](Pairs.md) demonstrates an error of over five percentage points despite an exactly uniform histogram.

## 2. Spectral criterion

Let $P_L$ denote the list projections, $Q_\lambda$ the distinct spectral projections of $H$. Stationarity means $[\rho,H]=0$. The exact test above holds for all stationary states if and only if

$$
 Q_\lambda P_L Q_\lambda = Q_\lambda/M\qquad(\text{all }\lambda,L). \tag{1}
$$

For necessity take an arbitrary unit vector in an energy space. Its pure state is stationary. Equality of all the quadratic forms on this space gives (1) by polarization. Conversely every stationary state is block diagonal there, so tracing gives the required probabilities. This argument also shows that stationary densities and arbitrary linear combinations of matrices within energy blocks give equivalent tests of centered list effects.

For rank-one lists, each compression on the left has rank at most one. Every energy is therefore simple. Every normalized eigenvector $v$ obeys $|v_L|^2=1/M$. Conversely a simple spectrum with these flat eigenvectors suffices. The [Lean theorem stationary_selection](Selection.lean) proves the equivalence in energy coordinates, for the centered linear test against every commuting matrix. The passage from physical densities to that linear test is the polarization argument above.

**Some protection against error.** If the ordinary eight-position row bound loses at most $\epsilon$ on each nonempty pattern for every stationary state, [the first-omission certificate](Lists.md) gives

```math
 Q_\lambda P_L Q_\lambda\ \ge\ \frac{1-\epsilon/e}{M}\,Q_\lambda,
 \qquad e=\frac{90353}{189197868}.
```

As long as $19\epsilon/20$ is less than the R540 reference margin $0.000399829061\ldots$, the right side is strictly positive within each energy space. Rank-one readout still forces simple energy levels. Exact flatness and the graph classification below require zero loss.

## 3. When the evidence and the selector share a history

Let a joint state be stationary under $H\otimes I+I\otimes K$. Let $F_T$ be the effects recording the stable evidence pattern, with $[F_T,K]=0$. After conditioning the selector on $T$ its unnormalized state is

```math
 \sigma_T=\mathrm{Tr}_{E}[(I\otimes F_T)\rho].
```

This is positive, as is seen by moving a square root of the effect through the partial trace. It commutes with $H$ by stationarity and cyclicity in the traced factor. Equation (1) implies $\Pr(L,T)=\Pr(T)/M$. Arbitrary initial correlations are allowed within that stationary family. Protected past records may be included in $T$ when their joint effects meet the same condition.

This is the physical payoff. Stationarity, separation of the generator during inspection and stability of the particular evidence being read can replace a blanket independence postulate for this measurement. Consecutive inspections need not be independent.

**Failure when the evidence moves.** Give a second register generator $-H^{\mathsf T}$, shifted by a scalar if desired. The vector $M^{-1/2}\sum_L |L,L\rangle$ in the scalar model is stationary under the sum. Both list histograms are flat. Reading the second register in its list basis predicts the first perfectly. These second-register effects do not commute with its generator. The same state can encode a list-dependent hit pattern by a reversible change of basis on the evidence and its generator. The stability hypothesis is doing real work.

## 4. The least connected realization

Assume a common internal dimension $d\ge1$ at every list, on-site blocks $h_L I_d$ with real $h_L$, and on each undirected edge a block $w_{JL}U_{JL}$ with $w_{JL}>0$, $U_{JL}$ unitary, and the adjoint in the reverse direction. Other blocks vanish. An edge transports the entire internal state reversibly. We count nonzero undirected couplings. Choosing this class and minimizing this count are independent premises.

**Theorem.** At least $M$ edges are necessary. With exactly $M$, (1) holds precisely for a single cycle with constant on-site term, constant edge strength and ordered product $Z$ of edge unitaries around the cycle satisfying

```math
 \mathrm{spec}(Z)\cap\{1,-1\}=\varnothing . \tag{2}
```

**Proof.** A disconnected component has a stationary state confined to it. For a connected graph, (1) implies that $\mathrm{Tr}(P_L H^j)$ is independent of $L$ for every $j$, by spectral expansion. At orders one and two, division by $d$ gives

$$
 h_L=h,\qquad h^2+\sum_{J\sim L} w_{JL}^2=\text{constant}.
$$

A leaf spends its entire sum on one edge. Its neighbor would have no positive weight left for any other edge, impossible for a connected graph with more than two vertices. Thus every degree is at least two. Equality in the edge count forces degree two everywhere, hence a single cycle. Consecutive squared strengths sum to a constant, so they alternate. Both values of $M$ are odd, forcing them to coincide.

Change the internal basis separately at each list, transporting a basis around the open path obtained by cutting one edge. All links become identity except the closing one, which carries $Z$ up to unitary conjugacy or reversal. Diagonalize $Z$. In a channel with eigenvalue $z$ the scalar modes have entries proportional to powers of $x$, with $x^M=z$ after choosing orientation, and energies $h+w(x+x^{-1})$. Every such mode is flat. Distinct modes $x,y$ have the same energy precisely if $xy=1$. In one channel this requires $z^2=1$. Conversely for $z=\pm1$ the set of roots is closed under inversion and contains a distinct reciprocal pair. A combination vanishing at one list violates (1).

If (2) holds there are no such collisions within a channel. Equal energies in different channels are harmless because their internal vectors are orthogonal at every list. Every linear combination within the energy space therefore has list probability equal to its squared norm divided by $M$. This proves (1) and finishes the classification.

**One and two internal states.** In a scalar channel the full turn must have a non-real phase. A Hamiltonian real in the fixed list basis cannot pass even without sparsity in the scalar odd case. Two different real flat eigenvectors would have a dot product equal to a sum of an odd number of signs divided by $M$. With $d=2$ one closing link can instead be the real rotation $(x,y)\mapsto(-y,x)$, whose eigenvalues are $i,-i$. All matrix entries can be real. No universal violation of time reversal is implied.

**Beyond the class.** Condition (1) applies to a general Hermitian matrix. The graph proof uses scalar on-site terms and full-strength unitary transport. A different architecture can change both costs. No claim is made that nature minimizes edge count.

## 5. What a completed circuit can reveal

In the scalar case subtract the common on-site term. For a chosen orientation write $Z=e^{i\theta}$. Rephasing each list changes individual edge phases but preserves $Z$. Every closed walk of fewer than $M$ hops traverses each link equally often in both directions. The first directed circuit sees $w^M Z$. Its ordered product is a trace weight of the form $\mathrm{Tr}(P_0 H P_{M-1} H\cdots H P_1 H P_0)$, with the sign of the phase set by orientation. This maps directly to a finite matrix history under the [One Law representation](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean). The selection criterion (2) uses the imaginary part of this particular history. The One Law by itself imposes neither the test nor (2).

One operational check compares forward and reverse transition probabilities at small time $\tau$ in units $\hbar=1$. For $H_{j+1,j}$ defining the forward direction, the coefficient at order $M$ in $p_{0\to1}-p_{1\to0}$ is

$$
 \frac{4(-1)^{(M-1)/2} w^M\sin\theta}{(M-1)!}.
$$

Indeed the length-one amplitude first interferes with the long route of length $M-1$. At total length $M$ these are the only two routes between these adjacent sites winding once when joined. Shorter closed combinations have no phase dependence. This is a mathematical diagnostic. At orders 715 and 1287 it is a poor proposal for a small-time laboratory measurement. A shorter test is to measure controlled path interference with a calibrated phase reference.

The [explicit cycles](cycles.py) attain the minimum while replacing just one batch at each step. The [matrix replay](transport.py) tests every eigenmode on the two large scalar rings and every nonempty pattern against a stationary zero-flux counterexample. It also tests real, complex and degenerate internal sectors on smaller rings. The [companion note](Record.md) prices finite averaging and shows a count register moved by the same Hamiltonian.

## Relation to earlier work

The spectral machinery overlaps with [Godsil on average mixing](https://arxiv.org/abs/1103.2578). [Levine and collaborators, Theorem 11 and Corollary 3](https://arxiv.org/pdf/2605.04414) already give average uniform mixing for simple circulants and oriented odd cycles. See also [time asymmetry of unitary processes](https://arxiv.org/abs/1703.02542) and [short-time quantum walks](https://arxiv.org/abs/1905.03914). Here the direction of the argument is from a specific family of inspection inequalities to a constraint on all stationary states, then to an extremal graph with transported internal memory and a physical record. No priority is claimed for the cycle example or the spectral method.
