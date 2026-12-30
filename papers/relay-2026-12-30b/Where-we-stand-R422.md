# The cost of leaving one trustworthy answer

**Daniel John Murray · The Bounded Observer through R422 · 30 December 2026 · Local follow-up to the R421 release preview**

[Guide](Draft-R422/README.md) · [R421 overview](Where-we-stand-R421.md) · [Checks](R422-replay.txt)

Imagine a visitor who can read just one light. A huge machine stands behind it. Could we make that light as reliable as we please simply by adding more machinery out of sight?

**At a fixed deadline, there is a limit.** Suppose the light starts in the same state for either input, every local interaction has a bounded strength budget, only a bounded number of parts interact in each term, and no external clock switches the machine off. Require the right probability whenever the visitor arrives during a fixed interval. Then a [positive error floor](Draft-R422/Local.md) remains for any two different target probabilities. This statement permits entangled starting states and needs no Euclidean layout. The floor can be too small to matter in practice.

**Give it time and the answer changes.** A signal controls one link in a chain. A single excitation crosses that link and flips a flag. If the link is absent, the flag stays down. In [a model with bounded occupied energy range](Draft-R422/Chain.md), the waiting time needed for each extra digit of reliability depends on how long the answer must stay available. The machine matches a general lower bound in its order of growth. At a fixed reading duration we gain from the flatter region near complete transfer. A fixed fraction of the total running time gives a different scaling.

**What if the switch is imperfect?** In a related [comparison with setting uncertainty](Draft-R422/Bands.md), increasing the timing precision eventually stops improving the order of the guarantee. The larger of two tolerances controls it. That construction changes the speed of the whole chain. The uncertain single-link case remains open.

## Why this bears on the larger programme

The observer is part of the system being modelled. If an argument assumes a comparison is available, we can ask where its evidence comes from, how quickly it can arrive and how long it remains readable. These questions put limits on the physical process allowed to implement the comparison. They do not yet select the dynamics of nature.

The next sharp test is to keep the signal on one bounded local term while allowing uncertainty in its value, and require a readable flag at a specified distance. A comparison with the controlled chain can separate the time spent resolving the signal from the time spent carrying the result. The strength and connectivity assumptions must stay visible.
