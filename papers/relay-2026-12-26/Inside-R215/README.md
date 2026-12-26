# R215 · Which worlds can keep a record?

**Daniel John Murray · The Bounded Observer · Main physics · 26 December 2026 · Analytical draft**

[Interactive comparison](index.html) · [Verification and files](Checks.md) · [Numerical diagnostics](run.txt)

An observer needs something to last long enough to be read. A disturbance that keeps propagating can carry a signal away from its source. What makes a record stay near a reader? Must every field then share one propagation speed?

**The answer for a stored bit is no.** Two interacting classical fields can exchange an internal charge while each keeps the same binary answer readable indefinitely in a finite region. Their wave fronts travel at speeds one and two. Both fields start with the answer. A reader is represented by a specified measurement of a region. The model supplies the fields, a common lab coordinate system, a spatial norm, the attraction and the symmetry.

## Read in order

| Step | Question | What the calculation establishes |
|---|---|---|
| 1 · [Escape](Escape.md) | Could the R213 waves already do it? | A moving reader uniformly inside all wave cones loses any sustained local energy floor in the isolated decaying massless quartic model. |
| 2 · [Mass](Mass.md) | Would mass fix that? | For an observer at rest with no mixed time-space terms, adding nonnegative quadratic mass and mixing still gives vanishing time-averaged local energy. |
| 3 · [Binding](Bind.md) | What can hold a record together? | For the given attraction, a gap between signed charge and energy forces both local signs when the exterior overlap is small. Radial symmetry gives an all-time radius. |
| 4 · [Stability](Stability.md) | Would loss of perfect symmetry destroy it? | Near the energy-minimizing set, small general initial disturbances allow continued readout with a movable centre. This argument uses a different class of initial states. |
| 5 · [Forecast](Forecast.md) | Can a short test predict which regime we are in? | With the other parameters fixed, one early amplitude from one field bounds the attraction tightly enough to forecast the signs in a second preparation. |

## What the three trials separate

Two independent signs can coexist because the attraction responds to intensity. Turning the attraction off with the same initial data lets charge spread out. In the shared trial a linear interaction also makes the direction of rotation observable across fields. The fields exchange charge, with the sum conserved. This trial starts with a common sign and a small imbalance.

The [run](run.py) samples a ball of radius 80 to time 400. At the finer spacing, the two signed local charges in the shared trial stay above 0.9574 and 0.9499 times the reference charge at the sampled steps. The [analytical guarantee](Bind.md) uses a much larger radius of 7,226 for this preparation. The [calibrated guarantee](Forecast.md) works at radius 10,000 for a range of attractions. These radii are sufficient upper bounds on the size needed. No physical measurements were made.

## What changes for the programme

R214 asked which hidden laws can be recovered by probing a visible field. The linearization of this example has the two-field chain of that calculation. It misses the interaction responsible for binding. The separate finite-amplitude trial tests precisely that missing coefficient.

The broader inference from finite memory to a single propagation geometry fails under these assumptions. Any stronger argument has to identify an additional operational need. A useful next test is whether these same dynamics can support a moving clock, a write into a blank receiver, or a comparison and repair cycle. The present charge gap already forces both global signs at launch. It cannot be used as evidence that the other field learned a previously unknown bit.

The [37 Lean statements](Checks.md) check parts of the arguments. The continuum estimates and the stability proof are analytical work for review. No claim of a derivation of the physical laws of our universe is made.
