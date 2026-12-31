# Which records can a reader distinguish while returning its reference?

**Daniel John Murray · Bounded Observer · R491 · Written finite-dimensional theorem · 31 December 2026**

[Guide](README.md) · [Proof of the restriction](Lock.md) · [Finite construction](Cycle.md) · [Contrasting examples](Records.md) · [Machine checks](Kernels.md)

A stream of signals arrives at a reader inside the same energy-conserving system. Can its own phase reference help if the reader must give it back in exactly the state in which it arrived? The answer depends on the signals themselves and on what must be restored. In one case there is a complete test on the average signal.

## Experiment and scope

Consider a finite ensemble of density matrices $\rho_x$ under a specified Hamiltonian $H$ with energy projections $\Pi_E$. The prior probabilities $p_x$ are positive and sum to one. A message is independent of an initial finite reference $R$ in state $\sigma$. A device acts by an isometry preserving additive energy, possibly with fresh ancillas in energy eigenstates. We allow any such control, a degenerate classical output and discarding of residual systems. Equivalently use finite time-translation covariant channels. See the implementation argument in [Cycle](Cycle.md).

The only constrained user-supplied phase reference is $R$, and we vary both its dimension and spectrum over finite choices. Fresh stationary ancillas, memory capacity, entropy disposal, reference preparation and resetting the rest are unpriced. No external coherent drive is allowed. This is a decision problem within the finite quantum representation. It does not derive $H$, the prior or the available controls from the exchange law.

Distinguish three requirements on the **reduced density matrix** after the outcome is ignored.

1. **Average return.** The reference returns to $\sigma$ on the input $\tau=\sum_x p_x\rho_x$.
2. **Return for each label.** It returns to $\sigma$ separately on every $\rho_x$.
3. **Return conditional on the record.** It returns to $\sigma$ even after retaining a specified outcome and a label. This is stronger. We make no general sufficiency claim for it.

The first two allow correlations with outputs. For independent inputs drawn repeatedly from the given prior, average return suffices to reproduce the same single-trial statistics at every trial if earlier records are ignored. It guarantees neither independent results nor the same performance conditional on earlier outcomes.

## The average-return theorem

Take the additive group of integer combinations of the energy gaps visible in the average signal:

```math
 \Gamma=\mathrm{span}_{\mathbb Z}\{E-F:\Pi_E\tau\Pi_F\ne0\}.
```

Group the occupied energies into cells $C$ by $E\sim F$ if $E-F\in\Gamma$. Write $P_C=\sum_{E\in C}\Pi_E$ and $\mathcal P(X)=\sum_C P_C X P_C$. These are exact relations between energies. Density of a group in the real line does not imply membership.

**Theorem.** With average return, the closure of the achievable conditional probability tables on this ensemble is exactly

```math
 \left\{\,q(y|x)=\mathrm{Tr}(F_y\mathcal P(\rho_x)) :
 F_y\ge0,\ \sum_y F_y=I\,\right\}.
```

The outcome set is fixed and finite. Closure means arbitrarily accurate probabilities with an exactly restored average reference at every finite stage. An optimum in this set need not be attained by a single finite device.

**Stronger return.** The same conclusion holds for return on every label provided a single covariant preprocessing map takes every $\rho_x$ to $\tau$. This is a sufficient condition. Without it the average theorem is still an upper bound. It can be strict.

### Restriction by a spectator

The mean $\tau$ is block diagonal in the cells. Choose a positive-weight eigenbasis $\xi_j$ of its support, respecting those blocks, with eigenvalues $w_j$. Give a spectator basis vector $|j\rangle$ the energy $-e_{C(j)}$, the negative of one representative of the cell of $\xi_j$. A common shift is harmless. Purify the mean as

```math
 |\Omega\rangle=\sum_j\sqrt{w_j}\,|\xi_j\rangle |j\rangle.
```

Every total energy in this vector belongs to $\Gamma$ up to a common shift. The reader acts on signal and reference alone. Its reference marginal returns by hypothesis. [Residual symmetry preservation](Lock.md) implies that the spectator and classical outcome together have no coherence at a gap outside $\Gamma$.

Let $B_y$ be the effective signal effect given the independent initial reference. The spectator block at outcome $y$ has entry $j,k$ equal to $\sqrt{w_jw_k}\langle\xi_k|B_y|\xi_j\rangle$. For distinct cells the spectator gap is outside $\Gamma$, forcing this entry to vanish. Thus on the supporting subspace all effects are block diagonal. Each input lies in that subspace because all priors are positive. The resulting tables are in the stated set, which is compact by finite dimensionality.

### Attainability by a reader operating in a cycle

[Cycle](Cycle.md) gives a constructive proof. In a short fraction of turns the reader uses incoming signals to establish the phases present in their mean. It then makes a large finite number of readings. In each energy cell it transfers energy differences to its finite register and performs the desired measurement on degenerate labels. Each reading consumes a separate part of the register. At the end it discards the register contents and starts again. The initial reference includes the stage, distributed uniformly with the appropriate register state at every stage. The whole reference marginal is stationary exactly. The output statistics approach the chosen table as the register and cycle grow. Under the common preprocessing condition, the transition of every stage marginal is independent of the input label, giving the stronger return.

## How it connects to the original observation law

[R489](../Draft-R489/Main.md) reconstructs each mixed spectral comparison from returns of products of rank-one tags and powers of a supplied generator. For a known mixture of such tags the presence of a mean coherence can be read from $`\mathrm{Tr}(\Pi_E\tau\Pi_F\tau)=\|\Pi_E\tau\Pi_F\|_{\rm HS}^2`$. Interpolating the spectral projectors on the occupied levels is sufficient. The classification uses equality of gaps and composition of allowed shifts. No metric for physical space is required. Choosing an energy generator, energy conservation and access to these comparisons remain physical premises.

In practice a tiny unrecognized coherence or a small change in an exact resonance can change the limiting answer. The [finite budget](Cycle.md) displays one cost of approaching it. Nothing in this theorem lets an observer infer a zero from an arbitrarily noisy finite sample.

## Relation to earlier work

[Lai and Zhang, Theorem 1 and Eq. 2, preprint submitted 18 December 2026](https://arxiv.org/abs/2612.29838) give the residual symmetry restriction, including discrete periods. [Shiraishi and Takagi, Theorem S.24](https://arxiv.org/pdf/2308.12338#page=22) give approximate state conversions with exact correlated catalyst return under the corresponding mode inclusion. [Åberg's catalytic coherence](https://arxiv.org/abs/1304.1060) uses shift overlaps preserved across repeated operations. The inference pursued here concerns the entire classical decision table, with a spectator for the converse and a finite cycle for attainability. We do not claim priority for those underlying results or assert that no equivalent decision theorem exists.
