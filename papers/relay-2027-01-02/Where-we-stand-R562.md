# R562 · Does a record last as long as we thought?

**Daniel John Murray · 2 January 2027 · Local research edition**

[Five-page paper](Draft-R562/paper/SharpLifetimes.pdf) · [Proofs and tests](Draft-R562/README.md) · [Replay log](R562-replay.txt) · [Previous step](Where-we-stand-R561.md)

A machine can forget a qubit while still remembering every letter you sent through it. That distinction gives a concrete way to check a result in an existing quantum-information paper.

## The smallest useful example

Give the machine three levels. At each step it removes the phase between the first level and the other two, then turns the internal basis. A qubit written entirely on the last two levels survives step one. At step two no qubit survives, yet all three ordinary letters are still readable. Step three loses one letter. Step four loses the last distinction between perfectly readable letters.

The [published first-failure definition and Proposition C.12](https://quantum-journal.org/papers/q-2025-11-14-1910/pdf/#page=27) would put the first quantum failure at or before step one for this example. The [Lean witness](Draft-R562/ThreeLetters.lean) checks the channel identities, recovery on a plane and all the relevant product spaces. We give a written proof that the corrected worst-case first failure is step $d-1$ for the specified class in dimension $d$. The same construction attains the classical bound $2d-2$ and the multiplicative index bound. These are mathematical results proposed for external scrutiny. This is not a correction issued by the journal.

## The consequence for a bounded observer

A message comes with several different lifetimes. The one that matters depends on which distinctions the observer must preserve and which operations are available. [Two forward passes](Draft-R562/Bench.md) distinguish devices that agree on the specified round trips. [One bit of a clock](Draft-R562/Route.md) can restore a whole alphabet when a path is forgotten. [Two networks](Draft-R562/Spectral.md) agree on all 450 transport eigenvalues and a third-moment test yet keep five versus seven letters. A fifth moment separates them.

The [first-return protocol](Draft-R562/Home.md) lets a reader at one site test whether a full alphabet can be shared network-wide. It uses three independent journeys and a local comparison before and after travel. If the journeys share the same hidden disturbance, the reader can be fooled. A finite positive error tolerance also leaves room for rare events that eventually erase all distinctions.

## Companion result received after R561

The shared-stock explanation for selecting only one end of the stack has been withdrawn. I verified the middle-wall obstruction and derived an [exact probability bound and a conditional counterexample](R562-Middle-wall.md). The proposed number of digits of fine-tuning needs an additional scaling law. The argument does not settle the physical origin of handedness.

## Research decision

Keep the correction short enough for a quantum-information specialist to check independently. Keep the network work as a separate test of the programme. The immediate physical challenge is to construct the clock, repeated preparations and independent records using only the system being tested. Success on these channels alone would still leave the selection of physical dynamics, spacetime, matter, cosmological history, life and subjective experience unresolved.

The full archive includes R560 and R561 because the network papers use those results. The local paper and reproducibility files have not been submitted, emailed or published.
