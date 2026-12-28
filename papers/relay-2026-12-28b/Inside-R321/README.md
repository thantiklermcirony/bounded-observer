# Can we explain the difference by changing the ruler?

**Daniel John Murray · The Bounded Observer · R321 · 28 December 2026 · Research for review**

[Four directions](Rays.md) · [Three-axis sampling](Axes.md) · [Alternative dynamics](Derivative.md) · [Lean](Rays.lean) · [Reproduce](Checks.md)

Imagine two observers who calibrate their controls differently. One stretches one axis, tilts the other and amplifies some waves much more than others. Can they still agree that the experiment has detected a real discrepancy?

In one class of instruments the answer is yes. Apply four spatial patterns to a two-component field. For each pattern read the response to the first input, the second input and their coherent sum. From these twelve numbers form a squared cross ratio. A common change of basis and a separate overall gain for each pattern cancel. The four spatial patterns are linked by the addition of phases.

| Array side | Forward lattice curl | Linear phase normal | Forward curl with frequency-dependent recalibration |
| ---: | ---: | ---: | ---: |
| 6 | 3 | 4 | 4 |
| 8 | 3.414214 | 4 | 4 |
| 24 | 3.931852 | 4 | 4 |

The [time-domain replay](rays.txt) uses a half time unit per drive and includes 48 additional common frames. The third column of predictions is a deliberate control. Allowing a different instrument transformation at every frequency defeats the distinction. The [proof](Rays.md) specifies what must remain fixed. For a known finite range and a stated symmetry and staggering class, it also gives a finite list of patterns that no such stencil can pass exactly at every tested wavelength. The guaranteed differences may be far below practical resolution.

## What changed in the underlying model?

* [Reading three directions](Axes.md). Hiding a weak discrepancy until order $2m$ on three axes requires exactly $m$ channels when the same internal directions can serve different axes. Requiring cubic symmetry and an invariant detector raises the count to $m+2\lfloor m/2\rfloor$. Testing oblique directions additionally exposes how the lattice defines a conserved flux.
* [Changing the physical energy](Derivative.md). Local filters can raise the order of agreement as far as a chosen finite target by increasing their range. One construction keeps the original gauge transformation, curl and divergence constraint. It changes the field energy. The direct force and detector in the four-direction experiment have to be specified separately. A change to the cost of a flux does not automatically change the null directions of a drive applied to the original constrained field.

The [11 Lean statements](Rays-log.txt) verify the algebra of the invariant, the tolerance comparison and the polynomial root count. The physical response, dimension bounds, filter constructions and angular estimates have proofs on paper. All readings are synthetic.

## What this means for the programme

The same calibration question arises in describing a human observation and a physical instrument. Which parts of the comparison can a second observer reproduce after changing conventions? Here there is a precise answer for four measurements of direction. The larger task is to derive the calibrations and interactions that observers in the model can actually build.

The study assumes a cubic periodic grid, a chosen spatial derivative, phase registration and controlled access to the source and detector. A discrepancy on that grid is not evidence of a physical lattice or of a failure of Euclidean geometry in nature. No measured law of gravitation follows from this test.
