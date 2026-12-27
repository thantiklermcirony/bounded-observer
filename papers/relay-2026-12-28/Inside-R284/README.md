# R284 · When a finite source gives itself away

**Daniel John Murray · The Bounded Observer · Local research edition · 27 December 2026 UTC**

[Try the interactive guide](index.html) · [Main paper](Horizon.md) · [Measurement plans](Experiments.md) · [Verification](Checks.md)

Imagine a device with room for four spare pairs of particles. One pair comes in every turn. The device can send out zero, one or two pairs. A reader who counts correctly may still miss how the source works. What changes if the reader keeps the outputs and compares them?

**No finite stationary device in this model can imitate the ideal shared phase on every consecutive pair of outputs.** Yet with enough internal memory it can match every count probability in a chosen short window, while the smallest possible local quantum discrepancy scales as the inverse sixth power of the charge range.

## What a longer observation buys

For a store four steps wide, **66 outputs** are necessary and sufficient for an unrestricted joint test with at least 95% guaranteed detection and zero false alarms on the ideal source. This exact threshold allows the competitor to design its starting state for the test. A passive fermionic measurement with a random rotation reaches the same guarantee by **69 outputs**. Both results assume complete collection, perfect readout and a known bound on every place energy can go.

As width grows, the needed horizon grows quadratically. The leading coefficient for that zero-false-alarm problem is about 1.85189. The stationary version also has quadratic order. Its exact coefficient is open.

## How the arguments fit together

1. [The observation horizon](Horizon.md) gives the exact finite optimum, a device attaining it, the passive comparison and the limiting calculation.
2. [Testing every boundary](Neighbors.md) closes the loophole of selecting convenient blocks. It proves a nonzero discrepancy even at two consecutive sites.
3. [What an extra memory changes](Memory.md) shows the inverse sixth-power local bound has the right order and identifies where a simpler memory fails.
4. [Measurement designs](Experiments.md) compare coherent storage with small interferometers, derive a parallel test, and give an explicit conditional noise and loss plan.

## Place in the wider programme

R283 showed that a device can return to the same state after an aligned block. This study puts the observer in control of when comparisons occur. What looks independent at short range can become distinguishable because the source is subject to the same conservation law on every turn.

These are conditional quantum results. We assume the detector, the fresh inputs and conservation. This work gives neither an independent experimental finding nor a derivation of universal dynamics, spacetime, matter or subjective experience. The comparison prices the source's charge range while allowing the reader ideal storage. Accounting for the reader and the process that prepares each input remains essential.

[40 selected Lean statements](Record.lean) · [Dependency reports](Record-log.txt) · [Replay and scope](Checks.md)
