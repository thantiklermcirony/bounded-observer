# What can observers learn from agreeing with one another?

**Daniel John Murray · Bounded Observer programme through R401 · 30 December 2026 · Local research review**

[Try the comparison](Draft-R401/index.html) · [Finite experiment](Draft-R401/Return.md) · [Proof guide](Draft-R401/README.md) · [Replay](R401-replay.txt) · [Previous review](Where-we-stand-R400.md) · [Public programme through R362](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md)

## The central question

We are trying to describe a world that contains the people and instruments building its description. How much can be recovered by demanding that observers in that world can obtain, retain, compare and correct records using the same physics as everything else?

Imagine two observers record the same event. Every check on the hour finds agreement. At the next check both recorders have returned to blank, exactly as expected. Is there any way to learn whether the two were just synchronized before the experiment or interacted through something neither could see?

**Sometimes there is. Visit between the agreed times. Also check the return to blank.** In one precisely specified model these two frequencies of outcomes together rule out an entire class of explanations, even ones with arbitrarily many unknown frequencies. But give the detector an extra state that it labels the same way and the inference can fail. The physical meaning of an answer depends on the distinctions a reader can make.

That is the result I would put at the front of this research edition. It shows how the boundedness of a detector changes what can be logically inferred from otherwise excellent agreement. It also identifies a way of measuring the difference. The calculation assumes ordinary finite quantum dynamics. A world described by those dynamics already has this property.

## One test, three explanations

Take a message with two possible letters. A readout has a blank and one state for each correct answer. In the comparison model a common cause may pick both local motions at launch. It can correlate them as strongly as it likes. Each then runs independently under a fixed Hamiltonian. The visit is chosen independently of this preparation.

| Model | Successful joint read at the agreed tick | Both correct at a uniform time | Both return to blank |
|---|---:|---:|---:|
| Two synchronized independent swaps | 100% | 37.5% | 100% |
| Two readers coupled to a shared, fully mixed two-state intermediary, setting 9 | 100% | 47.625% | 100% |
| Independent devices with two accepted states per answer | No tick condition imposed | 56.79% | 100% |

The last row deliberately changes the readout. It is a counterexample to the broader inference. For the first two rows the window runs from launch to twice the first tick. The [finite bound](Draft-R401/Return.md) applies to any window starting at launch and needs no successful tick. Near-perfect return allows some margin above the independent 37.5% ceiling. A return rate above 98.476% would still distinguish a true mean of 47.625% under the specified conditions. These are population probabilities. Measured counts need a statistical allowance.

One proposed test uses 4,000 independent preparations for the random visit and another 4,000 for the return check. The same letter distribution, devices and preparation procedure must be used throughout. At least 1,850 joint successes in the first group and no more than 12 missed returns in the second would reject the specified independent model with probability of false rejection under 0.6%. Both counts matter. [The calculation](Draft-R401/return_test.txt) gives about a 96% probability of rejection for the ideal shared device, falling to about 4% if its return probability falls to 99.5% at the same success mean. This sensitivity is a reason to measure the return carefully. No trials have been run.

Rejecting this model would still leave other possible causes of agreement. A changing common drive, direct communication, a detector that silently combines distinguishable states or a different initial preparation could all matter. The test alone cannot establish a uniquely quantum cause or select the whole framework.

## What changed in the mathematics

### What a record costs when nobody supplies the time

The last study asked how a receiver can interpret a message. It showed that [order present before a letter is even chosen](Draft-R400/Main.md) can decide whether a later measurement is informative. This time the observer starts with a recognizable blank. We ask how often a record will actually be there if somebody looks once without knowing when the device is ready.

For a binary letter whose original must remain readable, the exact minimum initial order in bits at mean success $p$ is
$$
 \log_2\frac{1+p}{1-p}.
$$
If the original may be consumed, this becomes $-\log_2(1-p)$. Both are infima over finite devices. These quantities compare the recorder's initial entropy with that of a fully random state on the same space. Energy needed to supply the preparation is a separate question. [The proof](Draft-R401/Main.md) also gives the optimum for larger alphabets. Sometimes a machine which has a well-chosen chance of doing nothing at all beats every preparation uniform over its occupied states at the same entropy.

