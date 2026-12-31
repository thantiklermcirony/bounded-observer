# How far must you travel before you can tell?

**Daniel John Murray · The Bounded Observer · R473 · 31 December 2026**

[Try both clocks](Draft-R473/Horizon.html) · [Proofs and calculations](Draft-R473/README.md) · [Review series](R452-R473.md)

Picture a row of clocks. Each hand points a little farther round than the last. In one world the hands make a full turn. In the other they turn halfway, reverse and end up pointing exactly where they started. Measuring only the size of the change at each step gives exactly the same answer everywhere.

Now start 40 steps before the turning begins. There are 128 increments in the turn. A move costs one call. Reading a clock costs another. The reader can compare alternative paths coherently and keep as much memory as it likes, but must reach each reading.

**For the first 105 calls, even a perfect reader cannot tell the full turn from the half-turn that reverses.** At call 106 a difference becomes accessible. For these two specified worlds, a calibrated reader can become certain at call 112. Without a reference for the starting phase, certainty takes 116. [See how the odds change](Draft-R473/Horizon.html).

Suppose instead that the reversals could be arranged in any way compatible with the stated rule. Call 106 is still the first chance to beat guessing across every allowed arrangement. Comparing two overlapping stretches of 64 steps is enough. The weakest signal is tiny. The [trial design](Draft-R473/Trials.md) gives a precise cost for a detector that only keeps bright or dark. Under its assumed error bound it needs at least 10,101 independent attempts to keep both errors below 1%. This is a calculation for an idealized experiment.

## Why this matters for the wider programme

[The previous result](Where-we-stand-R472.md) had found a tension. A clock unaffected by every other exchange could not carry the mathematical imbalance called the overlap index. This time we built a single connected finite system. It can have that imbalance globally, yet the clock can be exactly passive throughout the region an observer can reach. There is no separate hidden copy doing the work.

More strongly, two systems can have different global indices while giving all the same local measurements for a bounded time and the [same large-scale Dirac equation](Draft-R473/Wave.md) there. Even prescribing the same varying local mass and vector fields need not resolve the ambiguity.

That is a limit on what local success proves. It gives a way to design a better measurement and specifies exactly which extra assumptions make that measurement informative. We still put in the travel links, the clock controls and the fields. The next physical question is which of those controls someone inside the system could actually build from its own motion.

[Explore the two-window test](Draft-R473/Turns.md) · [Inspect the finite field](Draft-R473/Field.md) · [Replay log](R473-replay.txt)
