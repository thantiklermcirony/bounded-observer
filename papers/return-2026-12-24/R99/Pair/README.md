# A local measurement of a whole-device return ratio

[Research map](../README.md) · [Proof in Lean](Pair.lean) · [Axiom report](Lean-log.txt) · [Hamiltonian and derivation](../Dynamics/README.md) · [Numerical replay](../Dynamics/results.txt)

The [original law](../../R96/Origin/InsideKernel/Law.lean) counts closed paths. How much of that count can a local observer recover? For the phased exchange in [Dynamics](../Dynamics/README.md), one pair of correlations determines the entire sequence of **normalized even-power returns**. Absolute phases and the energy zero drop out.

Write the four basis states in the order $00,01,10,11$. The operation $U$ keeps the two outside states fixed and interchanges the two middle ones with the same unit phase $q$. Begin with the first bit zero and the second uniformly mixed. After one step the second bit is zero and the first uniformly mixed. Projectively measure $X$ on the first bit, keeping the result $m$. Wait another $2n$ steps. In separate trials read the first bit along $X$ and $Y$. The complex correlation is
$$
z_n=\mathbb E[mx]+i\mathbb E[my]=(q^2)^n.
$$
Ignoring $m$ gives zero transverse signal. Keeping it determines $z_1$, hence $z_n=z_1^n$. For any nonzero scalar multiple of the represented step, with return function $W$,
$$
z_1^n=\frac{2^{2n}W(g^{2n})}{2W(g)^{2n}}-1.
$$
The physical ambiguity in the scalar is a unit phase. The ratio is algebraically insensitive to any nonzero scalar.

The Lean proof checks the trace law for full four-by-four complex matrices, unitarity, the action on the prepared state, every even power, the two unnormalized post-measurement branches, cancellation or retention of the first result, and the normalization. Its final theorem assumes a representation of the given form and the trace identification, and derives both the return law and this identity. The expression $2(\rho_{20}+\rho_{31})$ is the first qubit's $X+iY$ expectation in zero-based indexing. The projection and Born interpretation, tensor split, timing and chosen interaction are physical inputs.

A direct falsification is a reproducible violation of $z_2=z_1^2$ outside experimental errors under the same idealized protocol. Effects of decoherence, pulse errors and clock drift have to be bounded before attributing such a violation to the interaction. This relation does not imply that any observer can recover the full law from arbitrary local records. The [spare-register result](../Capacity/README.md) gives a separate protocol with no intermediate readout.
