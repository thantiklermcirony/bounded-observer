# Can a reader give back its clock and still know more?

**Daniel John Murray · Bounded Observer · R491 · 31 December 2026**

[Change the input odds](Draft-R491/Reader.html) · [Study and code](Draft-R491/README.md) · [Collection](R452-R491.md)

In the [previous experiment](Where-we-stand-R490.md) a finite reference let a reader identify the beginning or end of a four-site clock more than 98% of the time. We allowed it to spend the reference. Require the reader to return the exact same reference state and success drops to **50%** for this pair.

That is not a universal rule. With a different three-level signal and a mixed reference, a small device returns exactly the same reference state for either input and gets **54.6875%** correct. After one particular answer the reference changes. The change disappears when the answer is ignored. The previous answer helps predict the next one. [See the numbers](Draft-R491/Records.md)

**What decides the difference?** Take the average incoming signal. Find the energy differences across which it carries phase information. Add and subtract those gaps in whole-number steps. Under average return a reader can approach any decision that only compares energies connected by those steps. Comparisons between different groups cannot help. This works for any finite collection of signals in the model. [Theorem](Draft-R491/Main.md) · [Physical construction](Draft-R491/Cycle.md)

For two messages differing only by a sign, balance can cancel the usable phase in the average. A known bias gives the reader something to calibrate against. Under average return, accuracy can approach certainty given enough memory and training. If return is required for each of these two messages, the best strategy is to guess the more common one. The theorem distinguishes those conditions exactly.

**Limits.** The result assumes specified quantum energies, conservation, fresh independent signals and access to stationary resources. The large-reader result is a limit over finite devices. The argument uses prior work on exact catalyst return and adds a decision problem. Ten component statements are machine checked. The general proof is written, with no experimental verification yet. [Proof ledger](Draft-R491/Kernels.md)

Next test how much information can pass when the reference comes back almost unchanged, since laboratory measurements have finite precision.
