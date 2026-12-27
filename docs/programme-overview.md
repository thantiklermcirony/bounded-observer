# Can a world explain the observers who live in it?

**Daniel John Murray · The Bounded Observer · Programme overview through R308 · 28 December 2026**

[Try the detector](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R308/index.html) · [Read the founding law](../papers/one-law-2026-12-17/THE_ONE_LAW.md) · [Follow the studies](reading-order.md) · [Check the claims](claims.md) · [Find a proof](../proofs/README.md)

The aim is a **theory of everything from inside the world**. A person can keep only part of the past, test only some possibilities and share only some of what they find. Yet people with different instruments, histories and points of view can agree about things none of them could observe alone. How much of the structure of the world follows from what makes that possible?

There is a second half to the question. The world we infer must itself be able to build the clock, carry the signal, power the instrument, preserve a memory and support the person asking the question. **Can one set of laws account for both the observations and the observers who make them?**

The sharpest result so far identifies exactly when a system of round trips has a finite quantum representation. The hardest remaining step is to select the dynamics. We can already construct different worlds that pass some remarkably demanding tests. Their differences tell us where to look next.

## A first experiment

Imagine listening for a message as you travel past a row of stations. Each time you check a station, you take what is there and leave a blank. The next station receives a wave that your earlier checks helped to shape.

In [R308](relay252/Inside-R308/README.md), a reader travels around a ring of 32 sites. Keep its route, its clock, the transmitted state and the deadline fixed. Change only when it makes contact.

| Schedule by tick 403,070 | Chance of passing the final quantum recovery test |
|---|---:|
| Make contact every tick | 62.20% |
| Make three bursts of 10,000 contacts, with pauses | **92.79%** |

[![Recovery at the same deadline under continuous and paused reading](../site/media/r308-timing.svg)](relay252/Inside-R308/Timing.md)

The score measures how well the recovered signal preserves its quantum relationship with a reference. The clock was deliberately tuned so three waves almost keep pace. Frequent contact leaves part of the signal hard to reach. Waiting lets their relative phases change. In this family, as the phase difference shrinks, halving it eventually costs about four times as long for uninterrupted reading and about twice as long with the best timing. [Calculation and bounds](relay252/Inside-R308/Scaling.md) · [What the reader can recover](relay252/Inside-R308/Receiver.md)

This is an engineered mathematical example. It answers a question that matters throughout the programme. **When a record is missing, what part of the loss belongs to the world, and what part did our way of looking cause?**

## Where the mathematics starts

