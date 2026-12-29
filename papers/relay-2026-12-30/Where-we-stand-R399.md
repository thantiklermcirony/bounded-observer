# What can one observer learn about another from their own record?

**Daniel John Murray · Bounded Observer programme through R399 · 30 December 2026 · Local review**

[Interactive comparison](Draft-R399/index.html) · [Main argument](Draft-R399/Message.md) · [Guide to the research](Draft-R399/README.md) · [Checks](R399-replay.txt) · [Previous overview](Where-we-stand-R398.md) · [Public programme through R362](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md)

## The result to remember

Imagine sending one bit to someone four links away. You can watch a sign at your end of the device. You can repeat the experiment, wait as long as you like, and obtain the exact chance that the sign agrees with its earlier value. Two different devices give you the same answer at every time.

In one device the other person can read your bit with certainty at the predicted time. In the other they are left guessing. Even giving that receiver access to every site except yours does not help.

There is still a hard limit written in your own data. Under the conditions below, a bit transported through four links requires at least nine frequencies in the local autocorrelation, counting both positive and negative frequencies and any constant term. With fewer than nine, **nobody confined to the receiver region can recover the bit even slightly better than chance**, at any time. Nine can be enough. The two devices show why counting nine is insufficient to conclude that a message got through.

[Move the time control](Draft-R399/index.html). At four links, halfway to the expected arrival, the working receiver succeeds 53.125% of the time and the other succeeds 50%. At arrival the two figures are 100% and 50%. There the sender's original sign has a 50% probability of agreeing with its initial value in both devices. This is a comparison of calculated probabilities. The sender-only comparison fixes one experiment. Other local questions could distinguish the devices.

This result helps define the programme's main ambition. A physical observer inside a world can sometimes exclude entire accounts of what could have happened elsewhere from a record kept at home. A positive account of what actually happened may require an independent record from elsewhere. Both the power and the limit are mathematical.

## What the calculation assumes

The system has finitely many quantum parts and evolves under one fixed Hamiltonian. A link means that two parts belong to a common interaction term. Distances count links. No coordinates, continuum or spatial dimension are supplied. The division into parts and the interactions still have physical content.

The observer prepares a balanced binary sign in one region. The two possible signs are equally likely. The rest of the system is maximally mixed, and the receiver has no extra copy, side channel or active relay. This preparation is a meaningful restriction. A prepared background or an intervention en route could change the conclusion. The observable is the average product of two local sign readings at a controllable time separation. The result neither assumes nor establishes that all physical observations take this form.

A disturbance can touch a distant part of the system while remaining correlated with everything in between. With the present preparation that dependence prevents an isolated receiver from seeing it. Expanding the motion into successive actions of the generator, one can count the nearest and farthest occupied layers in each term. Their sum increases by at most one per action. To leave the sender and be supported wholly at distance $d$ requires at least $2d$ actions. This is the reason for the factor two. It does not double a physical journey time.

[The message theorem](Draft-R399/Message.md) proves the resulting bound using the full measured frequency distribution. The [earlier width calculation](Draft-R398/Copies.md) then gives $WT\ge 2\pi d$ for perfect delivery, where $W$ spans the measured positive and negative frequencies and $T$ is the inspection time. Equality fixes the return curve and the optimal receiver's success at all intermediate times. The construction uses established quantum spin transfer mechanisms. It is a conditional consequence inside quantum mechanics. No experimental disagreement with quantum mechanics is claimed.

## Three questions to keep separate

| Question | What R399 establishes | What is still required |
|---|---|---|
| Which answers can replace one another? | [Common](Draft-R399/Common.md) and [Cube](Draft-R399/Cube.md) recover a graph of answers and in a minimum case a binary coordinate system. | Specify what can physically be prepared and read, and test the proposed minimum. |
| How far can one action influence another? | [Reach](Draft-R399/Reach.md) obtains an optimal ceiling from one local autocorrelation. A chain attains it at all distances and times. | Specify the physical parts and which interventions count as local. |
| Can another observer recover the message? | [Message](Draft-R399/Message.md) gives the stronger limit for the specified preparation. [Relay](Draft-R399/Relay.md) constructs two simultaneous opposite messages. | Demonstrate actual delivery, including the costs of preparation, timing, control and receipt. |

## What happened when we tried to turn the graph into space

The [previous question](Where-we-stand-R398.md) was how to recover distance when interference can make a path appear absent. [Paths](Draft-R399/Paths.md) gives one solution. A single binary question, chosen randomly once per run and repeated without retaining its answers, restores the missing distance in the short-time arrival probability. The question acts on the interior. If the interior is inaccessible, a change of basis there can alter graph distance while preserving every accessible endpoint record. This rules out a completely general inference of the graph from those endpoints.

The next argument starts at each possible label. Suppose the system clears all labels nearer than a specified number of steps at some inspection, and the return contains the fewest positive frequencies compatible with that clearance. The labels can have unequal hidden dimensions and different local time units. [Common](Draft-R399/Common.md) finds a shared visible energy span. Multiply the step count by $\pi$ and divide by the first positive return zero. Convert units consistently and the result is the same at all labels in a connected component. Relative clock rates follow. This still assumes one underlying time evolution. A line of three labels shows why simply equating the first return zeros would have failed.

If one station clears at least three steps, all agree on the step count. With uniform count $m$ the distribution over distances is exactly binomial. If the number of labels is also as small as possible, the labels form the $2^m$ addresses of an $m$-bit cube. [Threshold](Draft-R399/Threshold.md) and [Readings](Draft-R399/Readings.md) give further tests. Negative edges, hidden states and arbitrarily weak links supply counterexamples to easier tests. The minimum is a selection hypothesis.

