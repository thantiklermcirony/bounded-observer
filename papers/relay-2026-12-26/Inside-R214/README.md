# R214 · How much of a world can one field reveal?

**Daniel John Murray · The Bounded Observer · Main physics · 26 December 2026 · Ongoing research**

[Interactive experiment](index.html) · [Verification guide](Checks.md) · [Manifest](SHA256SUMS.txt)

Give one end of a chain of fields a controlled push. Listen only to the field you touched. In a specified class of wave systems, that one response channel can reveal **how many fields are linked, how each propagates and how strongly neighboring fields interact**. The count does not have to be supplied first. There is also a precise failure. At finite accuracy another field can hide behind an arbitrarily weak link.

This work separates two questions that matter for a theory built from observation. What can the records determine? What would compel the underlying world to have the laws those records reveal? R214 makes progress on the first and exposes a limitation of an argument for the second.

## Start with the experiment

1. [Change the geometry of just one field](index.html). Five directions miss a difference that the sixth reveals. Then inspect six frequencies that appear as only three phases on each sampling grid.
2. [Read the finite experiment](Sampling.md). With a calibrated launch, a positive mass matrix, a finite linear chain with every link active and a frequency ceiling, the first singular matrix of measured time differences gives the count. Two intervals and exact integrated readings can trade away the ceiling in the ideal calculation. Seven spatial patterns recover the ordered linear dynamics. A separate test at three scales checks agreement of the principal forms using frequencies alone.
3. [See why the test works for a wider family](Chain.md). In a regular chain of n fields, the first constraint on the family of possible visible derivatives occurs at order 2n. Its highest-order part contains the product of the propagation laws. Four sums of powers on each of six spatial lines test equality of all the normalized principal forms. This argument can allow variable coefficients. It needs access to an adequately varied family of records.

## Then remove knowledge of the hidden interaction

[The two-field comparison](Interaction.md) lets both propagation matrices and the potential vary. It explains when the equations visible through one field determine the two operators and their assignment. A linear interaction permits an exact swap. With a shared geometry, another ambiguity can arise when one fixed rotation separates the potential into two independent pieces.

[The finite comparison](Finite.md) asks whether one solution could supply enough information. If the true potential is the R213 quartic and the fit allows every polynomial potential of total degree at most four, **32 generic sites suffice** under the specified normalizations. The proof on paper uses full visible derivatives through fourth order, 70 entries per site. Neither 32 ordinary sensor readings nor an arbitrary set of sites meets that description.

The [interpolation test](mimic.txt) deliberately replaces two distinct geometries by one shared geometry. Permitting a potential of degree 66 reproduces the 32 training records exactly. The substitute fails at the withheld 33rd site. Fitting again at degree 68 matches all 33. A degree ceiling chosen independently of the observations makes a real difference to the conclusion.

## A constructive case with a Lean theorem

For two fields with interaction energy proportional to the product of their squares, one can solve directly. The matrices have nine free parameters each and the interaction has one.

| Information supplied | Result | Argument |
|---|---|---|
| Nine independent zeros and ten regular sites | Both operators and the coupling, global uniqueness under two rank conditions | [Design](Design.md) · [Lean theorem](Recover.lean) |
| Generic regular sites | 19 give local uniqueness, 20 give global uniqueness for fixed truth | [Kernel](Kernel.md) |
| Many regular sites | A linear recovery with 604 independent rows, also when the two operators agree | [Rank test](jets.txt) |
| Calibrated first operator, noisy samples and regularity bounds | Ten independent weighted equations estimate the second operator and coupling | [Weak recovery](Weak.md) |
| Only a passive analytic point trace | Arbitrary operators can reproduce it locally with suitable initial data | [Design §5](Design.md) |

These are different experiments. For example the single-phase profiles in the noisy calculation determine the second operator and coupling while leaving the first unresolved. The labels, timing, resolution, trial preparation and allowed model class all matter. The active chain experiment controls the initial state. That is why a single position can suffice there.

## Where the result stops

No experiment here assumes a common Euclidean spatial metric for the competing fields. We do assume an affine chart for the constant-coefficient experiments, a usable time coordinate, individually hyperbolic quadratic wave operators and specific coupling structures. The ordered chain count is a statement within the selected model. It cannot exclude decoupled sectors or arbitrary unseen dynamics.

R213 allowed local records to survive even with unequal cones. R214 shows how the records could expose that inequality, including an explicit way that a misleading common geometry can fit finite observations. The next physical question is why the measured geometry would agree across sectors despite these alternatives. This work does not derive that agreement, quantization, the observed particle content or gravity. The numerical tests are simulations.

## Relation to other work

Eliminating hidden variables to test which parameters are recoverable is an established research programme. See [Byrne et al. on polynomial partial differential equations](https://arxiv.org/abs/2402.04241). The [weak measurements](Weak.md) and [endpoint analysis](Sampling.md) identify their methodological sources alongside the equations. The specific results assembled here are research claims for independent review. No priority claim is implied.