1. **Compare changes.** Under regularity and composition assumptions, the [earlier functional equations](../branches/adaptation/README.md) give an additive coordinate. With two positive weights, multiplicative changes add in log odds. Expressing the same update as a bounded bias gives a hyperbolic addition rule. Inferring spatial curvature from it would require a separate physical argument.
2. **Compare journeys.** The [One Law](../papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L107) starts with associative joining, a journey that stays put, reversal and complex numbers assigned to returns. It imposes positivity for every finite superposition, with any number of copies, all endpoint permutations and products over separate loops. This is a substantial premise. Mere limits on memory do not supply it.
3. **Recover a representation.** [In both directions](../papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L257), those conditions are equivalent to representing the journeys by finite complex matrices, with reversal as adjoint and each return read by a trace. The [dimension](../papers/one-law-2026-12-17/formal/InsideKernel/Law.lean#L215) is the value of staying put. On a given web, knowing **all** loop traces fixes the representation up to [local changes of basis](../papers/one-law-2026-12-17/formal/InsideKernel/Web.lean#L793). Finite dimension at each place allows indefinitely many places.
4. **Read a probability.** The [Born reading](../papers/one-law-2026-12-17/formal/InsideKernel/Skeleton.lean#L325) uses further conditions including normalization, positivity, certainty on a minimal record and agreement on indistinguishable combinations. Commuting cases are possible. The initial state, available controls and law of evolution still have to be specified.

This separates two kinds of freedom. Observers can describe one world in different local coordinates and agree on every return. Or they can encounter physically different worlds that agree on every test they have **so far performed**. A change of coordinates handles the first case. The second demands a new experiment.

## Three places where the distinction changes the answer

| What seemed settled | What survived a stronger test | What is still needed |
|---|---|---|
| **Rest determines motion.** [R251](../papers/relay-2026-12-27/Inside-R251/Clocks.md) gives rings with the same equilibrium record and mean twist cost. | Their propagation can differ arbitrarily. [R253](../papers/relay-2026-12-28/Inside-R253/Pin.md) separates the specified family by changing one local energy, preparing again and reading five averages on at most nine sites. | Precision may grow with ring size. Find which operations the world can supply internally. |
| **A round signal cone has to be assumed.** | [R254](../papers/relay-2026-12-28/Inside-R254/README.md) compares a signal sent both ways around every triangle. Exact ties at rest and in two independent slow motions force Lorentz geometry given affine translations, three spatial dimensions, convex reachability and additive relay times. | [Finite surveys admit alternatives](../papers/relay-2026-12-28/Inside-R254/Finite.md). Derive the stage, the ties and a common cone for all matter. The earlier [sign rule](../papers/relay-2026-12-26/Inside-R225/Signs.md) faces a [finite-spectrum obstruction](../papers/relay-2026-12-27/Inside-R245/Review.md). |
| **The same algebra fixes the same physics.** | [R300](relay252/Inside-R300/README.md) asks a four-state device to dephase three qubits and answer one random bit question chosen afterwards. Optimal mean accuracy of 78.87% forces mutually anticommuting readouts. If motion answers the questions, these become the leading velocity matrices. | The device can also sit still. Even complete spectra on one plane can miss a split away from it. [Four calibrated settings](relay252/Inside-R300/Motion.md) can decide the issue within a specified affine family. |

A flat map works when it preserves the comparisons the task needs. The error would be to assume that separate observers already share one ruler, clock, origin and complete record simply because we can draw them that way. Euclidean constructions remain legitimate wherever their assumptions are justified. The programme asks how observers establish that justification and detect its limits.

## What each part contributes to the same goal

| Question | Present result | What would close the gap |
|---|---|---|
| **Quantum mechanics and measurement** | [The representation theorem](../papers/one-law-2026-12-17/formal/README.md) identifies exactly the return data with finite matrix realizations. [R299](relay252/Inside-R299/Record.md) separates loss of interference from recovery of a complete history. | Account for actual preparations, interactions, accessible outcomes and dynamics in the same physical model. |
| **Clocks, memory and thermodynamics** | [Physical references](../papers/internal-record-2026-12-21/README.md), [memory needed for a return](../papers/relay-2026-12-27/Inside-R243/Journeys.md) and [choice inside a world](relay252/Inside-R306/Dynamics.md) make time, storage and independence explicit resources. | Include the preparation, energy, clock, correction and reset costs of the whole cycle, including who restores the blanks. |
| **Motion, matter and forces** | [R255](../papers/relay-2026-12-28/Inside-R255/README.md) constructs charged low-energy states with a gapped mirror in designed one-dimensional rings. R300 connects a memory task to a possible equation of motion. | Select dimensions, particle types, interactions, masses and constants and recover measured physics across scales. |
| **Gravity, horizons and cosmology** | [Balance](../papers/clock-control-2026-12-20/BALANCE.md) and [geometric assumptions](../papers/clock-control-2026-12-20/JointLaw.md) support conditional Einstein equations. The [area correction](../papers/clock-control-2026-12-20/AreaNotice.md) and [R274](../papers/relay-2026-12-28/Inside-R274/Change.md) identify missing response information. [R307](relay252/Inside-R307/Bridge.md) rules out a particular rescue of conflicting quantum readings by relabelling the interior. | Explain a common geometry and nonlinear coupling, the field state and cosmic history. Establish which proposed readings a real observer can perform. |
| **Life and adaptation** | [Adaptive models](../branches/adaptation/README.md) describe how past exposure changes a later response under stated mechanisms. [Cell tests](../branches/cell-flights/README.md) give measurable targets. | Show where changing the content of an internal record, while matching resources and surroundings, changes the carrier’s survival. Derive how such a system arises. |
| **Experience and other people** | [IDA](../branches/ida/README.md) separates physiological signals from reported experience. [The philosophical work](../branches/philosophy/README.md) considers a person who inherits records and leaves some for others. | Explain how self-modelling and affect arise and why there is subjective experience. A successful forecast of behaviour alone leaves that question open. |
| **Reasoning, AI and shared evidence** | [Decisions](../branches/evidence-decisions/README.md), [scientific AI](../branches/scientific-ai/README.md), [arithmetic](../branches/arithmetic/README.md) and [computational checks](../branches/vcc/README.md) offer ways to test which conclusions survive a change of representation, information or procedure. | Show that the claimed gains survive independent tests, matched alternatives and the cost of obtaining the extra information. |

## Where measurements have already pushed back

* **Quantum circuits.** In a [reanalysis of archived Google Quantum AI records](../papers/return-2026-12-24/R101/Map/README.md), a revised rule reconstructed the addresses of 421 shuffled fields per layout in 13 layouts. Triple correlations recovered 520 of 520 contacts. The last six layouts were scored with the revision fixed. An additional prediction of zero reverse covariance failed in every layout. The inferred ordering survived a test that the proposed noise mechanism failed.
* **Forecasting a reset.** On the second [IBM archive collection](../experiments/2026-12-19-measurements/reset/README.md), retaining both inputs reduced mean squared forecast error by 32.61 millionths. A proposed one-bit shortcut increased it by 8.93 millionths. This measures a forecast. Physical reset fidelity remains a separate question.
* **Biology and people.** [Cell Flight 02](../branches/cell-flights/README.md) improved retained error by 0.13% against a 10% target. In the [EEG positive control](../apps/ida-lab/BASELINE.md), 107 of 109 participants had higher posterior alpha power with eyes closed. That checks whether a familiar signal is visible. It offers no evidence of therapeutic benefit or a measure of inner peace.

These tests have different purposes. None confirms the proposed account of nature as a whole. [Compare the programme with alternatives](../compare/README.md).

## The next decisive comparison

Build two candidate worlds. Give them the same local resources, measured round trips, optimal memory score, clocks, communication range and preparation budget. Require the inhabitants to exchange messages in both directions and choose their own questions. Use [R306](relay252/Inside-R306/Dynamics.md) to check whether the source can anticipate the choice. A perfectly fair histogram can hide a predictable schedule.

Can one world sustain a common relativistic motion law while the other splits away from the measured plane? Fix the fourth test **before** comparing the answers. Charge both worlds for the time, control and record needed to carry it out.

* If both survive with different answers, the premises are insufficient. The difference supplies an experiment to try.
* If one is impossible, identify the exact physical requirement that excludes it. Check that this requirement can itself be established by inhabitants of the world.
* If the fourth test cannot be built, report which predictions are indistinguishable to those inhabitants and what extra resource would change that.

This is a proposed test. A solution would address one specific link between memory and motion. A complete theory would have to do the same across scales, recover measured results within their errors, account for its own observers and expose itself to independent attempts to disprove it.

## What that would mean for us

Imagine leaving a measurement for someone born after you. A number on its own may survive while its meaning disappears. Leave the unit, the calibration, the uncertainty, what you changed and what would have made you change your mind. A stranger can now correct you. That is one concrete way a finite life can help make a more reliable description of a shared world.

The observer has a place in these equations as a physical participant. A person can change what happens, remember only part of it and build a model that includes their own limits. No privileged centre of space follows. Whether such participation explains feeling, value or meaning remains a question the mathematics has yet to answer.

## How to audit the claim of progress

The [ledger](claims.md) contains **497 selected claims**. Of 279 proved under their premises, 40 are machine-checked in full, 11 in part and 228 on paper. A further 87 are derivations awaiting checks, 65 are hypotheses and 66 are failed extensions. The [proof directory](../proofs/README.md) counts **15,920 public declarations**, including supporting lemmas. Those counts measure different things. Neither gives a percentage of completion.

[Assumptions](assumptions.md) · [Read the equations for R298–R308](relay252/README.md) · [Latest 57 studies](../papers/relay-2026-12-28/README.md) · [Which steps Lean checks](../proofs/relay252.md) · [Reproduction guide](../papers/relay-2026-12-28/CHECKS.md) · [Whole library](library.html)