A recorder that must always answer faces a different task. With one bit of initial order in a uniform occupied subspace, a conserved fair binary source and a fixed projective read, [three correct answers in four](Draft-R401/Answers.md) is the sharp mean ceiling for unannounced visits. The same device can be right every time on a schedule. Agreement about a selected time can hide an important cost.

### Several readers and one hidden intermediary

[Separate readers](Draft-R401/Copies.md) must have local access to the answer. The available space for joint agreement is restricted by products of the local dimensions. Correlated preparations can help. A bound on entropy alone still misses how the interactions are arranged.

Consider the least initial order that guarantees a sequence of perfect scheduled visits. If every interaction leaves at least one reader untouched, the best uniform-time performance takes a strict penalty at every finite energy width. In the two-reader example with one perfect scheduled visit, the smallest possible loss from one half is proportional in order to the inverse of energy width times time to the tick, at large width. [The proof and the construction](Draft-R401/Mediator.md) give different leading constants and the same power. The construction needs no initially clean state in its intermediary. It uses a larger energy range. This is a concrete exchange between resources that might otherwise be grouped under the word memory.

### Who supplies the clock, the noise and the route?

Three further calculations answer narrower questions. They do not share all the assumptions of the test above.

1. **The clock.** Give the reader a fixed message tape. The [prefix calculation](Draft-R401/Prefix.md) charges each successive record for how much it says and how far the reader has progressed. At the minimum preparation cost above chance, even a noisy reader carries a perfectly advancing sequence of distinguishable stages at the proposed inspection times. For three payload bits and two readers, 90% joint reliability costs about 8.45 initial bits if they can share preparation and 8.82 if they must start independently. The whole tape was given. In a finite preloaded model the future cannot be exactly hidden from every test over an open time interval and then revealed by the same free evolution.
2. **The noise.** A moving reference can look as if a fresh coin were being tossed at every step. A [finite closed register](Draft-R401/Drift.md) of three fully mixed qubits can imitate a fair sign with independent quarter-probability flips for six calls, even under adaptive tests. For the exhibited realization, asking about the first and seventh signs then yields a change in mean product from $1/64$ to $-47/64$. This test is optimal against that device. Another realization could conceal the difference longer.
3. **The route.** On a [specified line of exchange-coupled qubits](Draft-R401/Mirror.md), a local parity record can sometimes identify the chain length and every coupling up to the stated conventions. For one seven-site example 51 exact local means suffice. Real measurements have errors. A weakly coupled extra site can leave the local data almost unchanged while moving the true end beyond effective reach. An observer who never checks the boundary assumption can be very confident about the wrong destination.

## How this fits the larger aim

The project begins with distinctions available to observers inside a world. It asks which descriptions remain coherent when observations are composed, revisited or compared. It has obtained conditional representation theorems, resource bounds, reconstruction results and counterexamples. The finite return calculations begin at a different point from the physical applications. Those applications already use parts of quantum theory, specified preparations and a time variable. A successful conditional derivation cannot by itself turn those inputs into consequences of bounded observation.

The recurring issue is **what an observer may legitimately treat as given**. A ruler, a common mark of time, a fixed calibration, an unlimited source of clean states, an invisible boundary and an exact readout can each decide the answer. Eliminating a gratuitous geometric assumption in one argument is useful. It does not show that Euclidean geometry is a mistake wherever it is used. Here the new bounds require no background spatial coordinates. They still use Hilbert space, a notion of distinct subsystems and an external rule for choosing the first visit.

## Where the whole programme stands

