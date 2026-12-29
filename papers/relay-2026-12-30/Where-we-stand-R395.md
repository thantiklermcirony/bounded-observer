# How much of a world can one of its inhabitants establish?

**Daniel John Murray · Bounded Observer · Whole-programme review through R395 · 29 December 2026**

[Memory alone](Draft-R395/Memory.md) · [Exact deadline curve](Draft-R394/Pairs.md) · [What the apparatus contains](Draft-R394/Machine.md) · [All seven studies](Draft-R394/README.md) · [New reproduction report](R395-replay.txt) · [Previous review](Where-we-stand-R394.md)

## What the project is trying to explain

Take a person trying to understand a world of which they are a small part. They have to keep a memory of their past, build a picture of what lies beyond their reach, compare it with other people's records and discover where that picture fails. Their eyes, clocks, notebooks and brains must all work under the laws they hope to discover. A theory of everything in this programme would explain how those facts fit together, from microscopic interactions to a universe that contains people asking these questions.

The opening move is to count what can be compared after a sequence of actions. Imagine two routes away from an initial state, and a way to bring their results back together. Which differences can still affect a later record? Which descriptions give exactly the same answer to every allowed comparison? Under stated consistency conditions, finite tables of this kind admit quantum matrix descriptions. Geometry, available operations and a law for how states change still have to be justified. The programme's central difficulty is to avoid supplying an ideal witness who can do things the world itself could never do.

**R394 gives an exact answer to one part of this question.** If the observer has only one memory bit per clock, one contact between each matched pair and a deadline, we can calculate the cheapest competing motion that would pass every test of the specified kind. We can also design one randomized test which enforces the bound by inspecting a single pair per trial. The mathematical limit changes as the time changes, even with precisely the same number of physical bits.

**R395 brings the last reading inside the memory.** During a run, one otherwise idle bit may share a clock with the usual recorder. At inspection only one reader bit is needed. The same limiting price follows as in the matched-pair test, even under an arbitrarily small fixed allowance for the strength of that extra contact. The conclusion requires increasingly accurate probabilities from fresh launches. The geometry of access has changed in exactly one place.

This closes a decision problem in a quantum model. The universal dynamics of the world remain open. Several laws can agree on every accessible record while disagreeing on what happens elsewhere. This is an obstacle a theory of everything has to address directly.

## A concrete surprise about attention

Picture 100 identical dials. You have enough interaction strength and time to turn all of them a little, or fewer of them further. The reference experiment transfers a fraction $\sin^2 x$ of the available bias at interaction angle $x$. Tiny angles have a quadratic effect. Spending half as much time per dial at the beginning gives only about a quarter as much transfer per dial.

For very short deadlines the most efficient angle solves $\tan\theta=2\theta$, at about **1.16556 radians**. Choose a random subset, apply that much interaction to each selected dial and leave the others alone. Once resources are sufficient to reach that angle everywhere, share them equally up to a complete exchange. This statement is about a precisely defined physical coupling. It makes no claim about a universal law of human attention.

| Total interaction strength × time per dial | Fraction transferred by equal contacts | Best fraction | Share of pairs active in the best design |
|---:|---:|---:|---:|
| 0.10 | 1.00% | 7.25% | 8.58% |
| 0.30 | 8.73% | 21.74% | 25.74% |
| 0.50 | 22.98% | 36.23% | 42.90% |
| 1.00 | 70.81% | 72.46% | 85.80% |
| 1.30 | 92.84% | 92.84% | 100% |
| $\pi/2$ | 100% | 100% | 100% |

These are [calculated large-system fractions](Draft-R394/pairs.txt) of the input bias before any cap from the price objective. At 0.50, concentrating the contact increases the reachable bias by about **58%** at the same resource budget. This ratio is neither an experimental measurement nor a gain in general human reasoning.

The subtle part is why this optimized transfer tells us anything about other laws. The alternative is allowed to couple every source dial to every other one. It has to use the same generator whatever subset we choose. Each possible setting has a known reference output. Averaging over settings spreads the reference result across the source. Relative entropy measures how far the rival can depart from that distribution. Conservation of energy supplies a second constraint. Combined, they yield an observable that fits on just one pair. That is what lets a small local record place a bound on an unknown global generator.

## The mathematics tying it together

For $n$ two-level clocks initially uniform over their configurations, let $G$ be the dimensionless field strength, $p$ the largest allowed initial polarization of each independent memory bit and $a$ the limiting available interaction strength times time per clock. Write $F(a)$ for the best fraction in the table. The price is the initial excess free energy in thermal units per clock. The theorem finds its smallest possible leading value among all laws passing the tests,
$$
 Gq-I(q),\qquad
 q=\min(\tanh G,pF(a)),\qquad
 I(q)=\tfrac12[(1+q)\log(1+q)+(1-q)\log(1-q)] .
