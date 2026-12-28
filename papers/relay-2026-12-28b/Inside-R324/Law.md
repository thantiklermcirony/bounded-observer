# Where the One Law enters the count

**Daniel John Murray · The Bounded Observer · R324 · Direct formal dependency**

[Overview](README.md) · [Lean file](Cut.lean) · [Axiom report](Cut-log.txt) · [Pinned One Law source](https://github.com/thantiklermcirony/bounded-observer/blob/065563740ce7f47e6f6043f13812611d0a21fc14/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean)

Take an observer with access to a complete nonempty finite complex matrix algebra. The question here is what can multiply its unnormalized return trace while still satisfying the programme's original positivity law for arbitrary numbers of copies.

For a matrix $R$ let the proposed loop reading be $W_R(X)=\mathrm{tr}(RX)$. We use the existing theorem **only_a_whole_can_be_counted**. On the full algebra this reading satisfies the One Law exactly when $R=mI$ for a nonnegative integer $m$. In particular $m=2$ is lawful. The law alone cannot require $m=1$.

The matrix $R$ here is an operator weighting a return trace. It is **not** the normalized reduced density matrix of an edge. Giving those two objects the same symbol would obscure an essential hypothesis.

## Which additional operations would fix the scale?

The new file imports **InsideKernel.Law** and proves two conditional results in the original definitions.

1. **divisible_return.** Assume $R$ gives a lawful nonzero reading. For every positive integer $k$ suppose there is an operator $S_k$ on the same room giving a lawful reading with $S_k^k=R$. Then $R=I$. The identity also admits all these divisions.
2. **inverse_return.** Assume $R$ and $S$ both give lawful readings on that room and $RS=I$. Then $R=S=I$.

In the first case $m$ has to be a positive integer $`k`$th power for every $k$. A sufficiently large $k$ makes every base of at least two impossible. In the second case two nonnegative integers have product one. The [Lean file](Cut.lean) also proves that the doubled reading satisfies the law and is distinct from the identity.

## Why this is conditional

The earlier theorem makes reversal of a journey correspond to taking an adjoint. The weighting matrix of a trace and the operator implementing a journey play different roles. Reversing a journey does **not** automatically produce the inverse of a trace weight. A positive divisible transfer operator does **not** automatically have lawful return weights at every time subdivision. For instance $2I$ has the positive square root $\sqrt2 I$ on the same room. That root is excluded as a return weighting by the integer theorem, while it is a perfectly valid positive matrix.

Also, a local observer may have access only to the flux algebra of a larger space. The [group example](Groups.md) exhibits a hidden representation index. The full-matrix law for a complete room cannot be applied silently to an arbitrary reduced reading.

## Two routes to a whole number

The [angle test](Factor.md) reaches a positive integer from a normalized independent factor measured at two openings. The One Law reaches a nonnegative integer from the trace on a full matrix algebra. To equate them one needs an identification of the physical multiplicity. For example, tensor the visible space with a hidden space of dimension $D$, act as $X\otimes I_D$ and use the unnormalized trace. This yields $`D\,\mathrm{tr}(X)`$. If that hidden space is also one leg of a maximally entangled pair across the cut, its reduced state is $I_D/D$ and contributes $D^{1-s}$ to the moment of order $s$. Thus the two readings can refer to the very same degree of freedom.

A pure uncorrelated state on that same extra space gives exactly the same unnormalized trace multiplier and no extra edge entropy. This counterexample keeps the Hilbert space, its dimension, the permitted visible operations and the return law fixed. A rule choosing the physical state matters. [The clock experiment](Clock.md) addresses the further and logically distinct step of making that count contribute to an energy difference.
