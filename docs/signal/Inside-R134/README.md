[All studies](../README.md) · [Original source](../../../papers/signal-2026-12-25/Inside-R134/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# R134 · Which clock?

**Daniel John Murray · Bounded Observer · 25 December 2026 · Working research**

[Explore the physics](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R134/index.html) · [Explore the IDA example](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R134/Choice/index.html) · [Reproduce the checks](Checks.md)

## Why equal readings can mislead

Give three clocks a total of zero momentum. Measure the displacements when each has recorded one second of its own time. Suppose the distances balance for the specified split at every accessible momentum. What does that tell us about matter?

**It leaves an arbitrary function of rest energy.** Add a second, independent test. Rebuild the same total rest energy with different arrangements of two tracers and compare the momentum needed per unit of very small speed. Now just one offset and one slope remain. Change the number of tracers in one more comparison. That exposes the offset. On an accessible continuous family with the stated clock and energy assumptions, the result is

$$
E^2=m^2+a p^2 .
$$

Here $m$ is rest energy. The coefficient $a$ comes from measured response. A common value across matter, the relation to light and the conditions required for each test remain open. The structural result is conditional. Boundedness by itself supplies none of the balance laws.

**An example worth trying.** In units with $a=1$, replace the energy by $\sqrt{(m+0.25)^2+p^2}-0.25$. This alternative passes the three-clock test and every same-count response comparison. Compare five pieces at 10 with three at 13 plus one at 11. Both totals are 50, but they differ in response by exactly 0.25. Our next physical question is whether the rest-energy comparison can be calibrated independently of the law it would test, for example using internal levels while accounting for recoil and binding. A demonstration must distinguish the instrument's own offsets from the matter law.

## Read in this order

1. [Recoil](Recoil/README.md) gives the shortest conditional route. [The combined Lean implication](../../../papers/signal-2026-12-25/Inside-R134/Recoil/Recoil.lean) uses the same hypotheses along an entire energy path. A sparse finite test bounds the observed slopes. It cannot certify the path between sampled values.
2. [Mirror](Mirror/README.md) starts instead with equal average changes under two opposite displacements. The error bound is eight times the largest specified discrepancy on a bounded table, independent of resolution. Applying it to an integrated clock response recovers the same energy law under an additional scaling hypothesis.
3. [Electron](Electron/README.md) tests a failed shortcut. Ordinary kinetic energy with both rest conditions cannot be quadratic at the stated uncertainty scale on the published graph. A free slope still fits the sampled region. The comparison cannot validate a clock law.
4. [Device](Device/README.md) gives an explicit counterexample to equal prices for equal memories, with full charge conservation. The same two packets can reconstruct the comparison when a calibrated charge meter exists.
5. [Directions](Directions/README.md) explains why a bounded region in three dimensions requires ten directions for a particular family of translated tests. Nine can miss an interaction among all three coordinates. The earlier all-integer-lattice argument used unbounded translations and stronger global control.
6. [Forward](Forward/README.md) replaces the need to reverse a clock in a specified family of controllers. A physical clock with limited resources faces a duration bound. Nonlinear coherent implementation remains open.

## A separate question about helping a person

**If changing the reading never changes the offer, how much can the reading help through that decision?** The [IDA study](Choice/Ceiling.md) puts two limits on the answer. One uses success rates for two fixed options. The [other](Choice/README.md) measures how often two specific policies would differ. They compare different baselines. The examples are invented and the tests are software checks. No one was treated. This is a decision problem with human-defined goals, independent of the proposed physics.

[Public IDA lab](https://thantiklermcirony.github.io/bounded-observer/ida-lab.html) · [Research repository](https://github.com/thantiklermcirony/bounded-observer)
