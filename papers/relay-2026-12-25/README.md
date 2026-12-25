# From two marks to a common geometry

**Daniel John Murray · The Bounded Observer · R141–R155 · 25 December 2026 · Ongoing research**

[Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#relay) · [Proof directory](../../proofs/relay141.md) · [Previous collection](../signal-2026-12-25/README.md) · [Programme](../../README.md)

Two models of matter give **exactly the same list of energies at 18 settings**. At the nineteenth, one gives squared energies of 12 and 15. The other gives 9 and 18. The difference tells us whether the same rule for measuring momentum works for both kinds of particle in this example.

[Try the nineteenth setting](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R155/index.html) · [See the two models](Inside-R155/Finite.md) · [Check the arithmetic](Inside-R155/check.txt)

The result behind this example is conditional. In three dimensions, [R155](Inside-R155/README.md) gives a test using 19 settings per system. It assumes a particular finite matrix law for how energy depends on momentum, and exact access to every signed energy level, including repetitions. The example explains why dropping one setting from this design can matter. Other designs may use different counts. Whether an instrument sees every level is a [separate question](Inside-R155/Local.md).

There is a second route to the result. Give a fast particle three shares of momentum. Could it keep one share and spend the other two creating a particle and a hole in another system? If no energy surplus persists at high momentum in the specified directions, and the comparisons connect every system back to every other, the matrix model forces a common geometry. The individual masses and interactions remain open.

## A short route through the question

1. **Start with a clock.** In [R145](Inside-R145/README.md) two patterns travel along the same chain at different speeds. One clock can record both returns. Why should all signals agree on a speed?
2. **Put the clock to one side.** A pulse that starts later and finishes earlier took less time. [R150](Inside-R150/Machine.md) turns that observation into a comparison between moving laboratories.
3. **Let the mirror move.** In [R151](Inside-R151/README.md) a pulse changes the motion of the body used to measure it. Four reflections test a calibration rule. If the rule holds throughout an interval, it fixes the shape of the body's energy curve.
4. **Let the beams make matter.** [R154](Inside-R154/Six.md) gives a way to predict the missing threshold in a table of beam pairs. [R155](Inside-R155/README.md) asks when one geometry must describe the energies of all the participating systems.

## All fifteen studies

Each title opens the paper. Each numbered guide links to its interactive example, archive and saved checks. For offline use, extract a study's ZIP and open its `index.html` with the other files beside it.

### Who can read the answer?

| Guide | Paper | What changes the answer? |
|---|---|---|
| [R141](R141.md) | [Both marks are there. Is the answer?](Inside-R141/README.md) | Devices agree at every simultaneous reading. A delay between the two readings can erase the distinction in one device. |
| [R142](R142.md) | [What changes when the reader is inside the experiment?](Inside-R142/README.md) | A reversible comparison can leave the motion intact. Keeping the order of arrival as a record changes it in the model. |
| [R143](R143.md) | [The earliest possible return](Inside-R143/README.md) | A quantum receiver approaches a limit on how soon a distant change can be read. Weakening the first connection can help. |
| [R144](R144.md) | [Which echo came back?](Inside-R144/README.md) | Change what travels through the medium and the leading round-trip time can halve. |

### Must reliable signals travel at the same speed?

| Guide | Paper | What the comparison shows |
|---|---|---|
| [R145](R145.md) | [Can a clock inside the experiment read both returns?](Inside-R145/README.md) | One programmed clock records two different travel times in a connected spin chain. |
| [R146](R146.md) | [When does stability force a common signal cone?](Inside-R146/README.md) | If a connected set of possible transitions has no strict energy crossings, the signal speeds can be forced to agree. |
| [R147](R147.md) | [Can a wave carry a message even if it always decays?](Inside-R147/README.md) | Yes in this model. The sender changes the packet with distance and both ends need more room. Reliable delivery alone leaves the R146 premise open. |

### What can moving laboratories compare?

| Guide | Paper | How to challenge a reading |
|---|---|---|
| [R148](R148.md) | [Can two observers agree on every wave but disagree on one split?](Inside-R148/README.md) | Compare the energy shares in a split. In a four-line example, no choice of labels accounts for a seven-to-one ratio. |
| [R149](R149.md) | [Which recoil can hide a disagreement between observers?](Inside-R149/README.md) | Include the target's motion. A calibrated comparison of the same event cancels some transfers and constrains the rest. |
| [R150](R150.md) | [Can two moving laboratories share a third signal speed?](Inside-R150/README.md) | If the paths are straight and repeatable, the order of events can reveal a disagreement even without synchronized clocks. |

### How much information does a reflection require?

| Guide | Paper | Where the assumption enters |
|---|---|---|
| [R151](R151.md) | [What can four reflections tell us about matter?](Inside-R151/README.md) | The rule assigns one calibration factor to each end of a reflection. Even [perfect reflection](Inside-R151/Band.md) can occur when that rule fails. |
| [R152](R152.md) | [When does a finite record force a relativistic energy law?](Inside-R152/README.md) | A fixed finite message must suffice to score the momentum ratio exactly on average in both directions. [Repeated access](Inside-R152/Channels.md) can defeat this inference. |
| [R153](R153.md) | [Can a finite instrument prepare what it predicts?](Inside-R153/README.md) | Aiming a pulse and predicting a reading have different information costs. [Three shots](Inside-R153/Service.md) test a different rule using fractional reductions. |

### When do waves and matter share one geometry?

| Guide | Paper | What remains to test |
|---|---|---|
| [R154](R154.md) | [Can a threshold fix the geometry of waves and matter together?](Inside-R154/README.md) | At each threshold, increasing one beam's momentum and decreasing the other's by equal fractions must leave no surplus. [Stable matter can violate this premise](Inside-R154/Contact.md). A [second comparison](Inside-R154/Split.md) helps separate the individual particle laws. |
| [R155](R155.md) | [Can the ability to shed a pair select a common geometry?](Inside-R155/README.md) | One route rules out persistent energy surpluses at high momentum across a connected network. The [finite route](Inside-R155/Finite.md) needs complete spectra. An allowed transition can remain [invisible to particular probes](Inside-R155/Rate.md). |

## What has been checked?

The papers contain written derivations under explicit assumptions. The [proof directory](../../proofs/relay141.md) distinguishes the Lean statements from the wider arguments. For example, [R155's verification notes](Inside-R155/Checks.md) explain which identities Lean checks and where the written proof takes over. The results leave the masses, interactions and physical applicability of the assumptions open.

From an individual study directory, run `python -B verify.py --portable` for the offline inventory check. Follow its `Checks.md` for the numerical replay, compiler requirements and browser tests. The [R154 detector analysis](Inside-R154/Evidence.md) and [R155 astronomical comparison](Inside-R155/Sky.md) explain what existing observations can constrain and which further assumptions enter. The interactive examples illustrate the models.
