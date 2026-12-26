# R206 · What can an observer learn from a collision?

**Daniel John Murray · The Bounded Observer · 26 December 2026 · Research in progress**

[Open the interactive experiments](index.html) · [Check the results](Checks.md) · [General theorem](Adaptive.md) · [Conserved energy and momentum](Storage.md)

Imagine a particle passing a line of blank readers. Each reader should be able to tell which of two signals went by. The particle should still carry the signal afterwards. The readers all belong to the same physical theory as the particle.

**Making the records work does constrain the interaction. It leaves a precise ambiguity.** Different interactions can give the same answers to every question about the internal labels, even with perfect statistics. A reader able to recombine two different paths can expose the difference. How far that strategy reaches depends on what the observer can spend, hold and reuse.

## Four results to start with

1. **A law for comparing two given quantum evolutions.** [Adaptive](Adaptive.md) derives the best possible discrimination score under a total mean query budget. It works in any spatial dimension, including when the two candidate operations mix modes differently. The proof constructs controls common to both worlds. An ideal zero-cost reference state, arbitrary coherent controls and unpriced memory are required.
2. **What the comparison costs in a relativistic model.** [Energy](Energy.md) solves a family of scattering examples with different laws that internal labels alone cannot separate. [Storage](Storage.md) counts the peak energy held by an ideal apparatus with a momentum reservoir. Four passes halve the limiting peak required relative to one pass. This calculation keeps total energy and momentum conserved.
3. **When a single particle can leave many records.** [Records](Records.md) derives the sharp velocity threshold for writing a classical bit into arbitrarily many separate readers, each with a fixed number of particles. For each finite set of readers, all can approach perfect agreement. The time and space required can grow. [Pairs](Pairs.md) finds the same one-particle rapidity threshold with a different encoding and a single species.

4. **Why three particles can reveal a phase that two cannot.** [Triples](Triples.md) removes the reference particle. At fixed total energy and momentum a coherent comparison of two three-particle motions can detect every nonconstant analytic common phase satisfying reflection unitarity. This statement assumes control inside the same energy and momentum sector.

## A reading order for the physics

| Read | What the argument establishes | What it needs |
|---|---|---|
| [1 · Models](Models.md) | Which phase is invisible to all internal records and how a second comparison reveals it | Massive integrable quantum fields in one space dimension and a common scattering calibration |
| [2 · Records](Records.md) | Best marginal error and necessary and sufficient threshold for many copies | One pass, fixed particle counts, coherent labels, separated outgoing modes |
| [3 · Local operations](Local.md) | Approximation of preparation and readout on finite codes in bounded regions | Full local field operations, increasing time and region size |
| [4 · One species](Pairs.md) | Explicit normalized packets, survival of the source and simultaneous error bound | Coherence of vacuum and pair, phase-sensitive readout |
| [5 · Spectator cancellation](Products.md) | Why a marginal error can be smaller than a bound on the whole state | Factorized phases on disjoint packet modes |
| [6 · Resource penalty](Bound.md) | For ten readers at 1% individual error in one example, 131 fixed particles versus an infimum of 8.010025 mean particles with parity coherence | Single species, connected disjoint slower readers, different admissible preparations |
| [7 · Distinguishing laws](Energy.md) | Sharp asymptotic curves for hard and mean incident energy | A family of common scattering phases and access to the full output |
| [8 · Repeated comparisons](Adaptive.md) | Exact supremum for any pair of unitaries sharing a reference under the stated cost model | Coherent control between calls and a total budget in each alternative |
| [9 · Stored energy](Storage.md) | Exact score for a counted number of passes with a conserved reservoir | Ideal continuous reservoir, arbitrary operations within total energy-momentum sectors |
| [10 · Three particles](Triples.md) | Minimal particle number for detecting the hidden analytic phase at fixed energy and momentum, with no bypass | Single species, fixed count, coherent joint measurement |

## What this changes for the larger programme

R205 showed how to recover particle information and scattering amplitudes given enough access. R206 makes the **record itself** part of the collision and then asks which features of the law a successful record forces. For the two-label examples the entire copy threshold fixes one parameter. A whole common phase still survives. This is a concrete counterexample to uniqueness from those records alone.

The count of observers, counts of particles, energy held at one time, energy passing through an experiment, and number of uses are distinct resources. Calling an observer bounded without specifying the resource leaves the conclusion underdetermined. In the reservoir experiment a fixed reserve can distinguish every specified member of the family given enough calls. A fixed total incident budget loses sensitivity to sufficiently distant alternatives even with ideal coherent control.

The next physical test is whether a controller governed by the same local dynamics can create the blank, route and recombine the alternatives, and retain the result without a supplied menu of controls. Pure elastic diagonal scattering leaves individual outgoing momentum labels unchanged. Any proposed self-contained device must explain where mode mixing comes from. That question reaches directly into the selection of interactions.

These are mathematical results conditional on explicit inputs and synthetic tests. They do not establish a unique dynamics, a measured particle spectrum, gravity or an autonomous observer in three spatial dimensions. No experimental data or clinical claims enter this package. No priority claim is made. See the [proof and test inventory](Checks.md) for the boundary between the papers and Lean.
