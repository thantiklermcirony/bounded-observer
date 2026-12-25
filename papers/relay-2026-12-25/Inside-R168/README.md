# When can an observer know enough to predict?

**The Bounded Observer · R168 · Dynamics, transport and observable geometry · Research in progress**

[Try both experiments](index.html) · [The forecast and its limits](Forecast.md) · [The main propagation theorem](Front.md) · [Reproduce the results](Checks.md)

An observer sends a bit, waits and tries to read it somewhere else. Which observations are enough to determine the result? This asks for a geometry that an observer could use. A map of possible contacts says little about how much survives the journey.

In R167, identical equilibrium records left the law of motion undetermined. R168 gives the observer a clock and access to two endpoints. **A limited set of readings can determine its own entire future even while the underlying world remains undetermined.** The result depends on the dynamics, what the observer can prepare and measure, and the precision of the records.

## The smallest example

Two wires have five sites. Every unused site starts completely mixed. Both have the same occupation probabilities after one tick for every occupation input. One keeps phase information between steps. The other removes it. Send a fair bit from the left and guess its value from the right.

| Read after | Phase kept | Phase erased | Better chance of a correct reading |
| ---: | ---: | ---: | --- |
| 4 ticks | 50.000246% | 50.000246% | Tie at first arrival |
| 128 ticks | 52.94% | 58.33% | Erase |
| 1,024 ticks | 63.35% | 60.00% | Keep |

[The lead changes at tick 438](Wire.md) and never changes back. Integer propagation and a bound on every later tick establish this for the stated model.

Now hide the gates and even the size of the interior. Supply exact return and transmission readings at both ends of each device. Assume a fixed self-adjoint linear update with spectrum between zero and one, and two orthonormal probes per device. These restrictions define the comparison class.

* Through tick **12**, two explanations of the same data can give opposite winners at tick 1,024.
* Through tick **13**, every explanation in that class gives the same winner.
* Through tick **15**, all future readings between those probes are fixed. Extra degrees of freedom outside their reach can remain invisible.

[Why those cutoffs are sharp](Forecast.md) uses classical moment methods. The application is a calculated example. We make no priority claim for the underlying mathematics. If the actual gate family is known instead, a [two-tick return](Memory.md) can identify its erasure parameter.

**The price of precision.** Errors of 0.005 in early response entries are enough to admit a reversed forecast. A different design samples six quantities at ticks 256 and 512. For the calculated values the entire uncertainty range of radius 0.005 still forces the correct ordering at 1,024. [Lean checks the error bound](Future.lean). The input values come from a model. No laboratory has been shown to attain that precision here.

## What travels, and what can be read?

| Question | Result and limits |
| --- | --- |
| [How fast can one bit travel?](Front.md) | For local steps self-adjoint in a common stationary metric, there is a sharp condition on the permitted spectra for positive speed at fixed reading advantage and bounded preparation and control costs. The constructive direction allows an ordered schedule. |
| [Can an active receiver beat reversal?](Echo.md) | A fixed balanced step has a diffusive bound for final readings. With local dilations and suitably bounded interventions the obstruction survives paired forward and adjoint steps. |
| [Can that slow scale be achieved?](Reader.md) | With a recognizable blank state and a designed stationary background, a receiver can reach a prescribed success below one in time proportional to distance squared. |
| [What if the background is full?](Bath.md) | A bit known to have arrived in one of 100 equally likely unmarked slots has optimal joint success only 53.98%. A position record restores perfect reading. |
| [How much phase loss can the wire survive?](Wire.md) | Along this family, the best single-site advantage stays bounded away from zero precisely when the independent erasure rate times distance squared stays bounded. The [uniform estimate](Filter.md) gives order inverse distance at fixed positive noise. |
| [Do matching conservation laws and contact counts imply equal speeds?](Carrier.md) | Two autonomous reversible routes agree on those data. One delivers a high-fidelity qubit by tick 124. No influence can reach the second station before tick 352. Marker and storage costs are explicit. |
| [Does the same long-wavelength wave equation determine the accessible region?](Wave.md) | Reordering the same shifts changes the region of reliable transport. Even on the round boundary, the size of a device needed to read the signal can retain directional information. |

## Consequence for the programme

A Euclidean drawing can correctly represent the positions that were assigned to a network. It cannot on its own say whether a signal arrives strongly enough to change a record there. The wave comparison goes further. Even a shared low-momentum equation and the same first possible arrivals need not select a common region of reliable communication.

There is still a missing physical argument. **Why should different carriers and clocks infer the same large-scale causal geometry?** A sufficient explanation must constrain the ordering of interactions, restrict which modes an actual apparatus can use, or supply another observable condition that excludes the counterexamples. A proposed answer should survive a change of carrier and a change of clock, with fixed preparation and reading budgets. The studies here supply a clock and channels. They do not derive a universal spacetime, matter content or gravitational dynamics.

[Verification and formal coverage](Checks.md) separates hand proofs, 29 Lean statements, exact rational tests and numerical simulations. Every experiment here is synthetic.
