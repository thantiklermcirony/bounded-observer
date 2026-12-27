# Which measurements can an observer leave out?

**Daniel John Murray · Bounded Observer · R252 · 27 December 2026 UTC · Research draft**

[Try the experiment](index.html) · [Reproduce the results](Checks.md) · [Inventory](SHA256SUMS.txt)

Two systems can look identical at rest and still run at different speeds. [R251](https://github.com/thantiklermcirony/bounded-observer/tree/e7bde25d3a1c12d7f879b53a19da8494da3028f5/papers/relay-2026-12-27/Inside-R251) gave a family of examples. Here we give the observer one more ability. Couple a reference state to the same entrance on every trial and compare the new ground states. The observer can change the strength without knowing its value.

The surprise is that the comparisons tell the observer both **what the visible energy ratios are** and **whether they have enough information to answer**. With ten settings, nine pair comparisons can supply all 45. In a symmetric three-setting example one comparison does the work of three. The other readings are forced because all the states must fit together in one quantum system.

## How to read this study

| Question | Result | Read |
| --- | --- | --- |
| Which energies are identifiable? | One independent setting per distinct visible energy suffices. Appending the entrance to the measured span tests when to stop. A positive extension gives exact rivals whenever the test fails. | [The instrument and proof](Scale.md) |
| Which pairs need comparing? | A spanning tree suffices. For generic settings when the number of visible energies equals the number of settings, every disconnected graph has a rival with an extra energy. Positivity can beat this cost on special data. | [Sharp bound and exception](Tree.md) |
| What if we can use only one setting? | A third outcome measures spectral spread. Its rate bounds the weight outside a relative band. With two known equal weights, just the source and port probabilities determine the energy ratio. | [Single setting and a count example](One.md) |

## What has been checked

The general theorems are arguments on paper with selected identities and bounds checked in [17 Lean statements](Record.lean). The [numerical reconstruction](learn.txt) recovers the visible spectra in 128 simulated systems using a single reference for all pair comparisons. [Rational examples](cuts.txt) test 57 cuts, verify an indistinguishable pair before the joint measurement and resolve the three-setting exception. [Additional tests](rivals.txt) retain incomplete data and weak signals.

The procedure assumes a positive finite target, a fixed coupling direction, a source at zero, repeatable pure ground states and exact probabilities. An excitation is visible only if the entrance has nonzero projection on it. Unknown global units, inaccessible states and degeneracies remain. Near-coincident settings and weak transitions can make reconstruction unreliable at finite precision. The illustrated count bound covers one statistic under ideal independent sampling.

This is a conditional result in quantum mechanics. No physical clock has been constructed here. An identification of energy ratios cannot explain why the world has one dynamics or a common speed. A direct next question is whether measurements on ordinary local systems allow the same inference without the specially constructed source.
