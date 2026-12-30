# How close is close enough to identify a laboratory?

**Bounded Observer · R440 · Daniel John Murray · 30 December 2026 · Research draft**

[Proofs and checks](Draft-R440/README.md) · [Previous question](Where-we-stand-R439.md) · [Replay](R440-replay.txt)

Imagine watching a dial and a hand that advances it. If the dial has three positions, there is a limit to how well two internal levels can fake that behavior. Which error would expose them? It depends on how well we know the two controls.

In a three-position example with two levels, the smallest squared error in a specific return relation is **2** with neither period fixed, **3** when the dial closes exactly and **3.75** when both operations do. These are squared matrix errors, not probabilities. The first minimum follows from previous work. [The calculation](Draft-R440/Threshold.md) gives the general minimum when one period is fixed.

[The repair theorem](Draft-R440/Repair.md) goes further. It finds corrected operations that act on a common laboratory factor and bounds how far they moved. That lets us carry a calibration error through to [a later event probability](Draft-R440/Record.md), if we also know how the observer prepared the room and which controls it used.

There is a limit. One faulty sector can be almost invisible in an average over a large room. An observer who can prepare a superposition involving that sector can still expose the fault with certainty. [See the numerical examples](Draft-R440/repair.txt).

This is a step toward justifying where the observer's laboratory sits inside a larger world. It assumes the programme's finite return representation and reversible controls. It does not establish that nature supplies the controls or initial states needed for this experiment.
