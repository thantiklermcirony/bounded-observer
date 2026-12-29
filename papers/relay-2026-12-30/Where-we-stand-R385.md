# What does a world have to provide for an observer to learn its laws?

**Daniel John Murray · Bounded Observer · Programme overview through R385 · 29 December 2026**

[Illustrated paper](Draft-R383/Record.pdf) · [Complete study guide](Draft-R383/README.md) · [The new scaling law](Draft-R384/Scale.md) · [R383 replay](R383-replay.txt) · [R384 replay](R384-replay.txt) · [One answer in one place](Draft-R385/Local.md) · [R385 replay](R385-replay.txt) · [Previous overview](Where-we-stand-R384.md) · [Public edition](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md)

## One goal

We want one account of how the world works that also explains how parts of that world come to know about it. A human being has a body, limited attention, incomplete memories and other people to compare notes with. If our proposed law needs an observer standing outside the universe to prepare every experiment, set the clock and decide what counts as a fact, we still owe an explanation.

**R383 answers a small but essential version of that question.** For a particular problem a physical system can start with one occupied site and a blank memory, run under a fixed law and leave an answer that survives repeated inspection. R384 answers a different part. For a pair of model worlds we can calculate how much of the world must be within the observer's reach to tell the difference. R385 puts the time to coordinate the instruments and collect the result into the same calculation.

## The observer we can actually build in the mathematics

Imagine two chains that look identical whenever the clock rings. Checking at those times forever cannot say which chain you have. In [R382](Draft-R382/Clock.md), a different intervention could expose the difference. But someone had to arrange it at the right time.

In [R383](Draft-R383/Reader.md) the observer leaves a fixed connection at the near end. An excitation is already there. The hidden end determines which of two paths the excitation takes. The first outward hop changes a memory beside the junction from blank to one or two. The observer can return later and see what happened.

Two things now have proofs under the model's assumptions. First, the time needed for a reliable record grows in proportion to chain length. Even an observer with arbitrary controls at that port cannot improve that order. Second, we can specify a finite interval during which the probability of any error across a sequence of ideal inspections stays below a chosen tolerance. The memory can eventually be erased when the excitation returns.

For one smaller device, direct numerical evolution gives **98.39% and 96.89%** probabilities of nine successive correct readings under the respective alternatives. These are model calculations. [The required resources](Draft-R383/Reference.md) include the initial excitation and a calibrated direction for the couplings. Reversing the phases ruins the distinction. [Repeated reading](Draft-R383/Cost.md) puts a separate cost on how many internal states must be available.

## What a map of a field can hide

The field studies put two different kinds of spin systems on the same three-dimensional periodic graph. They can be calibrated to have identical time-averaged response to a chosen broad spatial pattern. [The slower model](Draft-R382/Spin.md) exchanges a conserved quantity. Doubling a long wavelength roughly quadruples its waiting time. [The faster model](Draft-R383/Waves.md) responds through an ordered spin system. Doubling a long wavelength roughly doubles its characteristic time.

A proposed [one-bit test](Draft-R383/Parity.md) separates them with each ideal decision error below 1% after 3,000 independent preparations. Generating that one bit requires a coordinated control across the graph, a time window and measurements at every site. The large-spin example is a written estimate. The exponential size of its state space precluded direct simulation at those sizes.

Could a much smaller reader do the same job? In the [contact problem](Draft-R383/Volume.md) we hold the strength of each interaction and the time available to the same rules. We let the observer move its contacts, keep a quantum memory and adapt its decisions. The answer depends on whether a collective turn of the prepared background is allowed to count as evidence.

## The new rule for access

Call the number of sites along each side of the cube $L$, so there are $L^3$ sites. The fast medium has spin $S=512$ and an orienting field of strength $h$. At the fixed contrast defined in [R384](Draft-R384/Scale.md), the least number of directly contacted sites, averaged over time, is bounded above and below by constant multiples of

```math
 L^2\max\left\{1,\left(hL^6/S\right)^{1/4}\right\},
 \qquad 0\le h\le S/(64 L^2).
```

| What the preparation allows | How the contact requirement grows | What doubling the side does at large size |
|---|---|---|
| No preferred direction in the initial equilibrium mixture | $L^2$ | About four times the contacts |
| Weak selection as in the original fast example | $L^{17/8}$ | About 4.36 times the contacts |
| Stronger selection at the upper end of the stated range | $L^3$ | About eight times the contacts |

These factors describe the scaling of the reference expression. The proof leaves a wide gap between the lower and upper constants. It does not give an exact site count. **The square law does not identify a boundary.** The contacts can be scattered anywhere. It would be easy to mistake a property of the observer's access for a property of the geometry.

In the specific weak-field example a [more efficient construction](Draft-R383/Turn.md) uses 131,072 sites out of 16,777,216 at side 256, exactly one in 128. It senses how readily the ordered preparation turns. It cannot by itself tell how fast a message travels. One early estimate for this construction failed a small-system check. Restoring the factor of two in the vector comparison changed the guarantee. The corrected calculation and limitation are recorded in the study.

## When does the answer reach one place?

A cloud of sensors might collectively have the answer long before any one observer can report it. [R385](Draft-R385/Local.md) puts all three stages on the same clock. Separate sensors build a shared quantum state by passing information between neighbours. They interact with the field. They reverse the first steps to put the answer in one bit at one corner. The initial apparatus has no entanglement between sites. A fixed Hamiltonian runs the whole operation after launch.

In these two models, using up to $m$ simultaneous sensors, the earliest time for a specified statistical difference in that bit grows as

