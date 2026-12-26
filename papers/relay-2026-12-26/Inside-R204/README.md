# What can an observer learn from a single laboratory?

**Daniel John Murray · The Bounded Observer · R204 · 26 December 2026 · Ongoing research**

[Interactive comparison](index.html) · [Experimental frequencies](Data.md) · [Main argument](Laboratory.md) · [Spectral test](Spectrum.md) · [Reproduce](Checks.md)

Give two laboratories the same preparation instructions and let each build its own detector. Each tries to answer a yes-or-no question as accurately as possible. If they keep agreeing on what can be distinguished, how much of the physics must they share?

**In a local quantum theory with stable translations, the answer can include the entire vacuum dynamics.** The agreement must cover all relevant randomized tasks, including comparisons across small changes of position. Testing individual pairs can miss a physical detector setting. The data below illustrate why that distinction matters.

## Three ways into the result

1. **See the problem in data.** In [ten superconducting-qubit runs](Data.md) we selected four preparations and three settings. After two exploratory runs we fixed the [comparison](Plan.md). Removing one setting left all 48 best pair scores unchanged in the eight later tables. Predicted success for the two randomized groups fell from 66.90% to 51.13% on average. These are scores calculated from published component frequencies. The [authors' experiment](https://doi.org/10.1038/s41467-026-69030-x) did not test our framework.
2. **Read the finite proof.** For spanning pure preparations in a finite-dimensional complex quantum system, [pairs and one mixed task per triple](Three.md) recover the symmetrized product of observables. In the example every pair score is constant as the phase changes, yet a mixed score moves by 4.65 percentage points. The [finite precision study](Precision.md) asks how reliably such differences can be measured.
3. **Start with particles.** [Two worlds with different mass ratios](Limits.md) pass exactly the same kinds of frame symmetry tests. A finite correlation experiment separates those two models when the apparatus couples appropriately. [One generic probe](Spectrum.md) goes further. Every open region containing allowed frequencies admits a positive test over some bounded range of displacements. A finite run with no signal leaves absence undecided.

## From records to spacetime

| Step | What the argument establishes | What it needs |
|---|---|---|
| [Prepare](Prepare.md) | Arbitrarily weak local changes can separate observables in principle | Vacuum cyclicity, controlled filters, possibly poor conditioning |
| [Compare](Laboratory.md) | A unique correspondence of effects, a linear displacement map and physical time evolution up to equivalence | Four continuous translations, quantum probabilities, an irreducible local additive vacuum theory, energy stability, fixed separating preparations, all binary effects, exact score equalities and a common time orientation |
| [Recover the local theory](Laboratory.md) | The same unitary transports all local algebras and ordered correlations | The comparison also holds for rooms shrinking to zero |
| [Find a Lorentz cone](Lift.md) | Two suitably independent changes can force the cone and, under extra compactness, a continuous action of the Poincaré cover | Actual equivalences, an irrational rotation condition and a specified rank test |
| [Allow calibration errors](Gap.md) | Three frame matrices within operator norm 0.015 of the stated templates suffice for the cone after normalization | Exact underlying symmetries in one common calibration. Arbitrary score noise is outside this bound |
| [Test the axes](Axes.md) | Velocity coverage can leave a preferred light ray. Orientation measurements can exclude it | A Lorentz cone and the stated continuity and coverage assumptions |

## Where this leaves the theory

These arguments use a continuum vacuum quantum theory as a starting point. They explain how an observer could recognize its dynamics and recover a geometric structure without inserting a physical Euclidean metric. They leave open why real laboratories should satisfy the exact comparisons, how much follows from noisy partial agreement, and what selects the world we inhabit. The spectral support alone even loses the distinction between one free field and two equal-mass copies. Multiplicity and interactions require more information.

[Verification scope and commands](Checks.md) distinguish the 27 Lean results from the paper arguments, nine replay calculations and browser tests. The qubit data illustrate a measurement limitation that ordinary quantum mechanics already permits. The field theory examples and the proposed three-level test supply conditional predictions.
