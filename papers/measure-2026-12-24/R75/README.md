# A clock that changes the geometry it measures

**R75 · Daniel John Murray · Bounded Observer programme · 24 December 2026 · Working research**

[Interactive experiment](Demo/index.html) · [Checks](Checks.md) · [How to challenge it](Test.md) · [R74](../R74/README.md)

Two observers compare readings from inside a model universe. Their measuring device advances the experiment one local meeting at a time. It also contributes to the geometry used to compare the readings. Can the record survive the disturbance?

**In this finite model, yes, at a price.** We can let the clock move, make its interaction enter a local scale equation and let the resulting link energy push back on the clock. Perfect arrival is then impossible within the selected two-sign family. The first design fails badly when asked to pay an extra measurement cost at the end. A second design can carry that cost from the outset. Its predicted probability of an absent, invalid or wrong report is below 17 per million at the chosen time.

## The shortest route through the results

1. In the [interactive example](Demo/index.html), switch off the seven-bit advance record. The raw reading reaches the receiver, but it is often undecipherable. Restore the message. It identifies part of the disturbance without naming the signal.
2. Read [how the apparatus pays](Streams/README.md). Conserve the two prices at a meeting, then require the two routes to agree. Each contribution has to emerge on the opposite edge. Written as a law for the potential, this is the ordinary discrete wave equation.
3. Read [why the clock can never be perfect](Feedback/README.md). Near the starting state, 35 timing steps can occur without changing any physical height. Near the finishing state, the first 17 reverse steps already test every relevant neighboring pair. This asymmetry forces a difference in the energy moments.
4. Read [what had to be assumed](Orientation/README.md). Ordinary positive counts cannot represent the signed source of a coherent clock that changes direction. We choose a response to scale and phase. This changes the meaning of a path comparison and has explicit failure cases.

## Research map

| Paper | What it establishes | What remains assumed or limited |
|---|---|---|
| [1. Barrier](Barrier/README.md) | An independent commuting metric, or a geometry limited to the clock's diagonal records, cannot in general balance the moving source. | The no-go results have specified operator and locality hypotheses. |
| [2. Orientation](Orientation/README.md) | The calibrated signed response keeps the cross terms, and equal paths force half of a hop's price onto each side. | The phase calibration is additional. Sequential exponentials need not agree. |
| [3. Geometry](Geometry/README.md) | One local exchange changes two momenta, and their kinetic cost changes the motion. An exact matrix identity links signed prices and log-scale differences. | Momentum has a constrained four-level spectrum. The measuring interactions are specified. |
| [4. Feedback](Feedback/README.md) | No exact final transfer for any of the balanced two-sign sectors. A selected design succeeds with error below 5.4 per million under calibration. | A different momentum spectrum can escape the obstruction. |
| [5. Noise](Noise/README.md) | Seven bits can remove the large part of a correlated disturbance. Seven are necessary for the stated worst-case discrimination task. | The isolated noise model initially adds two source layers. |
| [6. Streams](Streams/README.md) | A direct combination can have at most 57.5% arrival probability. Moving the reserve through the system yields the combined 17-per-million bound. | The apparatus must start with additional correlated packets and run more slowly. |
| [7. Resolution](Resolution/README.md) | Three homogeneous measurements recover a damping exponent. A fourth can reject the fit. Exact coarse replacement of curved steps generally fails. | This is a separate preparation with much higher precision requirements. |

The [full receiver replay](Geometry/Receiver.md) checks 120 traversals in 64 physical slots and uses monotonicity to enclose over 140 million combinations of meter bins. The detector uses the bounded response $2\tanh(G/2)$ for a log-scale difference $G$. This composition alone does not choose which internal field geometry is realized.

## What joins up and what does not

[Orientation.lean](Orientation/Orientation.lean) is imported by [Geometry.lean](Geometry/Geometry.lean), which is imported by [Streams.lean](Streams/Streams.lean). The final **localAndGlobal** theorem combines exact local price recovery with vanishing signed period for a consistent additional supply. The full physical model requires further written assumptions, operator estimates and calculations. This is a connected formal result within the programme. There is no single proof from observer boundedness to all of physics.

In particular, $F$ here is an additive log scale on a cut. An exact signed matrix equation does not grant simultaneous definite values to noncommuting observables. The calibrated detector uses a special completed sector. The model takes the R73 expanding background, the register rules and a very sensitive phase response as inputs. The kinetic operator is designed in discrete units. We have no experimental identification of this source law, universal dynamics, observed particle content, cosmological history or derivation of experience.

[A proposed test and a failed shortcut](Test.md) isolate the main uncertainty. All the completed reports are blind to the new phase coefficient. A qubit turned by each clock step can measure the integrated current, but the same readout follows from height alone. We still need an independent way to measure the phase response.

---

[Reading order](../README.md) · [Run the original checks](../CHECKS.md) · [Complete replay archive](../../Bounded-Observer-R77.zip)

This reading copy has short links. The replay archive preserves the nested paths and original checksums.
