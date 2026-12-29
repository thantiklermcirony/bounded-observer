# How can part of the world discover what the rest is doing?

**Daniel John Murray · Bounded Observer · Programme overview through R386 · 29 December 2026**

[Explore the count experiment](Draft-R386/Counts.html) · [Five new studies](Draft-R386/README.md) · [New verification log](R386-replay.txt) · [Illustrated background](Draft-R383/Record.pdf) · [Previous overview](Where-we-stand-R385.md) · [Public edition](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md)

## The aim

We want one account of how the world works that also explains how parts of it come to know about it. To learn a law, an observer has to prepare an experiment, let something happen, keep a record and check it against other records. The instrument, the person reading it and the systems being studied all have to live under the same laws.

**This edition removes one substantial assumption for a particular measurement.** A detector made of finite parts can begin completely still. One local action can start it. The detector can organize its sensors, interact with a field and leave an answer back at the starting point. The mathematical construction uses fixed interactions throughout. We no longer have to put a running clock at every sensor to carry out that test.

The trade is important. We have supplied the layout, the physical channels, specially chosen strengths, an ordered environment and the ability to change and read one local register. Explaining how those resources become available in the first place is a deeper question.

## When a good prediction hides a bad description

Imagine two small instruments. Together four cells are on. In one experiment they are split one and three. In another they are split two and two. At the chosen later time the predicted averages are **4.47943 and 4.48120**. A scientist recording just the average might judge the distinction negligible. Yet the chance that the next reading falls outside four or five differs by **about 12 percentage points**.

[Change the time or switch to the square example](Draft-R386/Counts.html). For the squares, a suitable choice of transition strengths makes the averages agree for every time despite different distributions. The plots use finite quantum models of cells with prerequisites. No laboratory measurements are represented.

The [two-copy result](Draft-R386/Count.md) goes in the reverse direction too. Assume we know which events must precede others. Each event can be added or removed with a fixed strength independent of the rest of the configuration. If we require the initial change of the average to depend only on the combined count of two devices, the permitted strengths are unique up to one rate whenever a solution exists. For a rectangle this recovers the strengths used in our clock. A box with three independent directions fails this test already on eight starting records. This is a restriction on one way of keeping count. It says nothing against three-dimensional physical space.

That distinction matters to the programme. A requirement about what an observer can predict can select part of a dynamical law. But insisting that the count also predict all future probabilities for definite starting configurations would remove every prerequisite and leave identical independent flips. Asking too much of a compressed description discards the very physical structure one was trying to explain.

## What the detector can do

| Problem | Progress | Price still paid |
|---|---|---|
| [A hidden difference between clock ticks](Draft-R383/Reader.md) | A fixed attachment to one end of a chain can leave a readable answer that free inspections at the original ticks never reveal. | An initial excitation, calibrated phases and a finite read window. |
| [How much must be within reach?](Draft-R384/Scale.md) | We can bound how many sites a detector must touch to separate two prepared fields. The answer varies with how the field is oriented. | Prepared quantum states, known channels and a specified interaction budget. |
| [When does the answer reach one place?](Draft-R385/Local.md) | Sensor coordination, interaction and collection obey a joint time and access limit. | The original construction used synchronized clocks with large energy ranges. |
| [One trigger](Draft-R386/Corner.md) | A quantum front spreads from one corner, comes back and writes a local memory. All local dimensions and interaction norms have fixed upper bounds as size increases. | Two particular fields with no preferred initial orientation, engineered wiring and an ideal inspection. |
| [A stronger signal](Draft-R386/Fold.md) | A second device erases its temporary copies so that two alternatives can interfere at the corner. The written bounds give each ideal decision error below 0.3% after 160 independent trials. | A shorter inspection interval, calibrated contact strength and a fresh preparation for every trial. |
| [Random local timing](Draft-R386/Jumps.md) | A device with random delays covers the broader range of field orientations and sensor counts. A local flag can signal completion. | A continuing environment that records progress without revealing which quantum branch carried it. |

The two closed devices assume an even periodic cube of side at least 256. With a cap of one plane's worth of sensors, their required time grows in proportion to side length, matching the earlier lower bound in order. The signal distinguishes prepared alternatives. It cannot be used to send an arbitrarily fast message across the cube. The read window is finite. In a finite closed system, recurrence eventually brings the output arbitrarily close to its initial state.

## Does seeing the right result mean we have made the right world?

[Preparation cost](Draft-R386/Preparing.md) distinguishes two goals. Making either specified field accurately from independent parts takes time proportional to the side length under the stated local dynamics and generous storage assumptions. Reproducing the outcomes of the permitted weak tests can be different.