| Question | Ground gained | Decisive missing step |
|---|---|---|
| Why quantum descriptions? | The [finite representation work](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal/README.md) characterizes return data under stated composition, positivity and finiteness conditions. [Rigidity](Draft-R391/Rigidity.md) and [Infer](Draft-R393/Infer.md) ask how separate quantum parts become identifiable. | The [R397 representation](Draft-R397/Order.md) can fail for an actual writable sign. Determine what picks out the physically available questions. |
| Why a common time and motion? | [Time](Draft-R389/Time.md) gives a coordinate under replay conditions. [Network](Draft-R392/Network.md) derives a candidate interaction under a minimum-cost condition. [R398](Draft-R398/Price.md) derives an optimal internal clock from a persistent change under a specified cost. | [R399](Draft-R399/Common.md) calibrates relative rates in special families. Derive the shared flow of time itself. Show which dynamics remain distinguishable after the cost of doing so is included. |
| Why geometry and gravity? | [R390](Draft-R390/Permanent.md) infers distances in certain networks. [The earlier public review](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md) distinguishes conditional cones and gravitational balance. [R398](Draft-R398/Copies.md) relates reach to energy range and independent access. | [R399](Draft-R399/Local.md) excludes one identification with bit coordinates. Derive a common causal geometry, its dimensionality and its response to matter without assuming the desired stage or balance. |
| Which matter and constants? | [Shared measurements](Where-we-stand-R374.md) and [the classification of motion](Draft-R388/Motion.md) put restrictions on compatible descriptions. | Select the particle content, interactions and measured parameters. Extracting two-level systems from binary records does not identify an electron or determine its mass. |
| Why this cosmic history? | The programme separates possible evolution from the conditions under which observers could reconstruct it. | Supply cosmological initial conditions or a justified selection rule, evolve them and compare quantitative consequences with independent data. |
| Why life and memory? | [One record of the past](Draft-R392/History.md) can supply a shared calibration under restrictions. [Adaptation](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/branches/adaptation) studies responses that depend on history. | [R398](Draft-R398/Repair.md) gives a case of indispensable recovery information. [R400](Draft-R400/Main.md) shows the role of order before a new event. Explain how such systems form and sustain themselves with actual resource flows. |
| Why experience and emotional meaning? | The work identifies limits to storing and exchanging distinctions. [IDA](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/branches/ida) distinguishes signals from subjective reports. | Explain how a physical self-model arises and what, if anything, connects these limits to felt experience. Memory capacity alone gives no such implication. |

## The next problem worth solving

The finite comparison assumes the experimenter can certify how many physical states count as a single answer. That assumption is particularly hard for an observer inside the experiment. The example with two accepted states shows exactly where the inference breaks. A useful next theorem would **replace the assumed detector rank with a check the same observers can make**.

Give each observer only a limited record of its own past, a finite number of independently prepared tests and the ability to act on specified local controls. Count all ancillary states and the common timing reference. Ask for a lower bound on the interaction required by their joint observations even if the local answer labels conceal an unknown number of internal states. If the observations can always be reproduced by larger independent devices in that class, prove that obstruction and give the smallest additional intervention that changes the conclusion. It may be more informative to randomize a choice *after* preparation and check directional influence than to seek still more precise agreement on the original schedule.

This problem goes to the central aim because observations that two people call the same fact need a physical account of what they can and cannot resolve. It has a clear failure case, a calculable target and a way to connect timing, hidden memory and causal influence. A successful result would still leave the deeper selection problem. The goal is to derive why nature provides particular systems and dynamics, and to understand what place a living, feeling observer can have within them.

## Verification and publication

The [R401 guide](Draft-R401/README.md) locates the eight written notes, code, logs and Lean files. The [replay](R401-replay.txt) covers 16 supporting statements across four Lean files and seven calculations. Lean checks the selected finite inequalities. The spectral and operator reductions, mechanism comparisons and general physical interpretation remain written arguments. Numerical examples are synthetic. There is no new independent referee verdict or experimental observation.

The [public project](https://github.com/thantiklermcirony/bounded-observer), [programme overview](https://github.com/thantiklermcirony/bounded-observer/blob/main/docs/programme-overview.md) and [profile](https://github.com/thantiklermcirony) are through R362. R363–R401 are local research drafts. A run number is an index, with no implied percentage of completion. The present advance is a sharper test of what agreement can establish and a precise counterexample to overinterpreting that test. The goal of one empirically adequate physical theory remains open.
