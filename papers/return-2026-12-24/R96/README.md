# What can two observers learn together?

**Daniel John Murray · Bounded Observer programme · R96 · 24 December 2026**  
Working research · Ongoing

[Run the two-station experiment](Demo/index.html) · [Check the central theorem](Compare/README.md) · [Proof inventory and replay](Checks.md) · [R95](../R95/README.md) · [Search R57 through R94](../R95/History/index.html)

Two stations sit on opposite sides of the same source. Hundreds of events can overlap. Each station retains a string of independent fair bits. Either string by itself is useless for identifying the source. Put the two strings together, window by window, and the **agreement rate** can give the answer.

In a calibrated classical example, 12,000 independent windows suffice to put the conditional probability of misclassification below 1% under either of two specified source laws. Both have identical histograms of individual photon energies and recoils. The [proof](Opposite/README.md) includes finite amplitude bounds and the cost of rounding the bit probabilities. The simulation assumes resolved signed signals. [Quantum access](Field/README.md) is a separate obstacle.

## One apparatus, two questions

1. Can an observer **inside** the apparatus identify its internal dynamics simply by counting how often a mediator is occupied?
2. Can observers **outside** recover the same quantity from what happens when that apparatus emits light?

In the [finite comparison model](Exchange/README.md) the two experiments are linked by an exact equality. Let $p_G,p_A,p_B,p_{AB}$ be the probabilities of a click at a common memoryless stopping rule in four preparations. Let $`h_1<h_2<h_3<h_4`$ be the four transition gaps divided by the mass of their common final state. The label $A$ here is a clock preparation. The letters A and B in the two-station demonstration label different photon-pair distributions.

$$
\boxed{\frac{(p_G-p_A)(p_B-p_{AB})}{(p_G-p_B)(p_A-p_{AB})}
=\left(\frac{h_2 h_3}{h_1 h_4}\right)^2,\qquad
h_1+h_4=h_2+h_3.}
$$

The two reference implementations give **9/4** and **81/4** for the common statistic. The ratio of the lower gaps alone shifts away from the ideal R95 values once the interaction has finite strength. Including the two upper transitions restores an exact relation. The [Lean statement](Compare/Compare.lean) composes the fractional response identity with the two-line product formula. The dynamics supplying these formulas and the recovery of the measured inputs are separate steps.

### Where each assumption enters

| Read in order | What follows | What is still supplied |
|---|---|---|
| [Origin](Origin/README.md) | The original return law forces uniform reference weighting on a matrix algebra spanned by the available operations. Eight or fifteen null tests check the proposed pure reference. | Full controls, a fixed register representation and a linear reading identified with the actual blank. |
| [Exchange](Exchange/README.md) | A swap with one reference and an explicit record of changes select the projected interaction. Interference sets its sign. | Register choice, mode filter, equal transmission, relative path sign, a shared mediator and stopping protocol. |
| [Lines](Lines/README.md) | An exact ratio survives dressing. A numerical inverse uses the angular powers of four separately prepared shapes. | Common daughter, allowed transitions, rest masses identified with the energies, calibrated angular response. |
| [Compare](Compare/README.md) | The two readouts must agree. A mismatch can reject the combined model. | A check that both experiments refer to the same system and levels. |

The original programme's loop theorem is imported from [its actual Lean sources](Origin/InsideKernel/Law.lean). The full-control result has a converse, and the restricted-control example has exactly invisible bias. An agreement of the two ratios alone cannot uniquely identify a microscopic law.

## What survives overlapping events?

The answer depends on the record. Choose a row by the data actually available.

| Record | Result and limit |
|---|---|
| [A single pattern around a ring](Batch/README.md) | For $n$ known simultaneous decays, $8n+1$ generic-source readings at distinct stations suffice by a linear fit. With further genericity $8n$ suffice. A coordinated triple can make every viewing direction ambiguous. |
| [A bit from each of two opposite stations](Opposite/README.md) | The two designed source laws are distinguishable despite equal local bit probabilities. The inverse requires a shared window and calibration. |
| [Mean power at each angular degree](Spectrum/README.md) | A finite mixture with one mass fraction per recoil speed is identifiable, including the unknown fractions. Source selection and brightness can reweight the law. |
| [How many comparisons?](Finite/README.md) | With at most $K$ shapes, $8K$ generic weighted scalar expectations suffice. Exact cutoff bounds are large. A numerical grid of 78 candidates already loses rank in double precision at the attempted resolution. |
| [What the powers can never reveal](Collision/README.md) | The theorem fails for some finite lists with different masses at the same speed. Even a fixed daughter mass permits distinct smooth densities with equal angular power at every degree. |
| [The full distribution of nine paired readings](Poisson/README.md) | For independent Poisson arrivals with the specified noise and regularity conditions, mixed differences of the log characteristic function identify the individual event law. This is a population result. |
| [Radiation available to an ideal quantum detector](Field/README.md) | A conditional example separates distinct event registers from a common field even at the same expected energy. The independent-source example would require an extreme mass concentration and uncontrolled corrections may swamp the separation. |

## How strong is the evidence?

**Deduced in the stated models.** The new results include an internal and external consistency condition, several exact inverses and explicit cases of non-uniqueness. The [inventory](Checks.md) distinguishes 20 new Lean statements from the broader written arguments, simulations, and the inherited one-law theorem. All R96 examples use mathematical models and simulated data. The [R95 Hanford noise comparison](../R95/Noise/README.md) supplies an empirical scale for one receiver. It gives no evidence for these emitters.

**Still open.** We have assumed quantum dynamics for the apparatus and linearized gravity for the sky. Replacing the form of the interaction, modifying the accessible controls or using different radiation states changes the answers. The programme has yet to select a universal dynamics, identify matter and its constants, derive cosmology from the same inputs, or account for the emergence and subjective experience of observers. No inference about the size or finiteness of physical space follows merely from a finite matrix representation.

**Next decisive test.** Can the apparatus supply the stopping law and equal transmission it needs using its own internal operations? The clock model currently borrows a uniform stochastic trigger. The restricted-control counterexample in Origin and the biased clock in Exchange are mandatory controls for that question. The practical priority is a measurement of the [two ratios](Compare/README.md) with an independently identified level scheme, without relying on gravitational detection of a microscopic decay.

[Formal and numerical checks](Checks.md) · [R95 overview](../R95/README.md) · [Historical reading guide](../R95/History/README.md)

---

[All R78–R101 studies](../README.md) · [Run the original checks](../CHECKS.md) · [Full research archive](../../Bounded-Observer-R101.zip)

This is a reading copy. The replay archive keeps the original directory structure and checksums.
