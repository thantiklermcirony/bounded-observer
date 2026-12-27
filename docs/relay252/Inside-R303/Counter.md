[Reading edition](../README.md) · [R303 overview](../R303.md) · [Original source](../../../papers/relay-2026-12-28/Inside-R303/Counter.md) · [Experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R303/index.html)

# A finite counter replaces the external phase standard

Daniel John Murray · R303 · 27 December 2026 UTC · [Exact finite tests](../../../papers/relay-2026-12-28/Inside-R303/counter.py) · [Results](../../../papers/relay-2026-12-28/Inside-R303/counter.txt)

A reader may be unable to superpose zero and one particle in an isolated packet. It can still interfere **a particle arriving now** with **a particle already held inside the reader**. The two alternatives have the same total charge.

**Five coherent number levels suffice for the entire eight-site experiment, however long it runs.** They reproduce the outcome probabilities of *any* ideal adaptive single-packet reader with classical feedback and no retained quantum memory on the outgoing light. They start empty. This does introduce a quantum memory of a very particular kind. Five is optimal for a universal version of this task. The proof does not impose a five-state lower bound on the particular 70 emitted states.

## The general task

A stream of qubits has occupations zero and one. Its density operator commutes with total occupation, with support in sectors $0,\dots,w$. Coherence within each sector is allowed. These conditions hold on tracing out an emitter initially at fixed total charge $w$ with number-conserving dynamics. The reader acts once on each packet in order.

The target reader can use any ideal packet POVM, switch it using earlier outcomes and keep the full classical transcript. It has no persistent quantum memory. The simulator has no external particle-number phase reference. Its operations preserve total charge including ancillas, which start in definite charge or invariant mixtures. Its classical outputs are invariant. It can implement arbitrary rotations **within** each degenerate total-charge space. The body cannot be accessed. All other persistent quantum systems count as part of memory.

## Sufficiency of $w+1$ coherent levels

Resolve the ideal packet measurement into rows $\langle f_y|$ with $\sum_y|f_y\rangle\langle f_y|=I$. Feed the original coarse outcome to the ideal feedback rule if necessary. Start a counter in $|0\rangle$ and for each incoming bit $b$ use the instrument

```math
 K_y |k,b\rangle=\langle f_y|b\rangle\,|k+b\rangle,\qquad k+b\le w .
```

At a fixed total $j$ the alternatives $|j,0\rangle$ and $|j-1,1\rangle$ are orthogonal inputs with the same total. The completeness relation makes the columns of outcome amplitudes orthonormal. Distinct totals end in orthogonal counter states. Thus the maps are complete on the reachable space. Implement by an isometry into the counter times a neutral outcome pointer, followed by an invariant pointer read. The unused overflow input can be routed to an extra flag with the excess particle left in a discarded port. **Do not measure the intermediate counter.**

For any fixed fine transcript, a basis history $b$ ends as $c(b)|N(b)\rangle$, where $c(b)$ is precisely the product of the ideal row amplitudes along that path and $N(b)$ is its occupation. For clarity, the final counter ket is indexed by the integer occupation alone. Tracing the counter retains every cross term $\overline{c(b)}c(b')$ with equal totals. Unequal totals never had coherence in the allowed input. Summing the fine outcomes gives the requested transcript probabilities exactly. Feedback has caused no difficulty since the entire row sequence is fixed on each leaf.

Consequently the [binary policy](Pair.md) needs only a five-level coherent counter in place of arbitrary charged packet rotations in the original eight-site model. It can recover a bit from any specified pair of the 70 configurations with average error at most 0.000024192 at 768 packets. This does not turn a binary policy into a decoder for the whole alphabet.

## Necessity in the universal task

Let $n\ge2w$. Require exact simulation even just of the nonadaptive $X$ measurement on all packets, including the full transcript distribution, for every density matrix of total weight **exactly** $w$. On this sector each transcript effect is rank one, and the all-plus effect has nonzero entries on every basis string.

Refine the physical implementation by resolving initial invariant mixtures into definite-charge vectors and each discarded environment into definite-charge basis vectors. This gives a positive decomposition of the all-plus effect into path effects on the input sector. Each nonzero term must be a positive multiple of that same rank-one effect. Indeed, any vector in its kernel has zero squared output in every refined path. Choose one nonzero path. Every weight-$`w`$ string has nonzero amplitude on that path.

Cut the stream just after $w$ packets. On this fixed refined path, the memory charge equals the arriving prefix charge plus a path-dependent constant. All ancillary input and discarded charges along that path are fixed. Prefixes of charge $0,1,\ldots,w$ all admit completions of weight $w$. None can have zero memory vector, since its completion must have nonzero amplitude. These $w+1$ vectors have distinct charges and are orthogonal. Hence the persistent quantum dimension must be at least $w+1$. Unlimited classical records do not remove this requirement. The proof assumes a finite instrument, no initially shared resource with later packets, and no charge-bearing side system carried outside the stated memory.

## Alternative cost with no memory between packets

Give each visit a **fresh**, phase-aligned reference with normalized real amplitudes $c_0,\ldots,c_{L-1}$ and overlap $r=\sum_{j=1}^{L-1}c_{j-1}c_j$ in $[0,1]$. Implement the desired qubit effects within each fixed joint total, taking the corresponding principal submatrix at the endpoints. Summing over that total gives the original diagonals and multiplies each off-diagonal by $r$. Thus the entire adaptive experiment is equivalent to the ideal one on a stream subjected to independent local dephasing. This follows transcript by transcript, with the same $r$ for each visit, including count visits where it makes no difference.

One dilation of this dephasing sends a marker to $|0\rangle$ on empty input and to $r|0\rangle+\sqrt{1-r^2}|1\rangle$ on occupied input, leaving the bit intact. The all-zero marker component of a fixed weight-$`j`$ block is $r^{2j}$ times the original density matrix of that block. The others contribute a positive operator. On the allowed mixture the noisy state therefore dominates $r^{2w}\rho$. Every event probability differs from its ideal value by at most

$$
 1-r^{2w}.
$$

This bound depends on the number of particles and holds for arbitrarily many packets, though **the number of fresh references consumed can grow**. For $w=4$ and the triangular amplitudes in [Reader](Reader.md), 256 levels add less than 0.001 to decision error. The five-level counter avoids all those fresh phase preparations at the cost of keeping charge coherence from visit to visit.

## What is physically assumed

Conservation here is of a number. A charge reservoir need not be a functioning clock. The arrival schedule, known interactions, adaptive classical processing, maintenance of coherence and control within equal-charge spaces are given. This does not price energy, establish timekeeping from the same Hamiltonian, or account for measurement reset. The counter starts blank and can end with particles. There is no claim that it is returned unchanged. For background see [Bartlett, Rudolph and Spekkens on quantum reference frames](https://arxiv.org/abs/quant-ph/0610030) and [Åberg on coherent reservoirs](https://arxiv.org/abs/1304.1060).

The replay compares every matrix element for every fine outcome in four adaptive examples of up to eight packets. It uses Gaussian integer amplitudes represented exactly at this size, with the common power of two removed. The proof above covers all stream lengths and arbitrary local effects.
