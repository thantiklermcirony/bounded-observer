# How much geometry must an observer remember?

**Daniel John Murray · The Bounded Observer · R234 · 26 December 2026 UTC · Research in progress**

[Interactive example](index.html) · [Main argument](Resolution.md) · [Finite-duration detectors](Duration.md) · [Checks and limits](Checks.md)

Imagine sending a description of a region of space to a second observer. They will ask about its material energy later. They have yet to decide which part to measure. How much must you preserve so your message can answer their question reliably?

One answer has an unexpected consequence. Suppose small errors in the geometry and its first derivatives can always be made small enough to protect the energy estimate for **every** smooth spatial window with bounded height and slope. The window can be chosen after receiving the message. Local curvature involves second derivatives and can still be very uncertain.

Under the assumptions below the only possible scalar energy laws have the Einstein form plus a constant. The general calculation starts with **one clock reading**, with no prescribed momentum, gravitational action, space dimension above one or upper limit chosen for the differential order. It permits a constant response too.

## What the argument costs

1. We start inside a smooth Lorentzian spacetime. A clock is represented by a future unit direction.
2. One local coordinate-independent scalar law uses the metric and that direction. It is defined for every smooth trial geometry, even if the available matter could never produce it.
3. In the first version the law is smooth and uses some finite number of derivatives. In the second version a regular first variation and a linear error bound replace that order assumption.
4. We impose the stated resolution requirement on every patch and trial. The first derivatives must be enough. Neither bounded memory nor the existence of a clock proves this.

For a spatial cut the result is $E(u)=aG(u,u)+b$. If material stress $T$ agrees for an open set of nearby clock directions, it follows that $T=aG+bg$. The paper leaves $a,b$ open. Varying densities exclude $a=0$.

For a detector averaging over time as well, $cR_g$ is also possible. Material conservation together with a single history of varying scalar curvature removes this term. The hypotheses do not determine the dimension, particles, interaction strengths or initial conditions.

## Why this is a shift from R233

R233 inferred the Einstein form from slice data for energy and momentum and the ability to redistribute pressure. The main proof here drops that preparation requirement entirely. In exchange it needs the rule even on unavailable trials and takes a position on what counts as a small observational error. A separate [argument on physical histories](Energy.md) drops the momentum postulate at the cost of strong pressure control and either conservation or preparations preserving momentum.

The alternatives matter because there is a serious failure case. In a specified quadratic theory two expanding histories can have **the same geometry, expansion and instantaneous curvature** with material energies 3 and 3.5. They differ in the rate of change of curvature. No observer reading just that snapshot can always do better than an error of 0.25. A second clock record can help.

## Reading order

| Read | What it settles under its assumptions |
|---|---|
| 1 · [The record](Resolution.md) | A finite-message criterion and the two classification proofs for instantaneous spatial totals. |
| 2 · [The detector takes time](Duration.md) | What extra term survives finite duration and when it disappears. |
| 3 · [Ripples](Ripples.md) | A positive conserved counterexample on a particular family, a finite decoder and two different errors from choosing the wrong input precision. |
| 4 · [Energy without momentum](Energy.md) | A different route restricted to admitted histories. The pressure preparation required here is much stronger. |
| 5 · [Finite moving observers](Stability.md) | An error bound using finitely many matching curvature records and energy readings, with no differentiation of noisy data. |
| 6 · [The extra degree of freedom](Mode.md) | A continuous interval test. A specified expanding quadratic competitor can copy either timing target individually, yet one of the two must miss by more than 0.00005 model time units. |
| 7 · [Proof and reproduction guide](Checks.md) | The 14 Lean results, the four calculation reports, the coverage and the limitations. |

The timing comparison assumes fixed mass, a specified matter inventory, flat homogeneous expansion and tight calibration. The 220 idealized tags include a mean energy budget. The sensing and control hardware has yet to be incorporated. The result is a model discriminator. Neither that model nor the stability premise has been tested here on the universe.

## The next decision

**Can a physical instrument justify the first-derivative error budget without first assuming the gravity equation?** One possible route is to derive the record from exchanges of clocks and freely moving material. The rival route keeps a dynamical curvature record. The decisive comparison should count the instruments' own stress, timing error and access to a finite interval. A stable curvature-memory alternative at the same observable cost would defeat the proposed selection argument.

The written derivations await external review. The programme has a conditional gravity result and a concrete way it can fail. A derivation of the whole physical framework remains open.