```math
 \max\left\{(\rho L^3)^{1/4},\, \rho L^3/m\right\},
 \qquad \rho=\max\{1,(hL^6/S)^{1/4}\},\quad \rho L^2\le m\le L^3 .
```

Here is the reasoning. In a given time the detector can collect only so much signal per sensor. Even with unlimited sensors, a local answer can draw significantly only on sites near enough to reach it. On the assumed three-dimensional graph the number of those sites grows at most as the cube of time. The available sensor time therefore grows at most as the fourth power of time. The matching construction achieves both limits in their dependence on size.

At zero orienting field, $L^2$ sensors take time of order $L$. With $L^{9/4}$ sensors the time falls to order $L^{3/4}$. Adding more cannot improve that exponent. This is possible because the alternatives differ locally in their correlations. A message never has to cross the entire field. The result concerns how soon a statistical distinction becomes available, with many fresh trials still required for the stated high reliability.

**The price of the construction matters.** The nearest-neighbour interactions are bounded, but the clocks are initialized in step and have no common upper bound on their energy range as size increases. One example at side 256 uses about $10^{24}$ clock levels per sensor in the proof. We have no evidence that so many are needed. We have also supplied the graph, the prepared field, the clock settings and the sensing channels. The fourth power uses three spatial dimensions as an input.

## Where the whole programme stands

The [founding law](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/THE_ONE_LAW.md) starts with comparisons of possible journeys, their composition and reversal, and positivity across copies. Under its stated assumptions the formal work relates the comparison data to finite matrix realizations. This gives mathematical structure to the words “go out, come back and compare”. A common matrix description leaves many physical rules of change available.

| Part of the world | Strongest relevant foothold | Missing step |
|---|---|---|
| Quantum structure | The [representation theorem](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/formal/README.md) characterizes finite matrix realizations of return data under explicit assumptions. The [interference bound](Draft-R380/Frame.lean) makes that structure testable with given controls. | Identify the available states, actual physical evolution and interactions. Finite records alone do not prescribe them. |
| Observers, instruments and shared facts | [Calibration](Where-we-stand-R368.md), [the measured boundary](Where-we-stand-R370.md) and [records that force an explanation](Where-we-stand-R375.md) distinguish what a bounded observer can recover from what remains hidden. | Explain the physical origin of the resources assumed in [the autonomous reader](Draft-R383/Reader.md) and the synchronized clocks in [the local field test](Draft-R385/Local.md). |
| Time, information and thermodynamics | [Event clocks](Where-we-stand-R376.md), [prediction](Where-we-stand-R377.md) and R378 quantify the benefit of memory and the cost of reliable reuse. | Derive preparation, operation, correction and restoration in a common dynamics. The [R380 reader](Draft-R380/Reader.md) counts its initialized memory. Derive its physical supply and cost. |
| Space, gravity and horizons | [Distance](Where-we-stand-R365.md) and [clocks responding to a source](Where-we-stand-R371.md) locate missing physical information. The [R382 bound](Draft-R382/Onset.md) and [R383 fast model](Draft-R383/Waves.md) separate mechanisms with similar spatial patterns. | Supply the finite origin of a shared causal geometry and its response to matter. The continuum cone argument and the balance premise in the gravity work remain conditional. |
| Matter, interactions and constants | [Matter as a reference](Where-we-stand-R373.md) and [shared particle experiments](Where-we-stand-R374.md) show why comparing across systems can reveal dynamics hidden within each. | Select the actual particle spectrum, interactions and parameter values by the same law. |
| Cosmology | The [programme map](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md) records conditional geometric results and counterexamples. | Reconstruct a quantitative cosmic history, account for the initial conditions required by the observer models and check predictions against independent measurements. |
| Life and adaptation | [Adaptive records](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/branches/adaptation) give examples in which history changes response. | Demonstrate when the content of a record is necessary for the carrier's persistence at matched resources, then explain its origin. |
| Experience, language and other people | A person can retain a compressed account of past events, model alternatives and exchange evidence. [IDA](https://github.com/thantiklermcirony/bounded-observer/tree/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/branches/ida) distinguishes reports from physiological signals. | Explain the origin of a self-model, emotion and subjective experience. Quantum fidelity makes no claim about consciousness. |

## What has actually been checked

[R383](R383-replay.txt), [R384](R384-replay.txt) and [R385](R385-replay.txt) add **29 selected Lean statements and nine calculation logs**. The formal checks include the speed iteration, stability of trial trajectories and parts of the spectral and contact inequalities. The full spin systems, reflection calculation, resource scaling, local propagation argument, clock construction and experimental protocols require review as written mathematics. The archive separates small-system simulations from evaluations of large-size formulas. There is no laboratory confirmation of the new results.

The public [claim register](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/claims.md) and [reading order](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/reading-order.md) are separate resources. Earlier evidence contains real failures. In the [circuit comparison](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/return-2026-12-24/R101/Map/README.md), reconstruction recovered all 520 contacts while the proposed zero reverse covariance failed in every layout.

## The next dependency

The observer can now turn distributed evidence into a local record within the stated time, given synchronized clocks. **Can the same physical dynamics provide the clock standard, prepare the medium and sustain that record?** A decisive next comparison should start the apparatus from one local trigger, with bounded resources at each site. Either a construction or a lower bound could show which part of the timing standard is essential. The separate problem of why the world admits these media and interactions remains.

For the larger goal the distinction matters. Two people can agree about what they saw yet differ about what made it happen. Pinning down which experiment could resolve that disagreement, and whether the world lets them perform it, gives a precise part of the answer. It still leaves open why these physical laws exist together and how an observer comes to experience a world.

Extract the combined archive before following local links. R363 through R385 are local research drafts. The linked public project and profile are through R362.
