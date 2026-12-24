[All studies](../README.md) · [Original source](../../../papers/records-2026-12-25/Inside-R117/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#holding)

# What does a quantum observer have to repair?

**Daniel John Murray · Bounded Observer R117 · 25 December 2026 · Ongoing research**

[Interactive experiments](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R117/index.html) · [Proof map and replay](Checks.md) · [Physical premises](Model.md)

An observer can keep a message while losing the physical phase that carried it. It can also restore every reading of a detector while changing the qubit inside the device. These distinctions decide whether reliable observation can constrain the way waves travel.

**The main finding is a counterexample with a positive result inside it.** In a device with two different speeds, the requirement of correctable measurement histories forces a specific algebra at minimum size. With unbiased comparisons and positive filters that algebra produces the project's hyperbolic rule for combining readings. A completed sequence can leave the memory rotated. The same rule can therefore describe how an observer compares signals without establishing that those signals share a spacetime cone.

## Start with the observable difference

Two carriers jointly store one unknown qubit, and each carrier alone is insufficient. Take three measurements in a prescribed order. On the path with three positive results, every subsequent measurement in the original family sees the same statistics as at the start. Yet an added phase gate before the final probe reveals the order of the first two steps. With the initial state and contrasts in the paper the two conditional probabilities are **13/28 and 15/28**. The selected path itself has probability **9/128** in either order. These numbers are predictions of a finite quantum model. No laboratory data are presented.

[Build the device](Relative/README.md) · [Derive the hyperbolic update and read the rotation](Geometry/README.md) · [See the energy criterion](Relative/Energy.md)

## Where a common speed really does follow

Require two equally weighted wave components to be physically restored after the observer records an interference result. Here the compared energy is the carrier's entire conserved energy. Prepare an independent clock before announcing which of $m$ wave numbers, doubling at each step, will be used. Give the observer the setting, the detector result and permission to spend the clock. If the speeds differ, perfect return needs **at least $2^m$ occupied energies** in the clock. Exactly that many suffice. The least initial mean excitation is **half the sum of the requested gaps**.

For three choices, a four-energy clock cannot cover all three perfectly. In the worked example a sealed copy should reveal an exchange-sign change with probability at least 0.000460906 per ideal trial. The test is small enough to give a concrete comparison and sharp enough to show where it can fail. An extra coherent resource, an uncontrolled mode or a measurement of relative energy inside a fixed total energy can change the conclusion.

[Count levels](Menu/README.md) · [Optimize under an energy budget](Menu/Energy.md) · [Check the phase independently](Menu/Witness.md) · [Connect to the six-direction cone test](Model.md)

## Which resource is being counted?

| Question | Result and decisive condition |
|---|---|
| Can an unrestricted reader correct an unknown message? | [Harmonic threshold](Repair/README.md). Above half occupancy two harmonics force a common speed if every speed is used. At half occupancy two speeds can pass every delay. |
| Can a finite reference be spent over successive exact repairs? | [Clock support](Clock/README.md). For settings spanning the energy labels, count the distinct sums of the occupied energies across the requested uses. Coincident sums cost one level. [One setting](Clock/Fixed.md) can cost less at a resonance. |
| Can a completed energy measurement be undone approximately for a known target? | [Joint return](Clock/Batch.md). At $d$ freely placed clock energies, keep the $d$ largest target energy probabilities. For many identical signals a fixed tolerance halves the exponent governing the required level count. |
| Can a correlated device keep operating indefinitely? | [Reuse](Reuse/README.md). A finite ladder can sustain high fidelity in the unit-gap model. Exactly pure return has a finite lifetime when the detector distinguishes the occupied total energies. |
| What changes for mixed carriers? | [Mixed states](Mixed/README.md). Returning two marginal states can hide changed correlations. Decoding the logical input alone can succeed when restoring the entire carrier fails. |
| What if a second carrier supplies the balance? | [Relative energy](Relative/README.md). Two different internal speeds survive. The cost includes access to the pair, known settings, and fresh blank records. |

These are different tasks. Counts for successive use, one late choice, and simultaneous return are not interchangeable.

## What remains open

The derivations start with quantum amplitudes, the usual probability rule and a specified energy generator. The field application assumes a regular frozen wave band. The comparison metric lives on available controls. A physical argument would have to show why those controls track spacetime propagation, why an observer must maintain the relevant phase rather than an easier record, and which compensating degrees of freedom it can access.

The sharp next question is whether **local** interactions with finite travel time let a moving observer implement the compensated device across the whole band before its separated signals become inaccessible. The present construction operates on addressable joint modes. Neither general failure nor general success of a spatially local implementation has been shown.

The algebraic checks in Lean cover parts of the proofs. The remaining arguments, counterexamples and test scripts are labeled in the [verification guide](Checks.md). This is a conditional result about information and energy. It does not derive a unique dynamics of nature.
