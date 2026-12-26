# R197 · What can an observer learn before a clock fails?

**Daniel John Murray · The Bounded Observer · Main physics · 26 December 2026 · Ongoing research**

[Try the finite test](index.html) · [Combined proof](Common.md) · [Formal statement](Common.lean) · [Reproduce the study](Checks.md)

Imagine two clocks made of different materials. If one can outrun waves in the other, at some point it could lose energy by making those waves. Could we detect that difference *before* making anything travel so fast?

**For one class of laws, yes.** The clock is coupled to the waves even before real emission is possible. That changes the signal. If a fixed analytic law matches a proposed energy formula exactly across a small interval, there is a mathematical constraint on what can happen at the first opening. All the ways to emit would have to cancel for the faster formula to survive that consistency check.

**For a finite list of measurements, the answer depends on calibration.** We construct a positive model with different speeds that matches any finite list of low-energy positions. We also calculate a signal ceiling that a specific model cannot evade even if its bare energy is retuned. The [interactive chart](index.html) shows the difference between the proposed energy and the share of the signal that the instrument can still see.

## Three results worth testing

1. **A shared geometry from low energies in a specified class.** If the two emission processes of charged matter and radiation use the same regular conserved current and analytic dynamics, exact low-momentum laws force a shared drift and speed form. The [combined theorem](Common.md) explains which assumptions do the work. The ordinary infrared behavior of an electromagnetic charge presents a real obstruction to applying this version.
2. **A sharp limit on hiding a difference.** In a separate one-dimensional example with specified polynomial interactions, hiding the faster clock takes at least [five fixed profiles or three affine ones](Profiles.md). Both are attainable with positive energies at every momentum. The continuum propagation is spatially nonlocal.
3. **A working protected device.** [An autonomous lattice experiment](Device.md) prepares a clock, measures its phase, transfers the reading to memory and resets the transmitted carrier. The simulated correct capture probabilities for two wave packets are 0.999997 and 0.993828. A measurement resolving the two internal configurations instead ejects at least 32% from the protected state when discrimination is perfect. The device uses ideal markers and periodic momentum.

## Reading paths

| For the question | Read |
|---|---|
| Can one exact low interval constrain unobserved energies? | [Continuation](Continuation.md) gives the general matrix argument. [Common](Common.md) applies it twice. |
| What does the same charge fix in both processes? | [Current](Current.md) derives the soft constraint, a finite exception count, a measurement bound and the infrared failure. |
| Which cancellations are actually possible? | [Polynomial](Polynomial.md) proves the necessary factor. [Profiles](Profiles.md) gives lower bounds and constructions. |
| Could a clock that is actually read still escape? | [Device](Device.md) specifies the autonomous phase detector and costs. |
| What can an experiment distinguish? | [Reading](Reading.md) gives a calibrated ceiling. [Imitation](Imitation.md) constructs a false positive for finite energy lists. |
| What does Lean check? | [Checks](Checks.md) maps each formal statement to the analytical steps that still need review. |

## What changes in the wider programme?

R196 used sharp high-momentum lines or an independently adjustable response. Here exact low-energy laws suffice for some fixed analytic models. The analytic assumption applies to the whole mechanism. A polynomial fit to measured points does not establish it.

The outstanding step is to derive the current, effective channel and allowed bare-energy dependence from **one local dynamical law** with physical preparations and readings. In particular, the exact charged result uses a regular low-frequency source. The local device and the unbounded-momentum continuum examples solve different parts of the problem. They have not been joined into one model. The result does not select the particle catalogue, gravity or the nature of experience. None of the numerical examples constitutes a measurement on nature.
