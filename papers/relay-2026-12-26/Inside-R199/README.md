# R199 · What does a reliable record actually force?

**Daniel John Murray · The Bounded Observer · Main physics · 26 December 2026 · Ongoing research**

[Try the three-pair test](index.html) · [Main result](Velocity.md) · [Spectral argument](Window.md) · [Verification](Checks.md)

A charge moving through a field can leave enough information to reconstruct its own speed. Does the reliability of this record also tell us which energy law governs the charge?

**The measurement works in a model where the proposed law fails.** This separates two steps that were easy to confuse in R198. There we supplied a family of possible energy laws and reconstructed its parameters. Here we test whether the observation itself forces that family.

## One charge, one field, two different conclusions

1. **The record.** [Recoil](Recoil.md) starts with a spinless charge and a quantized field that exchange momentum. The direction pattern in a low-frequency band recovers the slope of the energy of the interacting system. For example, in a finite oscillator check, the bare velocity component was 0.47. The true energy slope was 0.402409. The two detectors returned 0.402403. These are numerical model values.
2. **What replaces the line.** [Window](Window.md) allows arbitrarily many photons and no photon mass. All states sufficiently close to the minimum carry nearly the same field record on suitable bands. Distinct velocities can become easier to distinguish even as the energy in those bands vanishes. The wavelengths grow and the proof supplies no free measurement. The sharp line is absent for a moving charge under the stated conditions. The tuned R198 inverse-response rate fails for the vacuum input in this model. Whether the inverse still tends to zero is open.
3. **The decisive check.** [Velocity](Velocity.md) takes three pairs of opposite momenta **inside the range of that argument**. If one mass, drift and spatial speed matrix worked, the transformed readings would lie on one line. Two pairs demand a slope below 0.374 and two demand a slope above 0.382. [The Lean result](Velocity.lean) checks the contradiction with the specified tolerances. The [interactive plot](index.html) lets the reader widen those tolerances.
4. **Why this happens.** [Witness](Witness.md) gives the underlying energy bounds. The spectral minimum has the radiation speed as its large-momentum limit per unit momentum. That still leaves the shape in between undetermined. In the classical version one can calculate exactly what bare kinetic term would recover the target. Starting with that target is a choice. The dynamics have yet to explain it.

The Hamiltonian used here is nonrelativistic for bare matter, with a fixed cutoff and a supplied geometry for radiation. The counterexample uses a strong coupling chosen to make an exact test possible. It excludes an inference from the existence of a record to a unique particle law. It gives no experimental reason to reject relativity. Nothing in the calculation establishes that all possible observers inhabit this particular model.

## Why hyperbolic geometry appears

[Comparing two field records](Distance.md) gives a monotone function of hyperbolic distance between velocities. Three ordered collinear preparations with equal adjacent comparisons can determine the unknown scale. Four independent reference records then predict a withheld comparison of two others. The numerical study tests this on 148 well-conditioned synthetic examples. This geometry of velocity comparisons coexists with the failed energy law above. It does not determine the curvature of physical space.

## Two separate checks

[What if the detector can keep just one photon direction?](Inclusive.md) In a prescribed soft radiation process, keeping the most energetic detected photon in a common band preserves the direction distribution under an energy-only cut. One click per sector can bias it. In 240,000 simulated events a projection of 0.36 appeared as 0.3144 with sector clicks. A direction-dependent budget is another source of bias. Two energy bands can identify that cost under explicit assumptions, leaving a third band to test the result.

[When must speed geometries agree?](Threshold.md) Begin with a possibly uneven directional radiation cost, with no assumption of a round geometry for it. If the massive energy law is independently known and the stated lowest energies persist to the first possible changes of branch, absence of the two predicted changes in slope or curvature tightly bounds the mismatch. With a charged range ten times the mass parameter the ratio lies between 0.995037 and 1.004988, subject to the matching neutral range and other hypotheses. A smooth earlier departure evades this argument.

The field attached to a charge, photons emitted after a change in motion and the minimum energy of a charge sector are distinct observables. The packet argument requires an opposite charge and access to the neutral sector. The spinless one-charge Hamiltonian does not supply that pair process. The three analyses must not be stacked as if they were one unconditional proof.

## What remains

The next physical requirement to test is whether a single dynamics can relate a moving internal clock, a propagating signal and the same system's energy and momentum without first giving it the desired energy law. A successful condition must exclude the counterexample for a physical reason. The response of an actual distant detector following a change in motion and a controlled preparation probability also remain open.

[Reproduce the seven calculations and 28 Lean statements](Checks.md). The operator arguments and physical assumptions are identified separately. This edition contains no new observations of nature.
