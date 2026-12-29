# What two observers can deduce about the motion between them

**Daniel John Murray · Bounded Observer programme through R402 · 30 December 2026 · Local research review**

[Six-page paper](Draft-R402/TwoClocks.pdf) · [Interactive experiment](Draft-R402/index.html) · [Full proofs and code](Draft-R402/README.md) · [Replay](R402-replay.txt) · [Previous review](Where-we-stand-R401.md) · [Public programme through R362](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md)

## What just changed

Two observers use clocks, measuring devices and memories to find out how their world works. Any complete account of their world must allow for the physical systems doing the measuring. The hard question is whether this requirement can select the motion of the world itself.

We can now answer a restricted version. In a finite quantum model, **the least initial order needed for two noisy readings can force an exact change in a remote observable**. If the response also contains the fewest frequencies compatible with its delay in becoming sensitive to the control, the local history of that observable determines the part of the generator responsible for its motion. Two stations that both attain this frequency minimum must have identical return curves when expressed in common units.

The argument leaves an identifiable freedom. Further motion can be present that multiplies one clock's return by another valid return. Some microscopic motion can also be completely invisible to the measured question. We can specify where the inference ends rather than extrapolating it to every part of nature.

## The smallest experiment to picture

Read a sign, let the apparatus run, then read it again. A sign is any question with answers assigned +1 and −1. Multiply the two readings and average over new, fully mixed preparations. The return is +1 for perfect agreement, zero for no net correlation and −1 for perfect reversal. Varying the wait traces a return curve.

Now let another observer read their own sign somewhere in the middle. Nobody has to see or act on that answer. The act of reading changes which alternatives can still interfere. Compare the first observer's two outer readings with and without that intervention.

[The interactive page](Draft-R402/index.html) gives three examples. At the agreed time $T$ every design gives the same effect of the extra reading. In the third model move that reading to $1.5T$ while the final observation stays at $2T$. The model gives an effect of $0.5$. The proposed single-direction relation gives zero. The extra detail was invisible at the original inspection time.

[The forward experiment](Draft-R402/Echo.md) turns the distinction into a definite statistical comparison. It uses four preparations per group, in 512 independent groups. There is no requirement to reverse the free dynamics or bound every hidden frequency. Under the stated null the chance of a false rejection is at most 0.966%. Against the specific synthetic rival the chance of missing the difference is at most 0.483%. These numbers are **design bounds** for a specified set of ideal measurements and timing, with no laboratory trials performed. Passing that setting does not establish the entire law. The complete equality for a continuum of delays is much stronger.

The same paper gives a seven-time example where every individual magnitude comparison passes. Comparing all seven times together reveals an impossibility. If one curve is the other multiplied by a genuine extra return, the ratios at time differences must form a matrix of inner products. In the example that matrix has a negative eigenvalue of −0.175. There can be no such extra clock. This is a useful kind of result for a bounded observer. A small set of carefully related observations can rule out a large family of stories.

## How far the mathematics reaches

### The preparation can tell us about a mechanism

An apparatus can hide the result of an experiment in its preparation. We therefore charge the deficit of entropy from a completely mixed state on the full space in use. This is a measure of order. Its energy cost and physical origin are different questions.

[The preparation theorem](Draft-R402/Price.md) compares the coherence of an initial control with the correlation of its label and a remote answer later. It assumes compatible launch and readout operations and an intact control label at the time of reading. The result can be phrased as an exact price for restricting influence. For example, when the two measured means are both 0.5, the same numbers can arise at different costs.

| Limit on the squared commutator measure of influence | Minimum initial order in bits |
|---:|---:|
| 0 | 0.399124 |
| 0.25 | 0.392687 |
| 0.50 | 0.387047 |
| 0.75 | 0.382008 |
| 1 | 0.377444 |

At the very bottom of the cost range the switch must work throughout the system. The preparation must separate into an independent control and a prepared state of the remaining degrees of freedom. The sign change is exact although the answers have noise. Without an independently justified bound on order one cannot make the inference.

A calculation using at most eight copies at once can check the relevant entropy inequality if the whole charged system can be compared. Even in small examples the error multipliers can exceed 2,600 for six copies or 40,000 for eight. [The logged calculation](Draft-R402/price.txt) is a warning against assuming the minimum on the basis of a few imprecise statistics.

### The route can tell us about the clocks

[The clock theorem](Draft-R402/Route.md) asks when a control can first have any influence on a receiver, in the sense of a nonzero derivative. Each earlier derivative is unchanged by the control. The measured history of the receiver must span at least one further direction if it can be reversed at all. At the minimum there is precisely one direction that the control can reverse.

From this count and the requirement that a sign always squares to identity, all the different times of the signal must satisfy the algebra of Clifford vectors. In an orthogonal basis that means every pair of distinct signs anticommutes. The generator has a forced chain form on this space, with coefficients readable from local measurements. No arrangement of points in physical space was needed. This is a chain of observables. The proof does not turn the label of a point on that chain into a spatial coordinate.

