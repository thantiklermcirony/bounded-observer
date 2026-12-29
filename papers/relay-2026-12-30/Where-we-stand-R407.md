# How much of the world fits into one consistent account?

**Daniel John Murray · Bounded Observer programme through R407 · 30 December 2026 · Local research overview**

[Seven-page paper](Draft-R407/Snapshots.pdf) · [Proposed experiment](Draft-R407/Design.md) · [Proofs and code](Draft-R407/README.md) · [Verification](R407-replay.txt) · [Previous overview](Where-we-stand-R406.md) · [Public edition through R362](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md)

## The destination

The aim is a single physical account in which people can understand what they are measuring, how they are able to measure it and where the limits of that knowledge come from. The reader and the instrument have to live inside the world the theory describes. That is a demanding condition. If keeping a result, building a clock or comparing two accounts would require resources that the proposed world cannot supply, its explanation is incomplete.

It is possible to impose that condition and still have very different worlds. The most useful results identify what would let an observer tell such worlds apart. We now have a precise example in which access to one more comparison changes the kind of explanation that is possible.

## The finding in ordinary language

Imagine a sealed instrument that accepts a qubit. You can restart it, vary its input and find out exactly what it does at a time you choose. You cannot open it or intervene midway. A possible explanation is that the qubit itself travels on while the instrument keeps ordinary written notes. Give it an unlimited notebook, let it remember the entire history and allow it to adapt its next action to those notes.

Pick any three times in the allowed window. There is a working explanation of exactly that kind. Try all triples, including ones between the originally chosen readings. The statement still holds. Now choose four particular instants together. **There is no single explanation of that kind for all four.** Each shorter explanation is correct on its own list. It is their extension to one common record that fails.

This does not require a contradiction between observers. Everyone can agree on all the measured probabilities. A fully quantum apparatus generates the whole set with one fixed law of motion. The mistaken step would be to assume that finding a classical explanation for every limited view guarantees a classical explanation for the collection.

The construction works at every finite order from three upward. For any chosen number of observation times we can design a device where that many are needed and every shorter list has a classical account in the stated window. The construction changes with the order. Observation times are sampled on fresh launches, with no interventions in between. The statement concerns the added memory, since even the classical simulator gets to retain the visible qubit.

## Where the limits come from

**A bound on the questions.** The later measurements ask for signs along different directions. Remove one direction and there is a single measurement that supplies all the remaining answers with the correct probabilities. Include the whole set and the classical account cannot reproduce their combined contrast. The first reading constrains how much of the original qubit could have survived in the visible system. [Hierarchy](Draft-R407/Hierarchy.md) gives both parts of the proof. [Contrast](Draft-R407/Contrast.md) gives the sharp bound for the selected score and an explicit classical process that reaches it.

**A bound on waiting.** The same device may look ordinary to every pair of measurements while a reader is limited to one interval, then fail a pair test later. A finite closed system under a fixed Hamiltonian eventually comes arbitrarily close to its initial operation. If all earlier observations can each be explained classically together with such a late return, they must themselves admit an increasingly good common explanation. In the limit every finite tuple is classical. [Recurrence](Draft-R407/Recurrence.md) proves this in any finite visible dimension, including a bound on the quality of the common explanation for imperfect returns. In our concrete example a return occurs at twice the stated observation duration.

**A bound on clock resources.** [Clock](Draft-R407/Clock.md) gives a finite implementation with actual clock levels inside the Hamiltonian. [Rotor](Draft-R407/Rotor.md) uses a continuous choice of measurement direction and two switches to lower the growth in dimension and energy width to logarithmic in the required order. [Costs](Draft-R407/Costs.md) derives matching growth for one specified switch requirement. The general minimum remains unknown. A continuous energy spectrum or an open device supplied by a reservoir can sustain a separation for all positive times. Bounds on energy, on the number of available levels, on duration and on resolution have different consequences.

## A test that can fail

The [experiment design](Draft-R407/Design.md) specifies four instants, one positive or negative score per launch and one threshold. Its clock uses a 20-level environment. The target times are 57, 58, 59 and 60 in units of one sixtieth of the observation window. The first reading measures how far the apparatus has driven a completely mixed input toward one preferred output. The other three measure how well different signs of the input can later be recovered.

| Quantity | Specified value |
| --- | --- |
| Highest positive-score probability for one classical tree | 11/12, about 91.667% |
| Predicted probability for this device | 92.3101% |
| Allowed absolute systematic error on that probability | 0.0005, or 0.05 percentage points |
| Decision for 80,000 independent identical launches | Reject at 73,600 or more positive scores |
| Upper bound on false rejection under the calibrated classical null | 0.20% |
| Upper bound on missing this specific calibrated alternative | 0.47% |

