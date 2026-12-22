[All studies](../../../ORDER.md) · [Original source](../../../collection/Rescue-Window/Exchange/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What the present leaves out

**Bounded Observer · 21 December 2026 · Local working edition**

[Open the interactive results](../../../collection/Rescue-Window/Exchange/index.html) · [Measured particle data](Particles.md) · [The return polynomial](Return.md) · [The hidden level](Third.md) · [Geometry and memory](../Commands/README.md) · [Earlier timing study](../README.md)

**What is enough to remember?** The strongest observation here is that a bit about the part of the past the present fails to predict is more useful on these trajectories than a fixed high or low label. The sharp mathematical result is that the number of states a system can occupy jointly puts an exact worst-case bound on how many records an exchange measurement must compare at once to recover all binary testing tradeoffs.

## A reader's route

1. [The particle experiment](Particles.md) starts from the physical data. On nine recordings one extra past position reduced squared error by 10.61%. A single carefully chosen bit retained 65.2% of that gain. Earlier exposure to the published result and exploratory choices are documented.
2. [The return polynomial](Return.md) relates cyclic observations, the information available to a binary detector and the project’s earlier boundary counterexample. For a common span of at most $n$ levels, order $n$ suffices and in the worst case is necessary under the exchange-only rules. It also gives a product over primitive cycles. This is the connection to zeta functions.
3. [The third level](Third.md) shows how two sources with identical pair readings can have arbitrarily different ideal evidence from rare outcomes. A positive detector floor changes the answer and gives a quantitative crossover.
4. [The geometry study](../Commands/README.md) asks where the same mathematical structure is observed, built into apparatus, or inferred from measurements. [The readout theorem](../Commands/Average.md) gives copy costs even for average accuracy. [The earlier timing study](../README.md) and [gravity counterexample](../../Observer-Viability/README.md) remain separate.

## The pattern across branches

| Branch | What a short record misses | Which comparison helps | Exact limit |
|---|---|---|---|
| Returns and quantum chance | Mixture weights alone omit coherence | Permutation cycles across copies | Binary tradeoffs follow from the determinant under the specified access rules. |
| Memory and feedback | A position can hide where the particle came from | Keep the sign of the unexplained part of the earlier position | Observed gain on one archive. The Gaussian fraction is conditional. |
| Geometry and relativity | One straight-line distance says little about rare likelihood ratios | Independently measure purity, pair overlap and detector accuracy | Qubit likelihood geometry is hyperbolic. The universe's spatial curvature is a separate observable. |
| Boundaries and gravity | Equal energy histories admit opposite entropy changes | Exchange the reduced states of independent preparations | Recovers the minimum in the given single-excitation example. A universal matter–geometry law remains open. |
| Biology and stability | A steady pool can hide active turnover | Compare history dependence across times and inspect rank | No matched cellular data were supplied for the proposed exponential law. |
| Human and machine prediction | An old high or low label can discard the informative contrast | Choose the retained bit for a specified later question | These particle data say nothing direct about felt experience. |

The determinant appears in both measured forecasting and finite matrix comparisons. A shared formula is a way to generate precise tests. It does not identify the physical mechanism across these fields. The earlier [project map](https://github.com/thantiklermcirony/bounded-observer/blob/c6bf12fe34bd38f21261844b8117775915718c28/docs/reading-order.md) separates assumptions, results and failures.

## Verification

For these additions use Python 3.12 with NumPy 2.3.5 and h5py 3.16.0 or compatible versions. In this directory run the commands below. Create a new empty particle-data directory for the download. The downloader uses curl with HTTPS byte ranges and validates ZIP entry checksums. It fetches about 49 MB of the V2 archive. If that host does not support ranges, download the [V2 archive](https://zenodo.org/records/19881972) and copy its nine Raw_Data_Fig_1-3 position files into particle-data, prefixing the basenames with the matching numbers in [the file list](../../../collection/Rescue-Window/Exchange/particle-files.txt). Both analyses verify exact SHA-256 digests. The raw records stay at the cited source.

    python -B exchange_check.py
    mkdir particle-data
    cd particle-data
    python -B ../get_particles.py
    cd ..
    python -B particles.py particle-data
    python -B onebit.py particle-data

The last replay includes the planned output first, then the exploratory work. Compare [exchange results](../../../collection/Rescue-Window/Exchange/exchange-results.txt), [planned results](../../../collection/Rescue-Window/Exchange/particle-results.txt) and [exploratory results](../../../collection/Rescue-Window/Exchange/onebit-results.txt). Minor floating-point differences are possible. The numerical root checks use a direct eigenvalue calculation independent of the closed formula. The interactive page uses the recorded summary values and calculated curves and works offline. Open index.html after extracting the complete archive.

In the [parent Lean environment](../REPLAY.md) with Mathlib, compile the two standalone additions.

    lake env lean -DwarningAsError=true Exchange.lean
    lake env lean -DwarningAsError=true ReturnMemory.lean

[Exchange log](../../../collection/Rescue-Window/Exchange/Exchange-log.txt) and [memory log](../../../collection/Rescue-Window/Exchange/ReturnMemory-log.txt) contain 17 checks of selected identities. The nine matrix and eight prediction statements were checked with the standard reported axioms. The full exchange theorem, analytic probability arguments and empirical interpretation require ordinary review. Formal checking of algebra is not an empirical test.
