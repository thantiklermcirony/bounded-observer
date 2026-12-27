# One change, nine sites

**Daniel John Murray · The Bounded Observer · R253 · 27 December 2026 UTC · Research draft**

[Try the experiment](index.html) · [Local inference theorem](Pin.md) · [Ring application](Ring.md) · [Replay](Checks.md) · [Inventory](SHA256SUMS.txt)

Imagine two rings with identical equilibrium records. Even the mean cost of every pattern of phase kicks agrees. Yet a wave can travel very differently around the two rings. This is the obstruction found in [R251](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/relay-2026-12-27/Inside-R251).

Change the energy at a single site and prepare the new ground state. In the specified family **an observer measuring at most nine consecutive sites can now infer the asymmetry of the entire ring**. Five static averages suffice, even when the strength of the change is unknown. Increasing the size of the ring does not increase this observation window. The required precision and preparation cost can still change.

## What connects the results

The energy cost of a perturbation is nonnegative in equilibrium under the stated population condition. Choosing the measurements carefully makes that same cost answer the identification question. For a unique ground state, a coefficient direction has zero cost precisely when a small change along it leaves the whole ground-state record unchanged.

| System | What can be inferred | Limitation |
| --- | --- | --- |
| Commuting candidate terms and a finite positive-temperature Gibbs state | Independent commutators with the added local term guarantee recovery of the coefficient ratios from nearby measurements. | The list of terms and form of the perturbation are supplied. |
| Half-filled R251 ring with first and second neighbour hopping | A single pinned ground state yields both coefficients relative to the pin using at most nine sites. | The pin changes the state. There is no absolute time unit. |
| Six-site version of the ring test | One complex equation worked in 616 cases. | The denominator must be resolved. Its general nonvanishing is open. |
| Interacting spin chain at positive temperature | Three sites suffice for the field and interaction relative to a transverse pin. | Infinite temperature destroys the signal. |

## How far this goes

The earlier source construction in R252 can compare a general visible spectrum given a special coupling. Here the perturbation is an ordinary one-site term. The results use different assumptions. This study learns coefficients in a specified family. It cannot choose the family, explain its origin or prove that nature has a single speed.

The [11 Lean statements](Record.lean) formalise parts of the algebra. The full proofs are on paper. The [checks](Checks.md) include simulations, a wrong-detector example and a system with two different laws and the same record. There has been no experimental confirmation or independent human review.
