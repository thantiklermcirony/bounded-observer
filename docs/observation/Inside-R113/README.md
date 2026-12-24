[All studies](../README.md) · [Original source](../../../papers/observation-2026-12-24/Inside-R113/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#observation)

# When a clock can hide the law it measures

**Daniel John Murray · Bounded Observer programme · R113 · 24 December 2026 · Working paper**

[Try the experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R113/index.html) · [Exact ambiguity](Trigger/README.md) · [Finite decoder](Decode/README.md) · [Reproduce the checks](Checks.md)

## Finding

Two clocks made of gravitating matter can record precisely the same pair of durations in two different worlds. In one the proposed interaction vanishes. In the other it is present. **Split one clock into two and keep the intermediate reading. The three records identify the interaction, the launch rate and the fraction of active clock material together.** The split preserves the mean energy, pressure and entire gravitational history on each prepared world.

This is a mathematical result about a specified family of expanding universes. It illustrates how the instrument can contribute a previously hidden unknown to the inference problem. The reader has to account for its own material as well as the signal.

## The experiment

Imagine a fluid carrying clocks whose rates depend on the density immediately around them. Expansion slows them. Each clock stops when the density falls far enough. The time it has accumulated stays in the relative phases of a finite quantum register. The same dependence on density gives the fluid pressure, which changes expansion. No external command chooses the stopping times.

We keep the [paired waves and gravitational equations of R112](../Inside-R112/Equations/README.md) and change the instrument. The previous [two marks](../Inside-R112/Meter/README.md) required readings of a directional stretch at specified proper times. Here the information comes from integrated local density histories. These are different observables. The new clocks can infer the same coupling without access to the earlier ruler data. The original model's cancellation by conjugate partners is unnecessary.

The unknowns are the strength $\eta$ of an additional interaction between field gradients, an offset $\xi$ of the initial expansion rate and the fraction $\lambda$ of material elements carrying active clocks. At launch all elements count equally towards the mean mass density. The offset has its required constraint adjustment. We fix the other material parameters, launch spectrum, density calibration, initial coherent states and gravitational field equations.

### Why two clocks can fail

The [intersection proof](Trigger/README.md) shows that there are two launches of the following kinds with **exactly equal** two-register records.

| Clock material | Interaction | Offset of initial expansion |
|---|---:|---:|
| All active | Between 0.035 and 0.040 | Zero |
| Half active | Zero | Between $-5.30\cdot10^{-8}$ and $-5.10\cdot10^{-8}$ |

Both contain real clocks within the model. The equalities concern recordings on a chosen active element. Counting other elements or studying the rest of the world can add information. A separate [pressure-blind calculation](Replay/README.md) demonstrates how a fit can be very accurate and infer the wrong coupling. At zero active fraction the interactive shows this limiting calculation. It does not claim that a missing clock could make a record.

### The split

Keep the slower clock. Divide the other clock's rate into two nonnegative terms, one of which stops sooner. Their sum recovers the old rate at every density. A [symmetric preparation](Material/Resources.md) preserves the total expected stress while giving the observer access to the two contributions separately.

* With a known positive active fraction, two ideal durations determine the coupling and initial expansion.
* With an unknown positive fraction, three ideal durations determine all three throughout the entire stated parameter box.
* The finite version gives an error bound, since finite measurements cannot distinguish arbitrarily similar histories with certainty.

| Reader | Absolute coupling error | Absolute initial rate error | Absolute fraction error | Failure probability below |
|---|---:|---:|---:|---:|
| Known full load, two 36-qubit registers | 0.0023 | $2.3\cdot10^{-9}$ | Supplied | $1.5\cdot10^{-11}$ |
| Unknown load, three 40-qubit registers | 0.0038 | $3.8\cdot10^{-9}$ | 0.038 | $2.2\cdot10^{-11}$ |

These bounds are for $\eta\in[0,12]$, $|\xi|\le5\cdot10^{-5}$ and $0<\lambda\le1$ under the stated phase and instrumentation assumptions. They include the [fixed twelve-update algorithm](Decode/README.md). Its stored table has 39 entries. For example a simulated set of near-central Fourier labels for a coupling of 6.275 and a fraction of 0.75 gives 6.27497 and 0.74929. This example is synthetic. The probability bound comes from the [quantum readout](Read/README.md) and holds uniformly over the calibrated family.

## What it costs

There is a lower bound as well as a construction. For the specified two-clock task, demanding $10^{-10}$ duration accuracy on the attainable family with failure at most $10^{-8}$ requires at least **33 qubits per consecutive ladder**. This [bandwidth argument](Material/Resources.md) allows joint readout. It applies to each ladder under a particular encoding and access model. The 36- and 40-qubit counts are state sizes. The term energies, density of clocks, timing reference and precision of the interactions are serious additional costs.

[The material calculation](Material/README.md) checks conservation, energy and sound speeds. Large individual clock energies conflict with having many elements in a causal region at a fixed physical scale. A rescaling can supply a large mean count within the continuum approximation. Neither a larger torus alone nor a large Hilbert space resolves this difficulty.

## Where the argument ends

The following are conditional inputs to the result.

* Einstein gravity, a chosen field action, a smooth continuum and stress evaluated in expectation. The split can change fluctuations even when the mean stress agrees.
* Density-dependent clock rates, isolation after stopping, calibrated phase scales, preparation and the quantum probability rule.
* An accessible memory basis. The [optional transfer law](Read/Transfer.md) specifies a finite operation that writes a label during further expansion. It can be removed by changing internal basis if all comparison observables move with it. A relative physical standard is essential.

The [Lean proofs](../../../papers/observation-2026-12-24/Inside-R113/Bridge.lean) and [separate calculations](Checks.md) have different scopes. A physical construction of discrete clocks with local gravity, control of stress fluctuations, and an independent test of the assumed action remain open. This result classifies what the specified observer can infer. It does not select a unique universal action.