The connection between local returns follows from the same algebra. Extra motion allowed on one side has nonnegative frequency weights. They combine by convolution with the frequencies observed on the other side. The full result gives a finite search for possible relative clock calibrations given exact frequency lists. One example has a unique scale. Another admits two scales. Inferring compatible rates still presupposes a common evolution in time.

### The two restrictions can be optimized together

[The joint theorem](Draft-R402/Joint.md) fixes the local return spectrum and the number of derivatives known to be unaffected by a control. At the smallest allowed number of frequencies the preparation problem reduces to optimizing over mixtures of frequency weights. The exact result includes perfect readings at the boundary. It also gives a regime where the full Clifford motion is forced even though the switch has only partial influence.

This answers a question the separate bounds leave open. What if the observer only ever occupies the best part of an otherwise unresponsive system? Suppose a receiver's local return is $0.9+0.1\cos t$. If the same motion is used throughout the space in the homogeneous chain example, two equal biases can reach about 0.89443. Concentrating the active motion in one fifth of the available dimensions and preparing that fraction selectively allows both biases to reach one. Doing so requires at least $\log_2 20$ bits of initial order, which the construction attains. **The same local return accommodates both devices.**

The general matching construction for hidden sectors fixes a delay in the observable response. For physical graph distance above two, assigning the sector choice by one shared register can introduce unwanted shortcuts. The lower bound survives. Sharp graph-local attainment for arbitrary mixtures remains open. The distinction is essential to an account of space based on records.

## Other ways this conclusion could be fooled

* **A measurement groups different states.** The previous [independent-reader test](Draft-R401/Return.md) can fail if one displayed answer stands for two physical states. [The new intervention](Draft-R402/Cause.md) instead changes one reader's input. If the other reader's mean changes, a product of independent local operations cannot explain the result under the assumed controls. The independence of the choice and the absence of a second route for that choice now need justification.
* **A working switch conceals its mechanism.** A [faster device](Draft-R402/Minimum.md) reaches the least product of spectral width and time for the exact coherent toggle task. The minimum is $2\pi$ in the stated units. Recovering the hidden state for every input forces an even hidden dimension and fixes an entire timing curve. Weakening the return requirement preserves the contrast in this example while permitting different individual probabilities.
* **A complete script was shared in advance.** [The ordered-record test](Draft-R402/Word.md) permits such a script. A receiver with only four persistent dimensions and one fixed local instrument has at most a $2^{-96}$ chance of matching 32 different labels in order without contact, including shared initial entanglement. An uncharged slot counter can destroy that conclusion. One cannot certify freedom of choice from an arbitrary finite transcript without physical restrictions on what may be hidden.
* **A longer-looking response can be a shorter physical path.** [The graph calculation](Draft-R402/Paths.md) uses local rotations and a central intervention to count shortest interactions, with forward waits and a locally measured clock reference. It needs access to the intermediate systems. Without those operations, cancellations can hide links. The graph still presupposes a specified set of parts.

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

## What needs to change next

The immediate opportunity is to put several such routes in the **same physical system**. Each route separately may admit its own generator, extra motion and clock calibration. A physical world cannot use an incompatible generator each time a different pair of observers compares notes. The [earlier network calculation](Draft-R397/Network.md) already handled a special harmonic family. The new question is whether full or partial clock factorizations with general finite spectra can coexist around actual loops when stations share controls, preparations and hidden systems.

A meaningful advance would give necessary and sufficient conditions or an explicit incompatibility visible in a finite set of returns, with a physical realization whenever the conditions are met. The stronger task is to explain which preparation and motion principles would select those conditions. The optimizations in this review establish implications. They are not evidence that every physical system optimizes the same quantity. Other branches still need quantitative ties to particle physics, gravity, cosmology, living matter and experience.

For a person thinking about their place in the world, there is a modest conclusion already. Agreement can be inherited, communicated, manufactured by the choice of inspection time or produced by the way distinct states are grouped into one answer. Changing what we ask and when we ask it can separate some of these explanations. Knowing the limits of the measuring process becomes part of knowing what the answer means. The calculation does not identify an individual's feelings or give the observer any power to choose physical reality by belief.

## Verification and publication

[The local guide](Draft-R402/README.md) gives the reading order and instructions. The short paper summarizes the central argument and failures. The eight technical notes retain the detailed proofs, constructions, complete input conditions and limitations. The [replay record](R402-replay.txt) covers four Lean files with 18 selected statements and eight synthetic calculation logs. The full operator reconstruction, variational proof, statistical design and scientific interpretation remain written arguments. No external experiment or independent review was performed.

The [public project](https://github.com/thantiklermcirony/bounded-observer), [overview](https://github.com/thantiklermcirony/bounded-observer/blob/main/docs/programme-overview.md) and [profile](https://github.com/thantiklermcirony) are through R362. R363–R402 are local research drafts. The run count is an index. It cannot measure the probability that the whole programme is true or predict a date for solving it.
