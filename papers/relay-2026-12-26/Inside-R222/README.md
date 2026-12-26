# When the observer travels with the experiment

**Daniel John Murray · Bounded Observer · R222 · 26 December 2026**

[Interactive experiments](index.html) · [Reconstruction of motion](Motion.md) · [Recoil](Recoil.md) · [Energy threshold](Ceiling.md) · [Verification](Checks.md)

**Research draft for independent review.** The calculations below are conditional on specified dynamics and controls. The central question is whether the physical requirements for comparing records select a common law of motion.

## Start with the failure

Imagine using a second particle as the counterweight in a test of the first. If they trade momenta, their combined energy is unchanged whatever rule connects energy with momentum. Both a relativistic particle and a carefully chosen alternative pass. The observer built an apparatus that could never have told the difference.

Split the recoil between two identical particles and the difference comes back. Give it to three with carefully chosen signs and the leading signal returns at full strength. The timer can use two more particles of the very same kind. The interaction can conserve total energy and momentum. This is a way to check what a physical observer contributes to a measurement.

[Open the experiment](index.html), select **Add a second term** and try one, two and three recoils. The first comparison uses the centres of the prepared packets. At momentum scale $10^{-6}$ it gives the following results in one direction.

| Law of motion | Ideal reference | One takes recoil | Two equal shares | Three signed shares |
| --- | ---: | ---: | ---: | ---: |
| Massive square root | 1.00000 | 1.00000 | 1.00000 | 1.00000 |
| Extra direction-dependent term | 0.00310 | 1.00000 | 0.00275 | 0.00310 |

The numbers are magnitudes of averaged phases, from zero to one. These are [simulated values](recoil.txt), rounded. The difference between two and three shares concerns the size of the phase before averaging. An oscillating integral need not change monotonically.

## I · A common motion law

1. [Motion](Motion.md) gives a conditional selection theorem in dimension at least two. Supply additive momentum, a common time parameter, independent free quantum propagation and sufficiently smooth, strictly curved energy bands with bounded group velocity and a lower energy bound. Demand that the specified balanced triples retain some limiting interference contrast at every central momentum. In three dimensions seven angular settings **per point** remove the forbidden cubic components. The remaining law is a massive square root up to shifts, tilt and a positive velocity form. Comparisons of two pairs at three distinct common velocities then force equal velocity ellipsoids. Two velocities can be fooled.
2. [Patch](Patch.md) separates the global premise from a bounded observed region. Conditional on the local equation, two full Hessian measurements, their momentum separation and the velocity change identify the local candidate. The sign can also be inferred from directional derivatives through order four.
3. [Reference](Reference.md) replaces ideal timed pulses by two stationary interaction regions and a moving wave packet of bounded mean energy. The flight length and apparatus extent grow.
4. [Separate](Separate.md) replaces the collective operation by independent experiments and multiplication of complex records from each trial. The setting is now programmed at both contacts.
5. [Recoil](Recoil.md) brings the momentum exchange and the timer origin inside the model. It supplies an exact failure case and a translation-invariant construction. Five carriers per station suffice for the limiting classification, six preserve the leading cubic coefficient.

The conditional elapsed-time form is $`d\sigma^2=dt^2-(dx-\alpha\,dt)^TG^{-1}(dx-\alpha\,dt)`$. Recovering this common form still leaves the contrast premise to explain. Ordinary communication can succeed even in the failing model. The apparatus uses prescribed many-body interactions, calibrated preparations, internal labels and phase references. Neither the dynamics of all matter nor a field equation for the metric follows.

## II · How quiet can a real difference be?

R221 identified an ambiguity in counting hidden spatial directions when internal labels propagate differently. [Port](Port.md) gives a single passive flag and an equivalent randomized preparation without an entangled reference. Exact zero for all times characterizes a sector in which the evolution leaves the internal label alone. The physically interesting case is a small probability.

Take one excitation, a port with $D$ accessible components, $N$ free intervals, fixed total time and fixed positive launch energy budget. A reader may use coherent feedback and keep memory even when the particle is absent. Compare its binary outcome with the outcome for a specified label-independent world. Let $P$ bound the passive flag probability averaged over twice the run duration. With no ceiling on the number of hidden frequencies, the smallest order of $P$ permitting a difference that stays bounded away from zero in the worst case is

| Energy condition | Scale of $P$ | Mechanism |
| --- | ---: | --- |
| Bound only the mean energy at launch | $1/(DN^5)$ | Repeated reflections can fill a high band |
| Bound mean free energy throughout both trajectories | $1/(DN^3)$ | A phase builds up with little high-band occupation |

[Feedback](Feedback.md) proves the first bound including the finite-frequency variant. [Echo](Echo.md) matches it and tracks the work in the example. [Work](Work.md) gives a first estimate with a trajectory ceiling. [Ceiling](Ceiling.md) proves the second threshold using a hierarchy of spectral projections and an explicit phase experiment. The full rate for a vanishing advantage remains open. The controls and their cost are specified separately from the self-timed motion experiment.

* [Sampling](Sampling.md) turns silent passive trials into a finite-time confidence statement under explicit calibration conditions.
* [Ticks](Ticks.md) identifies exactly when a finite complex return record settles the label question on a clock grid.
* [Alias](Alias.md) shows how $2^L$ frequencies can hide a difference from $L$ independent grids. Mixing two incommensurate durations resolves bounded finite spectra in exact arithmetic.
* [Loops](Loops.md) constructs laboratories where every proper subset can agree on a label while the full network cannot. A calibrated loop detects the obstruction.
* [Pair](Pair.md) uses controlled two-particle collisions to test whether a proposed place is a real contact site. With cyclic access and calibrated changes of kinetic scale it reconstructs the interaction before committing to a site assignment.

## What to test next

The first priority is to decide **why the balanced records should survive**. A model that supports ordinary records, clocks, momentum conservation and the full protocol while failing the balance already exists here. A proof from those premises alone would contradict that example. Look for an independently motivated requirement on how records of the same motion compare when different particles carry the reference. Test it on both bands before assuming it selects the desired geometry.

The second priority is spatial locality. The timer and recoil construction conserves total momentum but couples several relative positions over growing distances. Can a fixed short-range interaction produce the required comparison with vanishing error, including the recoil? The first test of any proposed solution should be whether it accidentally makes every law pass.

[Checks and replay](Checks.md) document the nine numerical scripts, the scope of the 19 Lean statements, browser tests and distinctions between formal, analytical and model results. The full programme remains open.