For the slower field, a mixture prepared in smaller independent blocks can eventually imitate every allowed one-trial weak reading to any fixed positive tolerance. It preserves total sign but loses the ground-state guarantee. The bound converges slowly. A stronger measurement or enough trials could expose the difference. For the faster field even two reported signs in one scheduled test preserve evidence of the long preparation if the outcome probabilities are required to agree within a tight fixed tolerance.

This is a reason to test the proposed physics against different kinds of records, including their joint probabilities. Merely fitting a familiar average is weak evidence for a unique underlying mechanism.

## Where the whole programme stands

The [founding law](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/THE_ONE_LAW.md) starts with comparisons of possible journeys, their composition and reversal, and positivity across copies. Under its stated assumptions the formal work relates the comparison data to finite matrix realizations. This gives mathematical structure to the words “go out, come back and compare”. A common matrix description leaves many physical rules of change available.

| Part of the world | Strongest relevant foothold | Missing step |
|---|---|---|
| Quantum structure | The [representation theorem](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal/README.md) characterizes finite matrix realizations of return data under explicit assumptions. The [interference bound](Draft-R380/Frame.lean) makes that structure testable with given controls. | Identify the available states, actual physical evolution and interactions. The [two-copy criterion](Draft-R386/Count.md) fixes weights given the events and their rules. Those inputs remain unexplained. |
| Observers, instruments and shared facts | [Calibration](Where-we-stand-R368.md), [the measured boundary](Where-we-stand-R370.md) and [records that force an explanation](Where-we-stand-R375.md) distinguish what a bounded observer can recover from what remains hidden. | Explain how the graph, orientation standards and initialized instruments of the [one-trigger devices](Draft-R386/README.md) arise physically. |
| Time, information and thermodynamics | [Event clocks](Where-we-stand-R376.md), [prediction](Where-we-stand-R377.md) and R378 quantify the benefit of memory and the cost of reliable reuse. | Derive preparation, operation, correction and restoration in a common dynamics. The [R380 reader](Draft-R380/Reader.md) counts its initialized memory. Derive its physical supply and cost. |
| Space, gravity and horizons | [Distance](Where-we-stand-R365.md) and [clocks responding to a source](Where-we-stand-R371.md) locate missing physical information. The [R382 bound](Draft-R382/Onset.md) and [R383 fast model](Draft-R383/Waves.md) separate mechanisms with similar spatial patterns. | Supply the finite origin of a shared causal geometry and its response to matter. The continuum cone argument and the balance premise in the gravity work remain conditional. |
| Matter, interactions and constants | [Matter as a reference](Where-we-stand-R373.md) and [shared particle experiments](Where-we-stand-R374.md) show why comparing across systems can reveal dynamics hidden within each. | Select the actual particle spectrum, interactions and parameter values by the same law. |
| Cosmology | The [programme map](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md) records conditional geometric results and counterexamples. | Reconstruct a quantitative cosmic history, account for the initial conditions required by the observer models and check predictions against independent measurements. |
| Life and adaptation | [Adaptive records](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/branches/adaptation) give examples in which history changes response. | Demonstrate when the content of a record is necessary for the carrier's persistence at matched resources, then explain its origin. |
| Experience, language and other people | A person can retain a compressed account of past events, model alternatives and exchange evidence. [IDA](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/branches/ida) distinguishes reports from physiological signals. | Explain the origin of a self-model, emotion and subjective experience. Quantum fidelity makes no claim about consciousness. |

## What was checked

The [R386 verification log](R386-replay.txt) covers 16 selected Lean statements in three modules and five calculation logs. The [study guide](Draft-R386/README.md) gives the exact scope and replay commands. The calculations include 407 small labelled orders, exact rate comparisons, small quantum evolutions, wiring and erasure checks, noisy timing histories and large-size inequalities. The full Hamiltonian designs and the arguments about preparation, locality and signals are written mathematics for review. No large spin field was simulated. No empirical confirmation or external referee endorsement is claimed.

The [public register](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/claims.md) and [reading order](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/reading-order.md) describe the earlier public checkpoint. The programme keeps negative results. For example, in the earlier [circuit comparison](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/return-2026-12-24/R101/Map/README.md), reconstruction recovered all 520 contacts while the proposed zero reverse covariance failed in every layout.

## The next dependency

We still hand the apparatus a network of neighbours, a prepared medium and a common notion of which local interactions are available. The central question is whether the records exchanged by several kinds of instruments require the same causal geometry and dynamics. The next test should allow competing ways to wire the world that agree on clock averages, then use their full return probabilities, timing and cross-correlations to force agreement or exhibit a counterexample. A check on the apparatus itself is whether one finite closed construction can cover the broader sensor range now requiring a reservoir.

Extract the complete archive before following the local links. R363 through R386 are local drafts. The linked GitHub project and profile are through R362.
