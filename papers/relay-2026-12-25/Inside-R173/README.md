# Can a clock and a rod agree for the wrong reason?

**Bounded Observer · Daniel John Murray · R173 · Main physics programme · Ongoing research**

[Try the experiment](index.html) · [Main paper](Phases.md) · [Combined Lean proof](Interval.lean) · [Verification](Checks.md)

Imagine a laboratory moving past you. Its clock changes rate and its measuring rod changes length. It sends out a wave and measures the returning phase. Can that one measurement tell which part changed?

**No.** A change in the rod can hide the clock error exactly. With a second signal that carries a different rest energy relative to the test frequency, the same adjustment generally fails. Under the explicit assumptions in the paper, the two measurements together recover the clock factor and a Lorentzian interval. No preset spatial right angles or synchronization of distant clocks are required.

The proof begins with more than a bounded observer. It assumes a translation space, independent free propagation laws, phase and group velocity, shared apparatus response, access to specific comparisons, and agreement of measured phases under motion. The experiments are conditional tests. The project has no observations establishing all of these assumptions jointly.

## What changed after R172

A faster clock or a more accurate internal exchange can still carry signals with different propagation laws. This leaves a central problem. What could observers measure about the motion of their whole laboratory to distinguish those possibilities?

1. **Use phase.** At one frequency, compare closed paths assembled from several signals. A first-order null measurement recovers one linear map from velocity to wave covector. A second-order test across two signals fixes the relation to the same clock. This selects a common quadratic dispersion on the covered branches. A finite-motion comparison then determines the interval. [Derivation and failures](Phases.md) · [Lean conclusion](Interval.lean)
2. **Check the forces.** An isolated apparatus can move after restoring all its internal parts at zero total momentum. This happens in an [ideal converting carriage](Carriage.md), a [smooth three-particle system](Smooth.md) and [quantum examples](Quantum.md). Requiring two particular cycles to have no first-order drift fixes a familiar correction to a moving pair interaction, in the model class tested.
3. **Ask what is balanced.** In a specific interacting scalar field class, a balance at rest for an unknown local density can recover the energy-current law previously used in R171. Without the kinetic and mixing conditions, a two-speed fluid can keep its balance too. [Field proof](Bulk.md)
4. **Return with another kind of matter.** One calibrated reference can test an unknown branch on a two-leg route. An atom's internal transitions can all agree while its mechanical energy law is wrong. A calibrated reference or suitable sums and differences can close that gap. [Moving matter](Matter.md)
5. **Look for an independent observation.** A turn exposes a phase contribution hidden on straight routes. A replay of twelve published cesium measurements shows the scale of experimental sensitivity and a calibration discrepancy in the source. It tests a related rotation effect. [Evidence and limitations](Rotation.md)

## How much of the framework has closed?

The strongest formal result here is [Interval.spacetime](Interval.lean). It derives a common clock rate squared and the interval identity on a tested displacement by chaining the route, response, dispersion and moving-phase implications. Extending the result to a spatial patch uses enough displacements to determine a quadratic form. The word “common” applies to the coupled measurements actually supplied.

What remains undetermined includes the availability of the measurements, the origin of a common clock response, the constants in the dispersion, the selection of matter and its interaction laws, quantum field dynamics, gravity and the emergence of observers. The counterexamples rule out several shortcuts.

The next demanding check is to put the phase reference, clock, converters and receiver **inside the same interacting model**. Measure the full moving cycle without programming the desired dispersion into a control. An apparatus that silently carries the entire propagation medium can pass every closed comparison while the exterior law stays arbitrary. A successful test has to account for that loophole, the costs of changing charges and any unmeasured field current. [What was actually checked](Checks.md)
