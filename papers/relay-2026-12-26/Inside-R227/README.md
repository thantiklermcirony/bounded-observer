# The recorder is part of the experiment

**Daniel John Murray · The Bounded Observer · R227 · 26 December 2026**

Ongoing mathematical research. Analytical drafts, selected machine-checked arguments and numerical experiments on constructed models. No laboratory or astronomical observations are claimed.

[Interactive replay](index.html) · [Main theorem](Pointers.md) · [Stored records](Windows.md) · [Coupled evolution](Evolution.md) · [What was verified](Checks.md)

## First look

Can a physical recorder infer the spacetime in which it was writing if it has no calibrated clock and its own energy affects that spacetime?

**Yes, locally in a specified model.** Fourteen real wave components interact with a fluid containing internal pointers. One wave advances a counter. The others leave entries in the material during successive counter windows. The same coupling changes the equation for the waves. The waves and material both gravitate. No clock outside the model schedules the writes.

After the windows close, the entries supply averages of thirteen squared ratios. In the ideal limit, enough independent changes in those ratios determine the local light cone and relative clock rates. Only one global unit remains. Including the recorder's operation is essential to this inference. It gives the relation between a counted interval and the intensity of the reference wave.

The calculation assumes the scalar wave law, the counter coupling, stable internal states, smooth material labels and enough independent data. Geometry is reconstructed **inside this class**. The existence of observers alone has yet to explain those laws or the availability of the apparatus.

## The shortest route to the result

| Read | What to look for |
| --- | --- |
| [1 · A record left by the waves](Pointers.md) | The common potential cancels. A rank condition fixes the direction of a matrix at each event. Its divergence forces the otherwise arbitrary multiplier to agree across events, up to one unit. The last implication is proved in Lean. |
| [2 · Read after the writing ends](Windows.md) | Several pointer tags replace continuous monitoring. A spare tag keeps the total interaction unchanged. Finite resolution and statistical sampling impose a steep cost. |
| [3 · The same model run both ways](Evolution.md) | The wave and fluid equations evolve a directional geometry. The inverse uses completed records and material labels, withholding the metric and numerical wave numbers. It assumes the paired mode structure and a spatial sampling limit. |
| [4 · Try the failure](index.html) | Compare clean and perturbed records. At the finest tested spacing a perturbed fit gives an impossible spatial metric. A wider comparison on the same stored bank restores a valid fit in this example. |

In the coupled example, the proper time per counter step changes by a factor **1.2468805** between two selected readings. With the finest clean windows the inverse returns **1.2468929**. These numbers compare an integration with its reconstruction. They have no interpretation as a measured universal constant.

## What can be recovered under weaker or different conditions?

These are distinct experiments. Combining conclusions requires meeting the premises of both.

* **What makes a clock sensitive to geometry?** [Internal motion and the trace of stress](Trace.md) uses one energy for motion and pressure. In this reversible model, the part of a rate that survives a density correction corresponds to the internal-state derivative of the stress trace. If the state-dependent energy scales exactly like radiation, this test is blind.
* **How many readings?** [Passive rates](Passive.md) classifies the remaining ambiguity for finite independent powers of density. Four passive values and one suitable compression reading suffice for two rates. A wrong fit can pass three values exactly.
* **Can a memory work and still leave two clocks?** [Write](Write.md) gives an expanding two-level example with more than 99% bit fidelity under its ideal assumptions. A change in one material coefficient and clock scale preserves the entire internal history. A sound measurement can distinguish the clocks.
* **What if the carrier has pressure?** [Fluid](Fluid.md) treats counted perfect fluids, giving a uniqueness class and two distinct ways a less restricted fluid can fail. Sound speed at one event alone can be insufficient.
* **What if it has a spread of velocities?** [Gas](Gas.md) uses bounded velocity moments of freely falling particles without identifying individual trajectories. It shows where an unknown electromagnetic force can defeat the comparison.
* **What if a detector can directly measure the wave fields?** [Probes](Probes.md) constructs a second route with self-gravitating fields. It uses two species and a gravitational source condition. The single-species route in Pointers uses the additional relation supplied by a physical counter.

[Scale](Scale.md), [Joint](Joint.md), [Carrier](Carrier.md) and [Dimension](Dimension.md) are included from R226 as background. In that earlier experiment two test-wave equations and a count of pressureless particles were supplied. The five-dimensional exception there and the three-dimensional scale sensitivity in Pointers refer to different measurements.

## Boundaries of the argument

The general reconstruction assumes a nonvanishing rank condition and differentiable data on a patch. A single quantum pointer does not disclose an exact real phase. Repeating the readout, comparing nearby material labels and controlling unknown changes in coupling are genuine requirements. In particular an arbitrary drift of the writing interaction can hide a different geometry. This is shown explicitly in [Pointers §3](Pointers.md).

The model uses classical gravity, classical wave fields and internal quantum expectation values. It does not derive gravity, quantum dynamics, the particle spectrum, dimensionality or subjective experience. It has not demonstrated that the assumed precision can be obtained at fixed total energy, size, duration and disturbance. The next critical question is how much geometric information survives with those resources fixed, when preparing and comparing the copies also costs energy.

## Reproduction

Extract the folder and open [index.html](index.html) locally. The page contains replay data and needs no external service. Use [Checks](Checks.md) to verify the manifest, reproduce the eight computations, compile [Recorder.lean](Recorder.lean) or inspect its [dependency reports](Recorder-log.txt). The [prior work discussion](Pointers.md) distinguishes established ratio-based inverse methods from the physical assumptions being investigated here. No historical priority is asserted.
