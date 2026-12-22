[All studies](../../ORDER.md) · [Original source](../../collection/Inside-Comparison/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# When can a reader tell what changed outside it?

**Daniel John Murray · The Bounded Observer · Research in progress · 22 December 2026**

[Interactive experiment](../../collection/00-COMPARE.html) · [Joint theorem](../../collection/Inside-Comparison/Convergence.lean#L92) · [Checks and scope](Checks.md) · [Earlier programme map](../../collection/00-EXPLORE.html)

Imagine two machines answering a question about the world. One is connected to a hidden switch. The other has no access to the switch and remembers only its past answers. Given the right update rule **every possible sequence of passive answers has exactly the same probability on both machines**. Reading for longer cannot separate them.

Now secretly change the wiring, or perform a sham change, using a concealed fair coin. Ask the reader to guess which happened. In a specified three-component versus four-component model, a reader of twelve ordinary answers gets **64.12% correct** with the best fixed split. A reader that can change the quantum measurement as it goes can achieve **69.36%** with a different split. A generator with no causal access to the command scores **50%**. [See the protocol, exact probabilities and failure controls.](Intervention.md)

## What comes together in the proof

Start with two sets of trips with a composition rule and an order-reversing operation and their complex return weights. The [exchange law](../../collection/One-Proof/InsideKernel/Law.lean#L107) requires positivity for every finite complex mixture of the specified exchange histories. Each nonzero law [has a finite matrix representation](../../collection/One-Proof/InsideKernel/Law.lean#L257). Its identity weight is the dimension. Call the two dimensions $n,m$. The same form of law is used twice. Nothing in it forces the two sizes to differ.

The combined Lean theorem [Together.compare](../../collection/Inside-Comparison/Convergence.lean#L92) uses those very integers throughout. It includes a representation and neutral-source result, an all-time statement about the specified comparator, an inference rule from constrained moments, a unique calibrated law over histories for unequal sizes, the effect of reversing the second segment of a history, bounded composition, a finite count threshold and a two-site matrix identity. The theorem uses definitions and lemmas across the included sources. Its hypotheses and conditional clauses remain part of the conclusion.

| Starting point | Consequence | What must still be supplied |
|---|---|---|
| Two neutral pairs per source and the [earlier identity](../../collection/Inside-Cycles/Cycle.lean#L45) | A specified exchange observable acts as $1/n$ on the neutral space | Source preparation and access to the interaction |
| [Matched arms](Carrier.md) and a blank | The two answer amplitudes stay in ratio $m:n$ at all times when a response exists | Positive readiness, matched transport and the readout rule |
| [Consistent forecast](../../collection/Inside-Comparison/Flow.lean#L49) and reciprocal fixed odds updates | Exactly one probability for every sign history | The allowed updates and equal initial odds |
| [Recombination](../../collection/Inside-Comparison/Fringe.lean) with probability $D$ at the difference port | The centre dips at even $k$ exactly if $(k+1)4D(1-D)>1$ in the stated count model | Coherence and a balanced block in the count experiment |
| [Weak-contrast limit](Potential.md) of that same law | October Eq. 237 and its threshold emerge without inserting a Gaussian instrument | The scaling and interpretation of the variable as evidence |
| [Strongest local consistency test](Gap.md) on a line | Known pair creation, motion and disappearance rates after a change of coordinates | A choice to run the resulting stochastic dynamics with specified clocks |

The plainest common number is $v=2mn/(m^2+n^2)$. It gives the overlap of the two possible ready states and the interference reading $D=(1-v)/2$. After $k$ fixed readings, $v^k$ gives the mean remaining conditional standard deviation of a hidden sign. It also gives the mean parity in the unconditioned boundary model. The agreement is exact. These are different operations, and the derivation specifies when the correspondence holds.

## Reading order

1. [The main argument](Potential.md) goes both ways between a quantum instrument and an observer's predictions. It derives the smooth limit, distinguishes adaptive readings and gives a finite calibration test.
2. [Concealed swap](Intervention.md) turns passive ambiguity into a proposed experiment. [Control tests](Control.md) show how bias and loss can fool a measurement.
3. [Building the arms](Carrier.md) gives exchange constructions. [Keeping a record](Retention.md) proves a finite reading window, a repeat-read bound and a cost in occupied energy levels.
4. [Checking correlated answers](Witness.md) handles arbitrary correlations within a reproducibly prepared block. [The spectrum](Gap.md) supplies its stability bound. [Partial access](Fragment.md) explains how well a reader can recover a global parity and what that predicts about relaxation.
5. [Reproduction ledger](Checks.md) distinguishes formal statements, analytic proofs and calculations. The earlier [single-law reconstruction](../../collection/00-OPEN.html), [internal paths](../../collection/00-INSIDE.html), [matter](../../collection/00-MATTER.html), [neutral cycles](../../collection/00-CYCLES.html) and [manuscript comparisons](../Collective/Sources.md) remain intact.

## The open physical question

The observer's update law in this model is much more constrained than its physical implementation. A trivial trip represented by the identity matrix works in every dimension. The [clock counterexample](../One-Proof/Counterexample.md) shows how distinct dynamics can evade a restricted reader. Two different rate choices in [the pair test](Gap.md) preserve the same records and equilibria. A hypothesis of universal dynamics has to address all three examples.

The next physical target is a single autonomous interaction realizing the sources, the matched readout, the reference clock, fresh preparations and a specified route to relaxation, with an independently measurable rate. A common law must explain which operations are available and how the resources are replenished. The present proofs do not select that law, the matter content or constants of our universe, gravitational and cosmological evolution, the origin of life or subjective experience. No new physical trials were conducted for this edition.
