# R501 · A detector can learn its own limits

**Daniel John Murray · The Bounded Observer · 31 December 2026 · Local mathematical research**

[Try the experiment](Draft-R501/Reading.html) · [Read the papers](Draft-R501/README.md) · [Check the proof scope](Draft-R501/Kernels.md) · [Replay receipt](R501-replay.txt)

The starting question was whether the observer has to be given a picture of the world before it can start doing physics. Here we give it one switch that answers yes or no, a repeatable way of waiting, and the ability to begin a trial again.

## The surprising reading is the one you throw away

Imagine a register with three independent fair bits that takes turns displaying them. Compare the first answer with the answer three ticks later. They always match. A quantum spin rotating through three perpendicular directions does exactly the same. In fact all uninterrupted comparisons at any separation agree in these two models.

Now read once in the middle and discard the answer. The bits still match. The spin matches only half the time. A second experiment, with a calibrated turn, distinguishes a spin with one orientation from a balanced mixture of opposite orientations. The [interactive comparison](Draft-R501/Reading.html) shows the three outcomes.

The mathematical result goes further. In a finite quantum device with a faithful stationary reset, one unchanging tick and trusted sharp measurements, a particular dependence in the list of correlations forces the signs to evolve reversibly within the device. The whole device can still lose information. The observer can compute the number of directions in the response, test how their products work, and forecast later signs. Some devices never pass the dependence test. Those failures are part of the result.

## What this connects

- **Records to quantum structure.** [The first paper](Draft-R501/Forward.md) recovers the response axes by waiting. A nonzero persistent orientation under its tests selects three. They are directions available to this detector. Equating them with the three directions of physical space remains an additional hypothesis.
- **Disturbance to a measurable bound.** [A finite comparison](Draft-R501/Finite.md) can put a lower bound on the size of a paired subspace without an exact repeat. Its protocol includes a sample count, a cutoff and failure rules. No physical trial has been run.
- **Memory to size.** [The fourth-reading theorem](Draft-R501/Orbit.md) separates two devices agreeing on every word through the first three visits. One set of later measurements needs a carrier of dimension at least six, another at least twelve. This uses the ordinary normalized trace and a reversible tick.
- **Ticks to conservation.** [A hidden spin](Draft-R501/Intervals.md) can reverse the answer halfway between apparently perfect returns. [Short waiting times](Draft-R501/Motion.md) supply an additional test that excludes these couplings to unobserved spins and can identify conserved occupations for rotating two-state factors.

## The unresolved step

Can an observer limited to these records certify the extra information needed between ticks without being given several independent clocks, separate sites or calibrated generators? One possible next test is to replace the exact short-wait limit by a finite certificate with a measured error budget. Without a speed bound, very fast dynamics can hide at every sampled time to arbitrarily high precision. A credible certificate has to expose that missing input.

R500 remains the public edition. This supplement contains five related mathematical notes, six reproducible numerical scripts and twenty supporting Lean statements. None constitutes a full derivation of physical spacetime, matter or consciousness. The broader programme remains open.