No launches have been performed. The limits are mathematical bounds conditional on correct randomization, calibration, isolation and independent trials. A laboratory would have to establish those conditions. A rejection could exclude every common classical account in the stated model for the four chosen channels. Demonstrating that **every shorter selection** is classical on real hardware is a separate question. Small errors in a real gate could matter. This is the next experimental problem to solve.

## How this relates to other science

[Beyer and colleagues](https://arxiv.org/pdf/2611.17268#page=5) have studied the three-time effect, including superconducting-qubit experiments. They describe the challenge of going higher. [Andrejic and Kunjwal](https://arxiv.org/pdf/2003.00785#page=20) give the measurement families underlying the discrete construction. [Yoshino and colleagues](https://arxiv.org/pdf/2609.38836#page=2) establish the planar perimeter criterion. Our proposed contribution is the explicit passage to an ordered simulation for all smaller lists, its violation at every finite order, and the role of physical clock resources and recurrence. [Context](Draft-R407/Context.md) separates earlier work and the arguments to referee. This comparison does not establish priority.

## One research programme

In [R405](Draft-R405/Return.pdf) the reader who saved an earlier partner could discover where an input went. [R406](Draft-R406/README.md) asks what must be supplied, which correlations run out and whether one can infer the gate by deliberately varying inputs. R407 takes away all intermediate control and lets the reader choose **when** to look. The three questions are linked by the same demand. State what the reader keeps, which changes are allowed, and what the rival explanation has to reproduce simultaneously.

| Branch | What is supported | What still has to be explained |
| --- | --- | --- |
| Observer and formal foundation | The [finite representation work](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal) gives precise results under explicit composition and representation hypotheses. R406 shows how the cost changes when we count the preparation of the apparatus. | What physical principles identify subsystems and select the allowed comparisons, time law and preparations? |
| Quantum records | R407 finds separations at every finite number of times, including a bound on when later returns change the answer. | Can finite data establish both the exclusion and the existence of shorter simulations on an independently characterized physical device? |
| Matter, forces and constants | There are [restrictions on motion](Draft-R388/Motion.md) and examples of [conserved charge](Draft-R404/Charge.md). | Actual particle content, masses, scales and interactions have not been selected. |
| Spacetime and gravity | [Local reconstruction](Draft-R390/Permanent.md), [transport obstructions](Draft-R404/Transport.md) and the shared-wave calculation separate different levels of geometric inference. | Why should different matter and clocks share a geometry, why this dimension and causal structure, and how does energy change the geometry? |
| Cosmology | Earlier work identifies limits on recovering global histories from finite records. | A dynamics and boundary or selection rule must support independent astronomical predictions. |
| Life and adaptation | [Repair](Draft-R398/Repair.md) and [preparation costs](Draft-R400/Main.md) identify cases where survival or repeated operation needs information. | Under which material conditions do systems maintaining their own records arise? A task needing memory cannot establish that life is inevitable. |
| Human experience | The accessible records and the observer's interventions can be included explicitly in a physical experiment. The [IDA research branch](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/branches/ida) separates measured signals and reports. | No mathematical account here establishes felt experience, a theory of emotional meaning or a therapeutic claim. |

## What a final explanation would have to do

There is a difference between choosing an interaction that displays an effect and deriving which interaction a world containing observers must have. Here the qubit, its state space, the preparation rule, continuous time, the Hamiltonian principle, the clock energies and the allowed measurements are explicit inputs. The measurement plane belongs to the qubit description. No conclusion about the curvature of physical space follows. The mathematical distinction between local consistency and global compatibility survives without declaring Euclidean measurements generally wrong.

The next larger step is to put the observer's physical reference, energy supply, clock and record into the same dynamics that describe the observed material, then identify which choices survive that requirement and which rival models fail a measurement. If several worlds survive, the final rule needs to say what a reader inside each could actually distinguish. The current work has not selected the physical laws of our universe. It also gives no basis for equating quantum memory with emotion or subjective awareness.

## Review status

[The guide](Draft-R407/README.md) links the manuscripts, seven numerical calculations and ten supporting Lean statements. [The replay record](R407-replay.txt) gives the actual scope. The full operator proofs are written mathematics and await independent review. The examples are synthetic. The programme is open. The [public project](https://github.com/thantiklermcirony/bounded-observer) and [profile](https://github.com/thantiklermcirony) have the edition through R362. Later work through this checkpoint is local. A larger number of studies cannot by itself locate the finish line of a theory of everything.
