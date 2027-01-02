# R561 · How many steps can a message survive?

**Daniel John Murray · Bounded Observer · Local research edition · 2 January 2027**

[Read the edition](Draft-R561/README.md) · [Exact test](Draft-R561/Records.md) · [Lifetime](Draft-R561/Lifetime.md) · [Limits](Draft-R561/Slow.md) · [Verification](R561-replay.txt)

Imagine a machine with eight letters. You write one on a card, send it through the machine repeatedly and try to read it at the end. All eight letters can survive every test up to seven steps. On the eighth, two letters can become identical. But if all eight can still be read without error at step eight, there is an alphabet the machine can carry forever. It may permute the letters, so the reader can need a clock.

The [general proof](Draft-R561/Horizon.md) assumes a fixed memoryless quantum channel of dimension equal to the number of letters, no side storage and no repairs. It works for every dimension. [The example](Draft-R561/horizon.txt) was tested from two through twelve. Even a tiny error voids the infinite-time guarantee.

## Why this belongs in the main project

The expression previously used to reward agreement around six steps of a loop now has a direct operational interpretation. It vanishes exactly when one unknown door can carry a full alphabet. The [three-copy calculation](Draft-R561/Records.md) reads that cost from the channel without seeing any door label. [Earlier work](Draft-R561/prior/TriplePrior.md) already contained the cubic contraction. The question here is what that quantity means for a physical record.

An outward journey and a return with independent door choices can preserve the letters forever even when forward repetition destroys them. A [wave calculation](Draft-R561/Lifetime.md) connects return probabilities to signed amplitudes. The calculation predicts a range of times in a specified limit where motion is visible while records remain almost intact. The [four finite simulations](Draft-R561/Slow.md) did not establish that limiting regime. They showed two speeds and a control signal that stayed active.

## What is still missing

A cost for lost distinctions does not determine the fundamental dynamics. We still put in quantum operations, the doors, sampling, scattering, and ways to prepare and read the observer. We need to find which records can be shared across a larger network when these resources are themselves physical. No universal spacetime, particle spectrum, history of the cosmos or origin of experience has been derived here.

Sixteen programs and six Lean files accompany the draft. The 29 checked declarations cover selected proof steps. The operational theorems require independent review. The earlier R560 edition is included so that the sources and calculations are available offline.
