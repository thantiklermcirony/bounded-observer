# R190 · What can two observers learn from the same clock?

**Daniel John Murray · The Bounded Observer · Main physics · 26 December 2026 · Ongoing research**

[Run the demonstration](index.html) · [Core theorem](Two.md) · [Recover the geometry](Geometry.md) · [Reproduce](Checks.md) · [Lean](TwoViews.lean)

A clock can hide an important fact from one observer forever. Give a second observer a different way to couple to that clock and it can become possible to recover **every accessible energy**, even when neither observer knows the response curve of their instrument.

There is a further step. When the observers can coherently combine their inputs, the return records can determine how much those inputs physically overlap. In a finite model this is enough to predict what will happen when two separately studied controls are used together, even in an order never measured during calibration.

## The shortest way in

[Try the order experiment](index.html). Two controls have the same two energy levels. The apparatus supplies fifteen mixtures and five readings per mixture for each control. A calculation recovers their shared geometry, then predicts a new experiment. A separate calculation knows the hidden input map and propagates the original states.

| Designed two-level example | A followed by B | B followed by A |
|---|---:|---:|
| Probability of the same final outcome | $1/57122$ | $57121/57122$ |

This large contrast was deliberately designed. The result to check is that the predictions follow from the *separate* return curves and agree with the independent forward calculation. All order experiments here use synthetic data. The response law, coherent addition of labels and quantum time evolution are supplied.

## What changed about the gravity test?

R189 found a conditional detector gap at a specified energy allowance. That mathematical result stands. **We can now show why using it alone to identify gravity would fail.** In the ring example the target itself uses an accessible energy of 5. Enforcing the proposed cap of 3.75 excludes it too. A positive ordinary clock with an allowance of 5 copies the selected channels exactly.

The [battery test](Work.md) gives a second check. In the specified narrow incident band, if the R189 memory flips at least 95.5% of the time, then on matched launches the battery must charge more than 7% of the time. The cap allows zero. A high memory result with a reliably absent energy transfer would challenge the common apparatus model, including its target.

This outcome shifts the central question. What **independent** property of physical sources or spacetime fixes which clocks are possible? If the physical model permits both descriptions, even a perfect reconstruction of the accessible generator cannot choose between them.

## Reading map

| Question | Result |
|---|---|
| [Can four readings expose a hidden energy?](Four.md) | A ratio of complex differences cancels a fixed fractional-linear fixture. Its value can rule out an entire spectral gap without knowing the number of modes. |
| [Can two observers recover the clock?](Two.md) | Each cyclic port fixes a line of possible energy polynomials. Different directions determine a unique intersection. A completely dark sector escapes. |
| [How accurate is the recovery?](Example.md) | Bracketed two-level crossings recover the top energy in [4.952, 5.048]. Exact examples cover two through eight levels. |
| [Can the readings recover their own metric?](Geometry.md) | Controlled complex mixtures determine the Gram matrix up to scale, visible multiplicities and dynamics. The physical label directions need not be orthogonal. |
| [Does real equipment follow the ideal response?](Data.md) | An exploratory microwave reanalysis finds discrepancies beyond rounding. Measurement uncertainty is unknown. This is an instrument check, with no gravity inference. |
| [Where does the energy go?](Work.md) | Two matched stationary contacts link the memory record to an explicit possible energy transfer. Includes the larger-budget copy and the reset cost. |
| [Can a positive clock reproduce the density case?](Density.md) | Three positive constructions at 1.25 extra units. Matching the stipulated packet acceptance needs more than 1.22879. A local fourth-order family approximates the stationary flux as the allowance increases. |
| [Will more finite tests force the answer?](Limit.md) | A single positive kinetic law can approximate an entire fixed finite test tree at any tolerance under bounded controls. The required allowance may grow with the experiment. |
| [Can the offset be identified by gravity?](Source.md) | Five pulse windows identify the combined material source coefficients and common gain in one homogeneous reduced model. Exact compensation and hidden components with the same scaling remain ambiguous. |

## Where the original framework enters

The [exchange positivity theorem](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257) supplies a finite trace representation and its integer size. If the physical clock is represented on those states, that integer bounds the degree needed in a scan. [TwoViews.lean](TwoViews.lean) imports the theorem and proves the conditional sample bound. It also proves the uniqueness of a fitted monic energy polynomial from two sets of repeated readings under the explicit crossing hypotheses.

The remaining assumptions matter. The order prediction uses a projective instrument response, a common additive load, stable coherent mixtures, known settings, a finite degree bound and the usual time evolution. The finite reconstruction does not force those laws or imply that all of spacetime is finite. The gravity calculations use separate specified models. A physical law for how accessible clocks, fields and their sources compose is still open.

[Check the calculations](Checks.md) · [Inventory](SHA256SUMS.txt) · [Public research through R187](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-25/R182-R187.md)