$$
The same function $I$ appeared in [R393](Draft-R393/Inside.md). It is the exponential cost in probability of a rare imbalance of independent signs. Here it also gives the loss of entropy when a random sign is replaced with a biased one. There is a mathematical reason for its recurrence. Both calculations count the same configurations. Finding it twice does not yield two independent observations of nature.

[The proof](Draft-R394/Pairs.md) gives the two directions. A bound on the speed of transferring population between sign sectors leaves some configurations exponentially rare. A competing generator can change the motion there, preserve all tested records to vanishing error and have a different price. Conversely, energy and entropy enforce the displayed amount even if the rival has arbitrarily complicated internal dynamics. The result concerns the least compatible price. It does not say that the world minimizes that price or that this identifies a unique Hamiltonian.

## A test with numbers attached

A [finite proposal](Draft-R394/Pairs.md) has 64 source bits and 64 reader bits. In each independent launch a random 27 pairs are active. The reader can start in its own thermal state. Choose one Pauli factor or product of two factors according to the published probabilities and record a yes or no. The reference gives **59.09%** yes. Any rival in the specified space with initial price at most 0.10 per source bit gives at most **52.91%**. One explicit rival changes the energy only where the absolute sign imbalance exceeds four. Its price per source bit is about 0.09600.

With a justified absolute probability error of at most 0.005 in each model, the proposed rule takes 4,587 or more yes outcomes in 8,192 independent starts to reject that low-price class. Neither side's idealized error bound exceeds 0.000018. This is a prospective comparison. The error budget, repeated preparation, axes, interactions and clock require calibration first. Even success would leave many other laws standing. It tests a consequence shared by the stipulated models of a calibrated apparatus. It cannot by itself establish the Bounded Observer programme over ordinary quantum theory.

## What the other studies change

* **Building the instrument.** [Assembly](Draft-R394/Assembly.md) and [Machine](Draft-R394/Machine.md) replace an earlier collective interaction with a stored program, a moving instruction and a clock. All interactions involve at most two sites. At each fixed accuracy the number of states and neighbours per site can be bounded independently of the total system size. These bounds grow as the demanded accuracy increases. The extreme construction can require an exponentially long program. The matched-pair result above uses much simpler fixed hardware with a different memory budget and inspection rule.
* **Distance.** [Speed](Draft-R394/Speed.md) counts changes of excitation number. [Spread](Draft-R394/Spread.md) counts how much influence can pass through a graph boundary. In parallel chains the time to expose certain changes of law grows with the depth of the source, and the bound is achievable in order by an engineered spin mirror. These distances are operationally different. A graph is still an input.
* **Warm memory.** [Storage](Draft-R394/Storage.md) shows why a qubit's two states need not provide a whole bit for a new observation. With one warm reader bit per source bit, a unit bound on incident energy range, diagonal internal terms and sublinear preparation expenditure, the effective rate is 0.11094 nats per source bit, against 0.69315 nominal. This calculation permits collective coupling. General noncommuting internal terms leave a variational problem.
* **Restricting the rival.** [Source](Draft-R394/Source.md) turns an interaction into a detector coincidence that cannot occur in the ideal independent reference. At fixed maximum interaction order $k$, fixed short contact time and bounded total contact strength, some fixed extensive deficits take order $n^{k-1}$ fresh launches to catch. A two-bit detector per trial suffices in the stated model. Independent starts, calibrated fields and the ability to choose the clock being touched are resources.

These conclusions cannot be added together to claim that one device meets all the assumptions. A test that needs repeated preparations, a test that must use one world once, and a test allowed to read the source directly have different scientific meanings.

## Where the whole programme stands

