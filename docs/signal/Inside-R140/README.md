[All studies](../README.md) · [Original source](../../../papers/signal-2026-12-25/Inside-R140/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# When the answer disappears

**Daniel John Murray · The Bounded Observer · R140 · 25 December 2026 · Working paper**

[Interactive example](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R140/index.html) · [Reproduction guide](Checks.md) · [Detailed test of a finite record](Memory/README.md)

Can an instrument produce a signal, pay for the energy, compare two paths and hold the result, all under one time-independent interaction? A finite model can do this for a time. Its best instant also demonstrates the difference between **a reading** and **a durable record**.

## Result in brief

A trapped oscillator initially holds exactly one quantum. It can convert to a pair of waves through two matched paths on a three-site ring. A binary control changes the relative sign of the paths. Two counters, one per wave species, compare the paths. Neither counter by itself identifies the sign. Jointly they can identify it without error, unless both are blank.

The probability of a blank result goes exactly to zero at a time between **7.27270022 and 7.27270024** in the model's units. Three nearby inspections of the sign alone succeed together with calculated probability 0.999790278. The model can later take the excitation back. At time 20 only about 57.6% of runs with no prior inspection have a readable result. No time or energy scale here is a measured property of nature.

In the related ideal wave limit, adding the counts too early erases information. Let $K$ be the number of emitted pairs and $Q$ the probability that the total differences tie. We find $`Q\,\mathbb E K\to1.0942198\ldots`$ at the critical coupling. The same input admits a measurement with inconclusive probability decreasing faster than every inverse power of time. Keeping track of which wave patterns arrived makes the difference.

## Derivation and checks

1. **[Transport](Transport/README.md)** solves the mixed critical envelope from R139. In rescaled coordinates the conversion kernel divided by time tends in square integral to a constant on a triangle. The singular amplitudes divided by time tend to $1/[\pi^2(2j+1)]$. The full vacuum count is larger than one matched coefficient suggests. The R139 joint input-output coefficient accounts for one eighth of the mean, its output alone for two thirds and the best single mode for $8/\pi^2$.
2. **[Pair](Pair/README.md)** quantizes the source in a regulated two-path model. It derives the charge ledger, the sign rule and a spectator calibration of the conjugating response. A depleting simulation compares one through five initial quanta with a prescribed pump.
3. **[Memory](Memory/README.md)** includes both counters in the same Hamiltonian. An integer and rational calculation brackets the perfect instant. Sequential projections show why a series of readings is a different experiment.
4. **[Cost](Cost/README.md)** proves a controlled large-source limit for selected observations. It also gives a no-go result. An exact finite source carrying a fixed multiple of the ideal mean cannot match the entire critical count distribution with vanishing error. At the ideal mean, the two leading modes alone give at least about 29% overflow probability in the limit. The sharp growth requirement remains open.
5. **[Window](Window/README.md)** solves the optimum error-free sign reading with abstention for joint access within charge sectors. In the ideal vacuum limit, resolving matched waves attains it. Loss changes the question.
6. **[Signs](Signs/README.md)** gives a separate single-path construction with coherently shared references. The three-quantum minimum there includes a requirement of sometimes retaining pump energy. Here a second path is available and the pump empties at the perfect instant. The two resource comparisons cannot be interchanged.
7. **[Evidence](Evidence/README.md)** checks a weaker gain and noise relationship in two published experiments. Neither apparatus implements this finite clock. Finite displacements, calibration and incomplete phase information limit what can be concluded.

## Scope and prior work

The calculation uses bosons, a time coordinate, a spatial regulator, a prescribed interaction kernel, an exactly resonant carrier, a relative path convention, degenerate memory and a prepared blank state. It recovers the chosen weak envelope in ordered limits. It does not quantize the original nonlinear clock, derive an isolated source lifetime, solve the localization of the counters or show how an internal observer knows when to inspect them. The one-quantum ring is a finite example distinct from the long-time line asymptotics.

The pair Hamiltonian, phase references, thermal mode statistics and state discrimination have substantial precedents. See [Chinni and Quesada on depletion](https://arxiv.org/abs/2312.09239), [Birrittella, Alsing and Gerry on phase](https://arxiv.org/abs/1910.12124), [Avenhaus et al. on multimode counting](https://doi.org/10.1103/PhysRevLett.101.053601) and [an optical discrimination experiment](https://arxiv.org/abs/quant-ph/0007063). The contribution proposed for scrutiny here is the particular critical kernel, count and detector limits, and the finite construction with explicit timing checks. No priority or experimental discovery is claimed.

**What would change the conclusion?** A failure of the kernel identities, finite crossing certificate or overlap bound would directly challenge a mathematical step. A physical implementation would need calibrated source number, indistinguishable paths, resolved loss, measured detuning, time references and a way to carry the record away. The next stringent test is to replace the global counters and chosen inspection time with propagating local records that persist through reabsorption. There is no deduction here about mental states or medical interventions.
