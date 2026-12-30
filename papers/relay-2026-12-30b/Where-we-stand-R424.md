# How much order did the observer need?

**Daniel John Murray · The Bounded Observer through R424 · 30 December 2026 · Local follow-up**

[Full guide](Draft-R424/README.md) · [The question in R423](Where-we-stand-R423.md) · [Reproduction](R424-replay.txt)

The earlier device started with every position on the left occupied and every position on the right empty. It used that difference to carry a signal to one light. What if either side has both particles and holes?

## It matters how the particles move

**In the free line**, the difference in average occupancy drives the signal. [The waiting-time law](Draft-R424/Supply.md) has two parts. Halving that difference doubles the distance term and quadruples the reliability term in the scaling law. This applies to the specified interior densities. [Repeated ideal readings](Draft-R424/Visitors.md) still work in the same order of time. [The crossover calculation](Draft-R424/Transition.md) predicts how the error rises and where to put the mark when the difference becomes small.

**At equal occupancy** the free line loses its advantage. With both sides half full on average, a marked particle initially placed on the left [fails to cross at least half the time](Draft-R424/Symmetry.md). This already defeats the setting that needs a crossing.

**Change the interactions** and a different result becomes possible. [Five qubits with two controlled exchanges](Draft-R424/Degree.md) answer the same net-transfer question at the first cut with worst error below 44.3% at half occupancy and below 20.6% at quarter occupancy. The free lower bounds there are 50% and 25%. The comparison covers continuous signal ranges and the full reading window for a single inspection. It keeps the bounded number, size and strength of interactions. It changes which transitions can depend on the state of nearby particles. The device starts with one certain occupation and a blank flag. It does not make a working observer from equilibrium for free.

## Why it matters to the whole programme

One requirement can allow more than one dynamics. A useful test of a proposed universal explanation is to exhibit two allowed devices, supply them with the same question and ask where their answers must part. Here a simple change to the interactions breaks a proposed universal error floor. The result tells us exactly which assumption needed scrutiny.

In a separate [comparison with reversed motion](Draft-R424/Exchange.md), the net transfer alone retains all the evidence about direction contained in the starting and ending configurations of the unforced ensemble. That is an exact connection between the physics and computing questions. What an observer needs to retain depends on what the observer must decide.

These are ideal model calculations. The laboratory comparison is still open. So is the central question of which dynamics can produce the preparation, record, readout and observers together. Neither a universal evolution law nor a derivation of all physical phenomena follows from these results.