| Question | Ground gained | Decisive missing step |
|---|---|---|
| Why quantum descriptions? | The [finite representation work](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal/README.md) characterizes return data under stated composition, positivity and finiteness conditions. [Rigidity](Draft-R391/Rigidity.md) and [Infer](Draft-R393/Infer.md) ask how separate quantum parts become identifiable. | Justify the physically available preparations, transformations and tensor structure. A representation of data alone does not choose a generator. |
| Why a common time and motion? | [Time](Draft-R389/Time.md) gives a coordinate under replay conditions. [Network](Draft-R392/Network.md) derives a candidate interaction under a minimum-cost condition. [Pairs](Draft-R394/Pairs.md) constrains alternatives by timed tests. | Produce the calibration and a common time standard from the same law. Show which dynamics remain distinguishable after the cost of doing so is included. |
| Why geometry and gravity? | [R390](Draft-R390/Permanent.md) infers distances in certain networks. [The earlier public review](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md) distinguishes conditional cones and gravitational balance. [Spread](Draft-R394/Spread.md) relates graph access to what can be established. | Derive a common causal geometry, its dimensionality and its response to matter without assuming the desired stage or balance. |
| Which matter and constants? | [Shared measurements](Where-we-stand-R374.md) and [the classification of motion](Draft-R388/Motion.md) put restrictions on compatible descriptions. | Select the particle content, interactions and measured parameters. A two-level sign in these examples is an input. |
| Why this cosmic history? | The programme separates possible evolution from the conditions under which observers could reconstruct it. | Supply cosmological initial conditions or a justified selection rule, evolve them and compare quantitative consequences with independent data. |
| Why life and memory? | [One record of the past](Draft-R392/History.md) can supply a shared calibration under restrictions. [Adaptation](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/branches/adaptation) studies responses that depend on history. | Show when maintaining a record is necessary for its physical carrier to persist, controlling for resources. Explain the emergence of such systems. |
| Why experience and emotional meaning? | The work identifies limits to storing and exchanging distinctions. [IDA](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/branches/ida) distinguishes signals from subjective reports. | Explain how a physical self-model arises and what, if anything, connects these limits to felt experience. Memory capacity alone gives no such implication. |

## The record after the source is unavailable

The final measurement in [R394](Draft-R394/Pairs.md) could touch both a clock and its recorder. That would be an unrealistic power if the observer had already left the scene. [R395](Draft-R395/Memory.md) gets around it under a small but important change to the contact rules.

1. One idle reader bit is temporarily assigned at assembly to monitor a clock, even if it already has a partner. The monitor's phase records an integral of the clock's sign. No switch changes during the run. Its effect on the system is bounded even for arbitrarily fast rival dynamics.
2. A second quantity that previously required a joint measurement is the rate of change of a reader bit. Its integral can be inferred from readings of that bit alone on separate, independently prepared runs.
3. The previous price inequality holds at every stopping time. Averaging it over a short final interval lets the two integral estimates do the entire job. One does not have to reconstruct the unknown motion at each instant.

Weak contact comes at a statistical cost. At a polarization of 0.65, maximum integrated monitor strength of 0.4 and probability error of 0.0001, the basic worst-case estimate for the integral discrepancy is 0.04351. Four carefully selected strengths improve the bound to 0.002805. These are [calculated error bounds](Draft-R395/memory.txt). Reaching such probability precision can be demanding. The finite 64-pair decision rule above belongs to R394 and cannot be transferred unchanged to the memory-only setting.

## What would advance the central idea now?

The observer still has the freedom to use a shared contact, to select new settings, to prepare fresh copies and to choose an accurate terminal axis. The most decisive comparison is whether the very same price curve holds when contacts remain strictly disjoint and the source is unavailable at inspection. The current estimate is already available from reader bits. The remaining piece is the source sign weighted by the change in entropy. Either recover that quantity without the extra contact, or find a rival that can evade all such reader tests. The wider objective is to make the preparation, clock and durable record part of the same physical history.

For humanity the consequence so far is modest but precise. An observer may find a perfectly consistent description at one scale, acquire a new ability to compare records and learn that several descriptions had been compatible with every earlier observation. The earlier records can stay correct throughout. The mistake would be to promote agreement within that earlier reach to a claim about every possible observation. No proof here requires Euclidean measurement to be discarded or attributes human meaning to a mathematical sign.

## Evidence and public status

The [new report](R395-replay.txt) covers five supporting Lean statements and a numerical replay for memory-only readout. The [R394 verification record](R394-replay.txt) covers six reproduced numerical logs and 15 supporting Lean theorems. [The guide](Draft-R394/README.md) states exactly which statements were checked. The complete new theorems are written arguments subject to mathematical review. There are no laboratory observations or independent scientific validation in this edition. A fraction of the ultimate theory completed cannot be inferred from the number of studies.

The [public research edition](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe) and [profile](https://github.com/thantiklermcirony/thantiklermcirony/tree/06327e82a08b22030f38f0e1080e2b44f0dc7093) cover R362. R363 through R395 are local drafts. The [previous review](Where-we-stand-R393.md) and [dependency review through R389](Where-we-stand-R389.md) provide earlier context. Extract the full archive to follow the relative links.