A tempting interpretation is that the resulting binary coordinates are the local components of the world. This can be tested. If those coordinates are actual local bit readings, [Local](Draft-R399/Local.md) shows their free evolution can never carry a signal beyond the interactions touching the bit. If they are the entire qubit system and all interactions are at most two-body, even the interactions reduce to disjoint pairs and isolated bits. That candidate fails as a mechanism for long-range communication.

This is a useful constraint on the search for a theory of everything. Minimizing a description of possible answers can eliminate the very dynamics needed for observers to exchange those answers. A theory that aims to include the observer must also explain the physical operations that make a shared world accessible.

## A viable comparison and its limits

In [Relay](Draft-R399/Relay.md) local slopes and curvatures identify a candidate spin interaction, given trusted qubits and measurement axes. The same system carries distinguishable messages in both directions. For the chosen encoding the two success curves coincide even when the couplings vary. The calibrated prediction in a synthetic 3,840-site chain gave about 99.96345% success per direction, with a 99.92690% lower bound for both. There is a small finite offset between the predicted time and a nearby optimum. [The full data](Draft-R399/relay.txt) preserve it. No physical timing data were fitted or collected. Independent access to the controls and scheduling remains an input.

The sharp influence construction and the working two-way channel use the same kind of spin interaction. In one experiment a single operator string leaves an unreadable correlation with the sender. Pairing strings can remove their common dependence. The preparation of a readable message matters as much as the existence of a route. The preparation and the choice of receiver therefore belong in the statement of any proposed physical law of observation.

## Where the whole programme stands

| Question | Ground gained | Decisive missing step |
|---|---|---|
| Why quantum descriptions? | The [finite representation work](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal/README.md) characterizes return data under stated composition, positivity and finiteness conditions. [Rigidity](Draft-R391/Rigidity.md) and [Infer](Draft-R393/Infer.md) ask how separate quantum parts become identifiable. | The [R397 representation](Draft-R397/Order.md) can fail for an actual writable sign. Determine what picks out the physically available questions. |
| Why a common time and motion? | [Time](Draft-R389/Time.md) gives a coordinate under replay conditions. [Network](Draft-R392/Network.md) derives a candidate interaction under a minimum-cost condition. [R398](Draft-R398/Price.md) derives an optimal internal clock from a persistent change under a specified cost. | [R399](Draft-R399/Common.md) calibrates relative rates in special families. Derive the shared flow of time itself. Show which dynamics remain distinguishable after the cost of doing so is included. |
| Why geometry and gravity? | [R390](Draft-R390/Permanent.md) infers distances in certain networks. [The earlier public review](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md) distinguishes conditional cones and gravitational balance. [R398](Draft-R398/Copies.md) relates reach to energy range and independent access. | [R399](Draft-R399/Local.md) excludes one identification with bit coordinates. Derive a common causal geometry, its dimensionality and its response to matter without assuming the desired stage or balance. |
| Which matter and constants? | [Shared measurements](Where-we-stand-R374.md) and [the classification of motion](Draft-R388/Motion.md) put restrictions on compatible descriptions. | Select the particle content, interactions and measured parameters. Extracting two-level systems from binary records does not identify an electron or determine its mass. |
| Why this cosmic history? | The programme separates possible evolution from the conditions under which observers could reconstruct it. | Supply cosmological initial conditions or a justified selection rule, evolve them and compare quantitative consequences with independent data. |
| Why life and memory? | [One record of the past](Draft-R392/History.md) can supply a shared calibration under restrictions. [Adaptation](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/branches/adaptation) studies responses that depend on history. | [R398](Draft-R398/Repair.md) gives a case of indispensable recovery information. Explain how such systems form and sustain themselves with actual resource flows. |
| Why experience and emotional meaning? | The work identifies limits to storing and exchanging distinctions. [IDA](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/branches/ida) distinguishes signals from subjective reports. | Explain how a physical self-model arises and what, if anything, connects these limits to felt experience. Memory capacity alone gives no such implication. |

## One goal and the next decision

The aim remains one account of a world that can produce observers who build, correct and share models of that same world. The strongest present results concern what specified observers can infer or rule out in specified classes of worlds. We still lack a derivation of the physically available subsystems, dynamics and matter that would select our world. Reproducing known equations could be sufficient for a unification if their assumptions were independently justified and the recovery were general enough. Fitting new assumptions to each successful case would leave the main selection problem open.

The immediate test is to separate the cost of a physical message from the cost of merely spreading a disturbance when preparation is imperfect. What is left of the factor two with a polarized or correlated background? Can a controlled background act like a record supplied in advance? Charge that resource explicitly. Determine which part of the signal comes from the claimed channel, and which was purchased with preparation. It is a concrete comparison between the [record needed for recovery](Draft-R398/Strip.md) and the record needed for [delivering a message](Draft-R399/Message.md).

A nearer empirical test is available in Section 5 of the message argument. Fix a receiver and its read time before evaluation, calibrate once, then use the sender's autocorrelation to bound the same read on held-out times. The Gram matrix inequality includes imperfect calibration. Violating it would challenge the combined assumptions about timing, preparation and the shared dynamics. Passing would establish consistency within that test. The same inequality follows in standard quantum theory.

## What was checked

The [guide](Draft-R399/README.md) distinguishes the written proofs from the three supporting Lean modules. The [replay](R399-replay.txt) covers 13 supporting declarations and eight synthetic calculations. The main operator and spectral theorems have written arguments. External mathematical review and physical comparison remain outstanding. The programme's public home, profile and overview are through R362. R363–R399 are local review drafts. [The prior overview](Where-we-stand-R398.md) links the steps through the record and recovery problem. The complete theory remains open.
