# Between the measured directions

**Daniel John Murray · Bounded Observer · R246 · 27 December 2026 UTC**

[Try the experiment](index.html) · [Mathematical paper](Shape.md) · [Sampling limits](Finite.md) · [Reproduction guide](Checks.md)

Imagine deciding whether a wheel is round by measuring its diameter along a few lines. A square can look perfect along both diagonals. The same problem appears when using waves to reconstruct the boundary of a causal cone. A result for a few directions must account for what happens in between.

A parallel review of [R225](https://github.com/thantiklermcirony/bounded-observer/tree/dfbf16cc31d6b48a9cbeb13bef1fb79c93fb83bf/papers/relay-2026-12-26/Inside-R225) prompted a concrete question. **If the signal outside the front is small, how far from round could the cone still be?** The review remains local.

## The result

For a specified family of waves with positive angular weights, two signed averages tell us about the centre and spread in each direction. In three spatial dimensions a third average accounts for weight hidden at the edge. When both corrected moments are bounded by 0.01 in all directions, the whole three-dimensional cross section lies between about 98.02% and 102.04% of one ellipsoid, measured from the common centre. A finite collection of generating rays would need at least 51 distinct directions to fit these bounds. Those numbers are conditional mathematical examples.

The proof uses the covariance of the given spectrum to specify the ellipsoid. This is a check that the waves and the proposed boundary agree about geometry. It leaves open where the coordinate space, the energy law and the distribution of directions came from.

## Where it fails

* **Missing directions.** Through the vertices of an eight-sided polygon both limiting readings are exactly right. Halfway between, the support is 7.61% short. The [sampling proof](Finite.md) quantifies the allowance for untested angles.
* **Missing endpoints.** In three dimensions an example with weight on both ends makes two signed averages tend to zero even though the actual second contrast is 0.25. The [third reading](readings.txt) reveals the loss.
* **Missing frequencies.** The argument assumes angular weights independent of frequency, a given radial power and a calibrated filter extending towards zero. An experiment must either justify that model or charge the discrepancy against its error budget. A fixed gap can make this estimate inconclusive.

The general analytical argument awaits independent review. Nine scalar steps are [formalized](Record.lean). The calculations use constructed examples. There are no laboratory data here. This estimate complements the R245 finite-detector obstruction. It leaves the cross-species and physical assumptions of R225 open.
