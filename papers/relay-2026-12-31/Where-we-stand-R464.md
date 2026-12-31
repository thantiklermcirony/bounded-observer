# How can two waves see the same world?

**Daniel John Murray · The Bounded Observer · R464 · 30 December 2026 · Local mathematical study**

[Read in order](Draft-R464/README.md) · [Proof coverage](Draft-R464/Formal.md) · [Replay](R464-replay.txt)

Imagine two kinds of waves crossing a network. When the waves are very long, both give exactly the same answer about travel times in every direction. Look more closely and they split. Would an observer inside the network be able to tell what was hidden?

We worked this out in a family with three periodic labels and seven types of links. A receiver that loses one of the labels adds the responses of two neighbours. [Six such comparisons](Draft-R464/Erasure.md) can decide whether all the included components share the same long-wave geometry, provided the network continues by the same rule. [Paired measurements](Draft-R464/Paired.md) can do it even if the observer starts without an internal ruler. They require repeatable inputs and a way to compare inertia with stiffness.

![Signed response at the two wavelengths](Draft-R464/Waves.svg)

## Two predictions that can fail

**The remaining difference has a fixed shape.** Take the wave matrix that gives squared frequencies and subtract the part shared equally by every component. Compare the result at half a turn per label with the result at a quarter turn per label. The first must be exactly **minus four times** the second. Both can be zero. This prediction applies to the matrices in a common basis. It is not a ratio of speeds.

**One set of component axes must work everywhere.** In this seven-link family the components can be separated once and for all. Measuring incompatible axes at two wavelengths would falsify that prediction. [An explicit eighth link](Draft-R464/Mixing.md) achieves precisely this while preserving the entire long-wave equation. The minimum of eight requires the six independent coefficients of a three-label quadratic form to be available.

## A finite way to look

[Launch a line, then a point](Draft-R464/Return.md). Each trial only asks whether the wave ended at a vertex with its internal label changed into a perpendicular direction. In one example the line has zero chance of that outcome. The point has a chance of 0.817% per trial. For 366 independent point launches in this ideal example the probability of seeing at least one change exceeds 95%. A finite run with no detections can only set an upper limit.

This connects the [finite clock](Draft-R463/README.md) to the [earlier continuum criterion](https://github.com/thantiklermcirony/bounded-observer/blob/main/papers/relay-2026-12-26/Inside-R225/Signs.md). The [written proof](Draft-R464/Finite.md) also shows how two different continuations can produce exactly the same finite data. We cannot infer an infinite world, the number of spatial dimensions, universal coupling of matter, or Einstein dynamics from these tests. The new result specifies what would follow from a particular continuation, and how a finite observer could catch it failing.
