# What a little damage buys you

**R492 · Daniel John Murray · 31 December 2026 · Local research edition**

[Try it](Draft-R492/Return.html) · [Read the study](Draft-R492/README.md) · [Audit the checks](Draft-R492/Kernels.md) · [Replay](R492-replay.txt)

Imagine a clock with two possible messages. To tell which was sent you borrow a second clock. The owner tests whether the borrowed clock still has exactly the state it arrived in. How well can you do while almost always passing?

For [the four-site clock](Draft-R490/Grid.md), exact return leaves you guessing, even with a finite mixed reference. That was [R491](Where-we-stand-R491.md). Here we allow a small failure probability and require the reference to be pure. Count all guesses, including those on failed returns.

**The size of the concession matters.** If the allowed failure probability is divided by sixteen, the leading power of the advantage reduces by a factor of four for fixed equal weights on energies zero and one, by about 2.52 when the two weights can be chosen for each target, and by two with enough levels inside the same bounded energy span. These are [asymptotic powers](Draft-R492/Sharp.md). They do not predict a precise ratio for a particular pair of devices.

**One number to check.** With exact conservation, a pure reference occupying at most two energies and a mean failure probability no larger than one in ten thousand, accuracy must be below 57.655 percent. This [finite upper limit](Draft-R492/Test.md) can be checked with rational arithmetic. Devices with extra phase sources or imprecise energy relations require a different analysis.

**Why it matters to the programme.** The same message has different accessible content depending on what has to remain available afterward. A [general estimate](Draft-R492/Robust.md) puts this observation in terms of all measurement outcomes, including a small error in conservation. It can lose predictive power if the energy separation is small. The calculations assume finite quantum theory and the stated dynamics. They do not establish which apparatus nature provides.
