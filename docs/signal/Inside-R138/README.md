[All studies](../README.md) · [Original source](../../../papers/signal-2026-12-25/Inside-R138/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# A clock made of waves

**Daniel John Murray · Bounded Observer R138 · 25 December 2026 · Ongoing research**

[Try the model](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R138/index.html) · [Proof](../../../papers/signal-2026-12-25/Inside-R138/Resonance/Resonance.lean) · [Reproduce the calculations](Checks.md) · [Separate IDA study design](Choice/README.md)

## Question

Can the same local law generate the waves used to infer a geometry, move a clock through it and carry a reading of that clock? What would remain invisible to someone who could only measure the successful reactions?

R137 identified a finite pattern of possible reactions. It left a gap between conserved labels and the generator that actually advances a system. Here we construct an autonomous classical theory in which the same Hamiltonian supplies motion and interactions. We then change that Hamiltonian in ways that preserve the initial evidence. The most revealing failure occurs **after** the first reading succeeds.

## Result in brief

Take three real fields on a line. Allow their stiffness and mass matrices to mix the fields differently. In the symmetric second-order class defined [here](Resonance/README.md), require two overlapping sets of wave mixing relations with a reflected starting pair. No speed of either massive mode is supplied. The nine balances determine the entire linear dispersion in calibrated units,

$$
\det(\omega^2 I-K-k^2 G)=(\omega^2-k^2)(\omega^2-k^2-4)(\omega^2-k^2-8),\qquad G=I .
$$

This is the result proved in **Resonance.fromRows**. It uses a specific finite pattern and a bounded polynomial degree. It gives a common propagation cone without assuming a boost symmetry. The squared gaps 0, 4 and 8 belong to this model. We have no evidence identifying them with the particles of our universe.

In the canonical class with interactions only through a local potential, the same result makes the energy current equal to the momentum density and gives the ordinary boost transformation of finite solutions. This is the step where a shared wave geometry reaches a body made of the fields themselves. A chosen nonnegative potential supports all nine weak resonances and an exact localized, oscillating solution. At speed 0.6 in signal units its lab rate is 0.8 of its rest rate. A pulse excites another field in a way that depends on the clock's phase. This is a possible physical signal within the model. A persistent record, detector and autonomous comparison of time readings are still missing.

## What an additional measurement buys

| Evidence available | What it fixes | An alternative that survives | Next measurement |
|---|---|---|---|
| One reaction pattern | Seven calibrated pairs | A faster high branch | [A second overlapping pattern](Resonance/README.md) |
| Both patterns | Whole linear dispersion for three fields | Hidden fourth field | [Use two existing inputs at the next resonance](Spectrum/README.md) |
| All weak cubic responses | Third derivatives at the vacuum where resolved | Additional gradient interaction | [Check both directions on six backgrounds](Motion/README.md) |
| The propagation cone on every background | A kinetic form under extra regularity and reflection assumptions | Different local potentials | [Sample the clock at a turning point](Time/README.md) |
| Correct isolated clock and a small first disturbance | A local readout | Delayed amplification | [Follow the clock over many periods](Time/README.md) |

One additional distinction matters. A pulse acting on the clock and a probe that measures its speed address different derivatives of the same law. Even a complete map of propagation directions leaves room for an arbitrary potential. In our example a change in that potential leaves the untouched clock exactly the same. It changes the largest difference from the unprobed profile at cycle 16 from about 2.16 to 0.000064 on the finest simulated grid. The difference is measured in field units at fixed lab coordinates. The numerical runs establish a finite-time risk and motivate a measurement. No stability theorem is inferred.

## Three independent constraints

1. [Quantum lattice counterexample](Model/README.md). A time-independent Hamiltonian moves two bound levels, converts scattering pairs and provides a measurable local beat. It can match the first slow-motion correction. Its next coefficient differs in magnitude by a factor exceeding 36,000. This removes an easy route from autonomy to universal relativistic clocks.
2. [Local energy and gravity](Moment/README.md). Agreement on distant energies can miss transient currents. Agreement even on total energy, momentum and their boost algebra leaves a local source ambiguity. A curvature coupling can distinguish some such sources. No gravitational field equation is derived.
3. [Observed lifetimes and orbits](Evidence/README.md). The ring comparison gives 1.000184 for a product expected to equal one under conventional dynamics. It constrains a local slope under an extra assumption about the decay clock. A [second beam comparison](Evidence/Middle.md) puts a specific 3.08% alternative under pressure. The magnet and timing information available cannot support an unconditional exclusion. These experiments do not test our proposed reaction pattern.

## What came from the observer premise?

The premise asks that the carrier, clock and record all be physically possible together. It motivates testing weak signals, access to extra modes, the cost of reading and the ability to use the clock again. It does **not** supply the three fields, the calibrated reflection pair, the reaction graph, the differentiability assumptions, the potential or a continuum of spatial coordinates. Those inputs are explicit here. The theory of nature remains open.

The next target is a quantitative cost for a repeatable record with finite accuracy, including the receiver and a phase reference governed by the same law. If the disturbance grows over cycles, letting the probe approach zero can protect the clock for a finite time while erasing the very distinction a finite detector must register. A convincing test must bound both sides of that trade.

## A separate human question

[Can I stay, too?](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R138/Choice/index.html) asks whether an offered reminder supports both leaving an activity and remaining engaged. [The design](Choice/README.md) uses invented counts and an exact calculation of uncertainty from missing actions and revised intentions. It includes no human experiment. The connection is methodological. Neither behaviour nor subjective experience is inferred from a field oscillator.
