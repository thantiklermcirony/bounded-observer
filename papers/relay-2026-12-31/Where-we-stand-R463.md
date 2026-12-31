# How long must a clock remember that it has stopped?

**The Bounded Observer · R463 · Daniel John Murray · 30 December 2026 · Local review**

[Read the result](Draft-R463/Budget.md) · [Assumptions and tests](Draft-R463/README.md) · [Reproduce](R463-replay.txt)

The last study asked what a clock should do if an observer hears a bell without learning the elapsed time. This study puts the clock inside the experiment. Each tick can advance the system or leave it alone. After a stop, can the clock keep the system where it is while the same reversible rule keeps running?

**A short instruction can need a large memory.** Let the chance of stopping after the first use be one half. A ten-tick wait already leaves less than one chance in a thousand of a longer draw. Even so, if the probability of still seeing exactly one use must stay within 0.001 of one half at ticks 2 and 1,000, a closed clock of this kind needs at least 988 distinguishable levels. A 1,000-level clock works. These are levels, so ten ideal qubits have enough state space.

![Exact average and a controller attaining it](Draft-R463/Stop.svg)

## Three ways to test the conclusion

* [The best achievable average](Draft-R463/Budget.md) is exact for every initial stop probability and every inspection range in the discrete model. [Lean checks the matrix inequality](Draft-R463/Formal.md). [The last inspection](Draft-R463/Overrun.md) is a separate optimization.
* [A proposed phase experiment](Draft-R463/Probe.md) can read the same event with a small probe. Remove a reference level and a clock with a true reading of one quarter can give a signal of zero.
* [Leave the unknown motion running](Draft-R463/Static.md) and a new constraint appears. Under a fixed finite interaction the first perfect response on a sufficiently rich set of inputs precludes the required second response. [A quantitative version](Draft-R463/Robust.md) shows why growing the number of frequencies alone cannot compensate for a bounded spectral range when the first error must tend to zero and the second must beat the specified obstruction.

The observer, the clock and the physical system must obey compatible rules. We have cost bounds under two explicit quantum models. Both still assume the interactions, how the experiment is prepared and when a reading can be taken. This is progress on internal consistency. It leaves the selection of physical dynamics, spacetime, matter and the emergence of experience open. No device data enter these calculations.
