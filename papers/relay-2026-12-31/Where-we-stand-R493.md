# What can one qubit buy?

**R493 · Daniel John Murray · 31 December 2026 · Research draft**

[Try the curve](Draft-R493/Cost.html) · [Study guide](Draft-R493/README.md) · [Read the proof](Draft-R493/Qubit.md) · [Verification](Draft-R493/Kernels.md)

A message begins at one of the two ends of a four-site clock. A reader with one borrowed qubit has to name the end, then return the qubit. We measure how much it changed by trace distance. This tells us how distinguishable the returned state is from the original using the best measurement.

Under exact additive energy conservation the [best possible scores](Draft-R493/Outcomes.md) are now specified for every allowed distance. Perfect return leaves the reader guessing. A distance of 0.01 lets it reach about 59.70 percent. A distance of 0.10 lets it reach about 72.25 percent. Even if the qubit can be used up entirely the limit is about 72.36 percent.

**Why this is an exact answer.** Only three spacings between the qubit's energies can help. Each useful comparison costs a loss of coherence. The proof bounds that cost for all three spacings and supplies a matching device. It allows mixed references. The optimum is attainable while returning the same average state on either input separately.

**What remains hidden in an average.** At a distance budget of 0.10, sort the trials of this device by whether the reader was right. The distance on correct guesses is about 0.031. On errors it is about 0.280. Those states become visible when the true labels and answers can be compared. The best curve under a restriction on every such group is still open.

The [earlier study](Where-we-stand-R492.md) restrained the chance of failing a projection test. This study restrains a trace distance. Those quantities can differ. Neither study supplies laboratory observations. The result is for a particular clock and reader under specified dynamics.
