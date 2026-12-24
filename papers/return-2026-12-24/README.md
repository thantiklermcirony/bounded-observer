# Can a record select a law of motion?

**Daniel John Murray · 24 December 2026 · R78–R101 · Ongoing research**

[Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#return) · [R101 research map](R101/README.md) · [Lean proof directory](../../proofs/return.md) · [Reproduce the results](CHECKS.md) · [Previous studies](../measure-2026-12-24/README.md)

Three model universes give the same answer if you count only finished runs. The reader wins a prediction game in **71.36%** of those runs. Count every launch and the highest completion probability is nearly 475 times the lowest.

The reader carries a quantum signal, stores a clue and makes a choice. Its clock advances through seven transitions. Its energy also enters the equation for the expansion of the model universe. Start each run at maximum density. Look again when the density falls to about **0.7442%** of that maximum.

| Model parameter $q$ | Reader at the final step | Correct among those at the final step | At the final step and correct, among all launches |
|---|---:|---:|---:|
| 0 | 100.00% | 71.36% | 71.36% |
| $-1/3$ | 10.54% | 71.36% | 7.52% |
| $+1/3$ | 0.21% | 71.36% | 0.15% |

These are [calculated probabilities](R101/Engine/results.txt) for three [homogeneous cosmological models](R101/Engine/README.md) with the same peak density and low-density calibration. The parameter $q$ changes the expansion curve between the two limits. The calculation assumes a prepared reader and a final measurement at the chosen density. It leaves open how a physical apparatus could trigger that reading and store it permanently. [R77](../measure-2026-12-24/R77/Refinement/README.md) shows the same risk of losing evidence by counting only completions in a smaller clock model.

**Can the model choose among those curves?** The [first constraint](R101/Port/README.md) permits just one independent amplitude across each division of the ordered volume labels. All three curves pass that test for the density operator. Apply the same restriction at two consecutive divisions to the [full gravitational term](R101/Choice/README.md) with a specified symmetric transport law and only $q=0$ survives. A different order of the quantum operations changes the conclusion. This makes the choice of ordering an explicit physical question.

## Three ways into the work

- **What does keeping one bit require of a wave?** Send a marked signal along two paths. Recombine the waves, record which exit fired and give a reader that label and the remaining signal. Require perfect recovery of the same bit after every allowed earlier journey, with the controls known. For homogeneous, continuous-time unitary waves with finite propagation, at least two active directions and irreducible internal dynamics, the [interference argument](R101/Cone/README.md) forces Dirac propagation up to a common drift. The mass scale remains free. A discrete-time counterexample shows why the time assumption matters.
- **What can a reader afford to keep?** In [R100](R100/README.md), delaying a measurement can beat a reader with unlimited classical notes. The advantage depends on what happens to the phase reference. The [exact return proof](R100/Reuse/README.md) and [approximate return bounds](R101/Return/README.md) give the cost of demanding the reference back for the next experiment.
- **What can measurements recover without a diagram?** A [reanalysis of Google Quantum AI’s Sycamore archive](R101/Map/README.md) hides field names and shuffles 421 columns consistently across shots. Knowing the circuit family, the algorithm recovers all **40 parity contacts on each of 13 layouts**. A timing rule using all earlier comparisons makes four errors in 2,400 assignments on the final six layouts. The revised local rule makes none there. All 40 contacts in a layout share one orientation decision, and all 13 layouts use the same apparatus. Many spatial arrangements could realize the recovered order.

These are separate questions. The wave result is a conditional mathematical argument. The clock calculation compares proposed dynamics. The archive tests reconstruction against published circuits. The data leave the choice of a universal law open.

## Reading order

The 24 studies below follow the order in which the questions arose. The [verification guide](CHECKS.md) distinguishes written arguments, formal proofs and numerical checks. The [R101 archive](../Bounded-Observer-R101.zip) preserves the numbered studies. Two additional notes follow their related groups below. The [catalogue](order.json) supplies the titles and summaries for the interactive collection.

From the repository root, check the delivery against its manifests and the archive with Python 3.10 or later. This verifies file integrity. The individual study guides describe how to rerun the calculations and proofs.

~~~shell
python papers/return-2026-12-24/verify.py --portable
~~~

### What a reader can keep

| Study | Question or result | Explore |
|---|---|---|
| [R78 · When can an observer keep the answer and still change the question?](R78/README.md) | With the specified filters, the largest equal response on two tests is 0.707107 with a coherent flag and 0.480169 with recorded paths, even after adaptive steps. | [Demo](https://thantiklermcirony.github.io/bounded-observer/records/R78/Demo/index.html) · [Path record](https://thantiklermcirony.github.io/bounded-observer/records/R78/Wall/Demo/index.html) · [Checks](R78/Checks.md) |
| [R79 · What must the next observer inherit?](R79/README.md) | In the balanced two-level model, changing the first input shifts the second sign probability by 7.65 percentage points. Replacing the shared reference with its average state erases that shift. | [Demo](https://thantiklermcirony.github.io/bounded-observer/records/R79/Demo/index.html) · [Checks](R79/Checks.md) |
| [R80 · Can a measuring device check itself from the inside?](R80/README.md) | A model with three excitations includes the source, both meters, notebooks and clock. Reversing its closed dynamics erases the verdict. One directed storage transition can preserve it in an open model. | [Demo](https://thantiklermcirony.github.io/bounded-observer/records/R80/Demo/index.html) · [Checks](R80/Checks.md) |
| [R81 · What does it cost an observer to be surprised?](R81/README.md) | In the calibrated model, hiding three preparation signs cuts the chance of 14 successful writes and resets from certainty to less than one in three million at the same input energy. | [Demo](https://thantiklermcirony.github.io/bounded-observer/records/R81/Demo/index.html) · [Checks](R81/Checks.md) |
| [R82 · How much of a collision law can one bit reveal?](R82/README.md) | Two collision rules match the pairwise exchange rates. After three collisions they predict 25.00% and 44.17% for finding the outer pair in a singlet. | [Demo](https://thantiklermcirony.github.io/bounded-observer/records/R82/Demo/index.html) · [Checks](R82/Checks.md) |
| [R83 · Can the interaction make its own records?](R83/README.md) | In the four-spin model, one encounter per crossing cannot make two perfect records on the original pairs. Repeated controlled encounters can copy the binary label to a singlet blank. | [Demo](https://thantiklermcirony.github.io/bounded-observer/records/R83/Demo/index.html) · [Checks](R83/Checks.md) |

**After R78.** [How much can a second observer recover?](After-R78/README.md) At the strongest symmetric setting, the best path guess using a second memory succeeds about 92.4198% of the time. A four-path device attains the bound. The path and interference tests run on separate trials.

### How a clock changes a measurement

| Study | Question or result | Explore |
|---|---|---|
| [R84 · A record without a pulse schedule](R84/README.md) | Three exchange links left on together copy a singlet or triplet label at a calculable instant. Waiting too long lets the same dynamics undo the copy. | [Demo](https://thantiklermcirony.github.io/bounded-observer/records/R84/Demo/index.html) · [Checks](R84/Checks.md) |
| [R85 · The time hidden by an exchange measurement](R85/README.md) | Two passive contacts can approximate the chosen exchange curve arbitrarily closely. As the error tends to zero, the required phase slopes grow without bound. | [Demo](https://thantiklermcirony.github.io/bounded-observer/records/R85/Demo/index.html) · [Checks](R85/Checks.md) |
| [R86 · Who checks the clock?](R86/README.md) | One early-arrival test gives at most 50% for the specified passive alternatives and above 52% for a relativistic singlet model. The reference path needs calibration. | [Demo](https://thantiklermcirony.github.io/bounded-observer/records/R86/Demo/index.html) · [Checks](R86/Checks.md) |
| [R87 · The observer in the theorem](R87/README.md) | Five remembered signs give 32 states, yet two readings of the same dynamics have linear ranks 5 and 16. A memory requirement alone cannot identify physical dimension. | [Demo](https://thantiklermcirony.github.io/bounded-observer/records/R87/Demo/index.html) · [Checks](R87/Checks.md) |
| [R88 · How far can a map take you back?](R88/README.md) | With both starting bits possible and nowhere else to store history, a reversible device obeying flip and clear commands for h steps needs exactly the Fibonacci number F(h + 3) of states. | [Demo](https://thantiklermcirony.github.io/bounded-observer/records/R88/Demo/index.html) · [Checks](R88/Checks.md) |

### Detecting the loss of a record

| Study | Question or result | Explore |
|---|---|---|
| [R89 · What can a photograph of a clock leave out?](R89/README.md) | For two specified clock preparations at tolerance 0.001, the best guaranteed acceptance rises from 17.29% after counting to 32.50% with coherent access. | [Demo](https://thantiklermcirony.github.io/bounded-observer/records/R89/Demo/index.html) · [Checks](R89/Checks.md) |
| [R90 · Can an observer tell that a record has been lost?](R90/README.md) | In a 17-level clock model, nine exact probabilities certify quantum recovery under the stated detector assumptions. Eight including launch can miss complete loss of a phase distinction. | [Demo](https://thantiklermcirony.github.io/bounded-observer/records/R90/Demo/index.html) · [Checks](R90/Checks.md) |
| [R91 · What can a clock learn about its own limits?](R91/README.md) | Four delays attain the best sensitivity to a memory fault in the specified test family. Three never suffice for the fastest perfect path clock with at least four positions. | [Demo](https://thantiklermcirony.github.io/bounded-observer/records/R91/Demo/index.html) · [Checks](R91/Checks.md) |
| [R92 · Can a clock that expands with the universe detect expansion?](R92/README.md) | When light and the receiving clock stretch together, wave counts can hide expansion. In one model four echoes reveal it. In another, the signal strength carries the clue. | [Demo](https://thantiklermcirony.github.io/bounded-observer/records/R92/Demo/index.html) · [Checks](R92/Checks.md) |

### What clocks leave in matter and light

| Study | Question or result | Explore |
|---|---|---|
| [R93 · When matter can keep time](R93/README.md) | The pressureless fluid studied here can carry local clocks. Requiring causal, stable propagation down to low density rules out using the clock itself to send linear waves. | [Demo](https://thantiklermcirony.github.io/bounded-observer/records/R93/Demo/index.html) · [Read backwards](https://thantiklermcirony.github.io/bounded-observer/records/R93/Demo/backwards.html) · [Checks](R93/Checks.md) |
| [R94 · What the spectrum forgets](R94/README.md) | Two ways to pair six photons give identical energy histograms, recoil lists and homogeneous expansion histories in the model. Information about which photons arrived together separates them. | [Demo](https://thantiklermcirony.github.io/bounded-observer/records/R94/Demo/index.html) · [Coincidences](https://thantiklermcirony.github.io/bounded-observer/records/R94/Camera/index.html) · [Checks](R94/Checks.md) |
| [R95 · How much of a clock survives in the sky?](R95/README.md) | In an idealized gravity model, seven calibrated directions can reveal a decay’s fractional energy loss even when both photons escape. The example signal is far below practical reach. | [Demo](https://thantiklermcirony.github.io/bounded-observer/records/R95/Demo/index.html) · [R57–R94 archive](https://thantiklermcirony.github.io/bounded-observer/records/R95/History/index.html) · [Checks](R95/Checks.md) |
| [R96 · What can two observers learn together?](R96/README.md) | Neither station’s string of fair bits identifies the source alone. In a calibrated classical model, comparing 12,000 independent windows brings each source’s error bound below 1%. | [Demo](https://thantiklermcirony.github.io/bounded-observer/records/R96/Demo/index.html) · [Checks](R96/Checks.md) |

**After R93.** [What pressure must a measurement leave behind?](Pressure.md) This working note tracks the two photons and the recoiling daughter in a dilute gas of independent decays. Its positive pressure result depends on that particle model and averaging procedure.

### Can a record select a law of motion?

| Study | Question or result | Explore |
|---|---|---|
| [R97 · Which record carries the law?](R97/README.md) | Two devices agree on the selected energies, occupation curves and five internal readings. Asking which bank recorded the change gives 24/152 versus 21/152. | [Demo](https://thantiklermcirony.github.io/bounded-observer/records/R97/Demo/index.html) · [Checks](R97/Checks.md) |
| [R98 · What must an observer remember?](R98/README.md) | At 500 ns in Rudinger and colleagues’ data, the root mean square error across 72 probabilities is at least 6.361 percentage points for the qubit-only model under the stated sampling assumptions. | [Demo](https://thantiklermcirony.github.io/bounded-observer/records/R98/Demo/index.html) · [Measured counts](https://thantiklermcirony.github.io/bounded-observer/records/R98/Observed/index.html) · [Checks](R98/Checks.md) |
| [R99 · What an observer can learn from a record](R99/README.md) | A rare intermediate outcome in the Rudinger archive exposes a discrepancy at long delays. Final zero rates average 41.40% in the selected branch and 50.30% for idle controls. | [Demo](https://thantiklermcirony.github.io/bounded-observer/records/R99/Explore/index.html) · [Checks](R99/Checks.md) |
| [R100 · What does a record keep?](R100/README.md) | In the three-meter game, measuring immediately permits 71.2% success. Waiting with a consumable three-level reference achieves 71.36%. Under additive charge, returning a finite reference exactly after each outcome limits success to 68%. | [Demo](https://thantiklermcirony.github.io/bounded-observer/records/R100/Explore/index.html) · [Checks](R100/Checks.md) |
| [R101 · Can a record select a law of motion?](R101/README.md) | Perfect recovery of one bit in every specified interference test forces Dirac propagation for a class of continuum waves. A separate archive study reconstructs 520 parity contacts on 13 Sycamore layouts. | [Demo](https://thantiklermcirony.github.io/bounded-observer/records/R101/Explore/index.html) · [Checks](CHECKS.md) |
