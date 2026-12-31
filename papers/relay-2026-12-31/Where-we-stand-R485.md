# Can an observer tell whether the world keeps a record?

**Daniel John Murray · Bounded Observer · 31 December 2026 · R485 research draft**

[Try it](Draft-R485/Return.html) · [Read the proof](Draft-R485/Main.md) · [Circuit experiment](Draft-R485/Bench.md) · [Verification](Draft-R485/Kernels.md) · [Study guide](Draft-R485/README.md)

A sealed box remembers a single bit. Button A uses the bit to decide whether to change the phase of a passing quantum signal. In one box the bit stays put. In the other, button B flips it without changing the signal passing through B.

**Every experiment with one or two button presses agrees between the boxes.** Even a laboratory with a quantum memory cannot separate them that quickly. But try comparing two signals, sending the first through A, pressing B and sending the second through A. Compare the same pair again.

| Calls | Unchanged bit | Toggling bit |
|---|---:|---:|
| AA | Always agree | Always agree |
| ABA | Always agree | Disagree half the time |
| ABBA | Always agree | Always agree |

These are ideal predictions for the two comparison readings. We checked all [24 circuits](Draft-R485/bench.txt) exactly. There are no hardware measurements.

## Why the third press matters

In a finite class of devices this works far beyond the example. Suppose the unseen register starts with every direction represented, each button has a fixed action and there is no unmodelled drift. Each button must admit its own full-support equilibrium when fed random signals. The observer needs fresh mixed carriers, reliable storage, a choice of which button to press and an ideal comparison.

If every adjacent and every single-interruption comparison has exactly zero probability of changing sign, **all future experiments can be explained by a table of reversible actions chosen once at the start**. The interior can still change. Its changes have no further visible effect. The proof covers arbitrary later interventions with classical button choices. A finite run of silence cannot establish exact zero.

Two traps matter. Fresh random noise can also change the sign. And a single equilibrium observed under random use of all settings can be misleading. [Four hidden states](Draft-R485/Balance.md) pass every short comparison under that weaker premise and reveal the difference on ABCA.

## What this adds to the programme

The [original exchange law](Draft-R485/LawSign.lean) now gives an exact algebraic condition for the order comparison in a reversible representation. Calling one of those operations a physical swap requires a way to implement it. The [new argument](Draft-R485/Main.md) explains what that measurement can establish about the reliability of a reference.

A different question is whether noise is fresh on every visit. With independently restarted experiments and a hidden register of dimension at most *h*, the sharp worst-case depth is [*h* squared](Draft-R485/Horizon.md) calls. The number of measurements needed at that depth can be much larger. A [stationary model](Draft-R485/Stationary.md) erases every single uninterrupted journey yet protects 36 logical qubits across 96 carriers with joint encoding.

The [anonymous mathematics project](Draft-R483/Langlands.md) contributed a checking method. We used it to check [nine selected statements](Draft-R485/Kernels.md) with two additional local programs. We did not need its proposed arithmetic results. The full experimental arguments are on paper. The programme still needs to explain which interactions and resources a physical observer actually has.

[Replay log](R485-replay.txt) · [All 34 studies](R452-R485.md)
