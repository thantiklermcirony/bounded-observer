# The formal boundary and earlier work

[Lean source](Erasure.lean) · [Axiom reports](Erasure-log.txt) · [How to compile](README.md)

## What is formal

The seven real numbers in the structure Coeff represent **one fixed entry** of seven traceless stiffness matrices in kinetic coordinates. The real coefficient identities apply to every entry. No simultaneous eigenbasis is needed to apply them.

| Lean statements | Scope |
|---|---|
| tree_iff, six_iff, form_iff, erased_iff | Equivalence of the six sums, alternating pattern, six sampled quadratic values and vanishing quadratic polynomial |
| residual, error, exact_values, seventh, sharp | Signed corner relation, entrywise bound, hidden coefficient, seventh setting and sharp algebraic witness |
| productResponse | Polynomial identity after supplying the sines and cosines of the three labels |
| planeEnergy, planeBound | Sum of squares used in the finite probability estimate |
| readings, metric | Paired proportionality on a supplied set and exact reconstruction of the six quadratic coefficients |
| rectangle | Negative product for two distinct positive speeds |
| fixed_axes, extra_step, added_acoustic | Commutation of two matrix pencils in one matrix, trigonometric identity for the eighth step and cancellation of its acoustic contribution |
| incompatible, nonzero | The concrete two-by-two commutator entry and its rational value |

The 20 reports use only the usual Lean axioms. The interpretation of traceless entries, momentum sampling, detector statistics, support analysis, continuum passage, operator estimates, spanning-tree generalization, force access, common basis construction and minimality by dimension count remain written proofs. The algebra of the signs does not construct a physical signal or a space.

## Related results

The connection between the absence of polarization splitting and a single cone has important precedents. [Lämmerzahl and Hehl](https://arxiv.org/abs/gr-qc/0409072) derive a light cone under a local linear vacuum constitutive law and absence of birefringence. [Liberati, Visser and Weinfurtner](https://arxiv.org/abs/gr-qc/0510125) study two coupled condensate modes tuned to share a limiting speed and examine short-wavelength departures. Neither the general idea of a common cone nor the possibility of later dispersion is a priority claim here.

Our finite questions concern the seven displacements of [R404](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-30/Draft-R404/Transport.md). Which projected reactions test the continuum criterion of [R225](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-26/Inside-R225/Signs.md)? How much microscopic disagreement remains? Can we read it with the [finite clock of R463](../Draft-R463/README.md)? The answers use a specified translation structure and family of dynamics. No claim of priority for the specific tests has been established.
