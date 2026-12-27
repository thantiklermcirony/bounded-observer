# One ground state, different clocks

**Daniel John Murray · The Bounded Observer · R251 · 27 December 2026 UTC · Local research draft**

[Try the detector](index.html) · [Calculation and proof checks](Checks.md) · [File inventory](SHA256SUMS.txt)

Imagine two rings that look identical at rest. Every measurement on their ground states agrees. Give the particles any pattern of local phase kicks and the mean energy required agrees too. In one ring the two travelling waves keep pace. In the other, one wave can become so slow that an observer sees only its partner.

The example connects two research questions. Can the requirement that no work be available at equilibrium explain why one-way charge responses must balance? Can that same requirement explain why matter shares one speed? The answers depend on which parts of the response are available and at what resolution.

## Three results

| Question | Finding | Proof |
|---|---|---|
| Where is the missing signal? | A local energy budget limits the total unobserved response above a frequency cutoff. An inverse-frequency budget limits the part below a second cutoff. Exactly degenerate transitions must be handled separately. | [Finite-window theorem](Balance.md) |
| Does equilibrium select a common clock? | The ground state and every mean charge-twist cost are blind to a tunable speed splitting in an explicit finite-range family. Even an arbitrarily high fixed odd power of slowing is possible if we allow a corresponding finite range. | [Construction and failures](Clocks.md) |
| What follows for matter? | On a unit-charge hopping ring, the sum of the two opposite kick costs equals the first spectral moment. Multiple charges need care. A verified small error can force an integer imbalance to vanish, given a calibrated and complete mode assignment. | [Several hop lengths, charge and the atom](Matter.md) |

## What would be worth measuring

[Three readings](Static.md) turn the test into measurements of fluctuations, the energy cost of an instantaneous phase kick and the ground energy under a held field. In a unique ground state the last reading gives the needed inverse moment without a prior assignment of spectral lines.

For the first Fourier mode of a half-filled 64-site ring, keep the nearest hop fixed and tune the second one as in the construction. The sum of the two excitation energies stays at $4\sin(\pi/64)$ in the chosen units. The ratio of the two frequencies and their inverse moment change sharply. The early test would compare both directions, the two mean kick costs and the spectral sum, retaining the nominally missing low-frequency channel.

This is a falsifiable prediction of the specified finite Hamiltonian. It follows within ordinary finite quantum mechanics. No laboratory evidence, fundamental speed, relativistic symmetry or particle list has been established. Opposite responses need not be free particles. A linear branch may be accompanied by a much slower one.

## How to read the proof status

The programme's parallel notes on matter and equilibrium posed the two questions above. This study gives a self-contained response, including the conditions under which the proposed inference from charge balance to neutral atoms applies. The underlying spectral sum rules and Bloch argument have precedents linked in the papers. No priority claim is made.

[Twenty-three Lean statements](Record.lean) check selected identities and inequalities. [Five numerical scripts](Checks.md) include occupation-space diagonalisation, interacting systems, unequal charges, repeated site twists and counterexamples. The full analytical argument awaits independent review.
