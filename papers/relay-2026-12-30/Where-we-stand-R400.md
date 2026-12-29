# What has to exist before two observers can share a fact?

**Daniel John Murray · Bounded Observer programme through R400 · 30 December 2026 · Local research review**

[Try the model](Draft-R400/index.html) · [Joint theorem](Draft-R400/Main.md) · [Guide to the proofs](Draft-R400/README.md) · [Published comparison](Draft-R400/Contrast.md) · [Checks](R400-replay.txt) · [Previous overview](Where-we-stand-R399.md) · [Public programme through R362](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md)

## A result that changes the question

Two people are about to exchange a bit. One will choose between two equally likely answers. That choice has not been made yet. The other person has no copy of it. Can erasing something **now** destroy their ability to communicate later?

In a family of finite quantum devices the answer is yes. A prepared correlation makes perfect reading possible. Remove a necessary part of that correlation and every possible measurement on the chosen receiving qubit is reduced to guessing. The sender is still free to choose either bit. In one example the sign at the sender even remains fixed while the rest of the system evolves. What moves is the correlation that makes the sign accessible at the other end.

This is a useful distinction for the whole project. A record can preserve information about something that has happened. A shared physical pattern can instead make it possible to interpret a choice that has yet to be made. Both can be indispensable to an observer. Neither function requires information from the future.

[Try it with six links](Draft-R400/index.html). The default device has a pattern shared over four sites. Every proper subset of those sites looks completely random. At the scheduled read time the receiver is right with probability one. Select a participating site to erase its share. The receiver's success becomes one half. The equations are exact in this model. No human participants, sensors or laboratory devices were used to generate the demonstration.

## One result connecting the last three studies

* [R398](Draft-R398/Strip.md) showed how a record of damage could become necessary for recovery. Erasing it reduced the best possible entanglement fidelity from one to at most one half in the stated test. The propagation argument related the number of necessary transitions to the range of energies and the inspection time.
* [R399](Draft-R399/Message.md) separated the spread of a disturbance from the delivery of a message. With the unused degrees of freedom fully mixed, delivery through $d$ physical contacts requires at least $2d$ actions of the generator in the expansion of the response. The local autocorrelation sets a limit on what could arrive.
* [R400](Draft-R400/Main.md) allows a prepared background and asks what it costs. The same argument now counts which distance layers already share order. It also recovers what the receiver has to be measuring when the preparation cost is as small as possible.

The common physical idea is that an observer should be able to identify where the distinction needed by a task is carried. The observer should also be able to test the identification by removing the proposed carrier and comparing what remains possible.

## The joint calculation

Take finite quantum parts, one fixed interaction, a balanced binary letter and a receiver that cannot read that letter in the fully mixed reference trial. The letter is chosen independently of the preparation. The nonsender parts include the initial receiver. No intermediate controller, second copy or access to the preparation log is supplied. Distance counts interactions. There is no spatial ruler in this calculation, but the division into physical parts remains an assumption.

Let $P$ be the probability of correct reading and $q=2P-1$ the advantage expressed on a scale from zero to one. The background has a measurable entropy deficit relative to the fully random state of the same dimension. The minimum possible cost in bits is
$$
                      1-h_2(P).
$$
For a perfect read this is one bit. For 90% success it is about 0.531 bits. This bound is a statement about the initial state and access conditions. It does not price the act of preparing the state, running the device, or restoring the apparatus for another trial.

What is especially restrictive is the case of equality. The preparation must consist of a balanced binary pattern with exactly the required bias. Traced backwards to launch, the receiver measurement is exactly the product of the sender's sign and this pattern. That identity determines the difference between assisted and reference response curves from a separate measurement of the receiver's own tracial autocorrelation. A [stability result](Draft-R400/Margins.md) gives an error bar when the budget is close to optimal.

Let $r$ bound the number of distance layers covered by any one component of that background pattern. There are $d$ positive layers. The first possible response is now of order $2d-r$ or later. At minimum entropy cost the visible frequency span $W$ of the receiver and the read time $T$ must satisfy
$$
                          WT\ge\pi(2d-r).
$$
At equality we can predict the entire response from the one scale $T$ and the specified bias. [The construction](Draft-R400/Layers.md) realizes every $r$ from one to $d$. The controlled comparison in the demonstration holds the device fixed when a share is erased. Changing $r$ selects a different model.

| Six contacts | First possible power of time | Minimum count of signed frequencies including any constant | Minimum span times inspection time under the stated equality conditions |
|---|---:|---:|---:|
| Fully mixed, working unassisted letter in R399 | 12 | 13 | $12\pi$ for perfect delivery |
| Order across two layers | 10 | 11 | $10\pi$ |
| Order across four layers | 8 | 9 | $8\pi$ |
| Order across all six layers | 6 | 7 | $6\pi$ |

The first row uses a different letter and preparation premise. The table does not show that adding order to an arbitrary channel doubles its speed. These are sharp examples and necessary conditions for the named experiments. Frequency span concerns the energy differences visible in a local measurement. It differs from the maximum strength of an individual interaction.

## Counting the rest of the apparatus

In a five-link example targeting 90% success, a joint preparation costs about 0.531 bits. If all five relevant sites are supplied independently, the exact minimum in this example is about 4.242 bits. Correlations themselves have to come from somewhere.

[The preparation analysis](Draft-R400/Prepare.md) starts with independent sites. With ten sites and two layers of disjoint local gates, setting the parity with certainty costs at least three bits of input order. Setting it while making the entire remaining distribution uniform inside the chosen parity class costs four. Both costs are attained. The second final state contains just one bit of entropy deficit. These are three different resource counts for a closely specified task. At intermediate bias the full-state circuit price remains open in some cases.

There is also a separate time result for chains with controlled nearest-neighbour couplings of bounded spectral width $b$ per bond. For exact qubit transfer across $m$ links, even with an unknown intermediate state, the proposed sharp scaling is $2bT=m+\Theta(m^{1/3})$. The proof bounds how an operator can concentrate as it travels and constructs three controlled moving profiles that transport a local qubit algebra. The coefficient of the correction is open. This is a written derivation under exact time-dependent control. The controller and the production of its schedule still need their own physical accounts.

## What if they keep talking?

In [a different exchange mirror](Draft-R400/Repeat.md), each letter can be multiplied by the same unknown sign on every use. At zero initial bias one letter is useless in isolation. A single known letter lets the receiver learn the sign. Under exact alternating motion the two observers can use every remaining slot in either direction. The proof allows adaptive classical responses and shows why one slot is necessary for perfect communication at maximal total payload. The participants need only their own records.

If instead the apparatus samples an independent fair sign for every use, every subsequent observation is still random even given everything observed earlier. Repeated observations rescue the first setting because there is something persistent to learn. The difference is invisible in any one-letter score. This is one exact version of the intuition that a stable frame of reference can emerge through comparison over time. It does not prove that a particular human belief, emotion or social institution follows this model.

## What a real experiment can tell us

[The published study by Roy and colleagues](https://doi.org/10.1038/s41467-025-57818-2) reports parity-dependent state transfer in a superconducting system. [Our figure check](Draft-R400/Contrast.md) uses Figure 3c of the authors' preprint. Fifteen phase markers could be resolved and all fifteen central signs follow the parity prediction. The unresolved column was excluded. The original authors already identified this mechanism.

We then compared three groups of preparations with the same parity, excitation count and average excitation at each interior site. A model consisting only of a count effect and independent site shifts would predict the same mean conditional phase in all three groups. The plotted centers span about 0.254 radians, or 14.54 degrees. This exploratory contrast survives reasonable choices in reading the image. The size of the experimental uncertainties and the lack of individual trials prevent a significance conclusion. Known unwanted interactions are a plausible explanation. This gives a clean comparison to repeat in a new experiment with the groups fixed before collecting data.

That figure concerns conditional phases. It does not measure the maximum possible decoding performance given a specified entropy budget. A blind decoder with the preparation record withheld would be needed for the latter. This distinction matters particularly here because the resource may live in a record held by the experimenter.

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

## What would change the status of the programme?

R400 supplies a constraint on what a world must make available for a specific act of observation. The externally prepared signs and interactions in these calculations still do a great deal of work. The next test is whether the physical system can establish, maintain and replace its reference with the resources it actually possesses. A fresh pilot, a clock, an auxiliary memory and a reset operation are all parts of a physical description. If they are hidden in a laboratory procedure, the account remains incomplete.

The most useful comparison is to give two finite observers the same amount of initially available order and the same local interaction limits. Vary only whether they can retain a reference, whether it drifts and whether any outside system supplies clean storage. Compute how many independent records can still be established and corrected before the resource runs out. Include all discarded degrees of freedom. The challenge for a theory of everything is to derive the allowed physical resources and dynamics from the same premises used to explain their consequences. No one of these examples selects our universe.

## Verification and publication

The [research guide](Draft-R400/README.md) identifies the assumptions, dependencies, supporting Lean proofs and numerical checks. The [replay](R400-replay.txt) covers 13 supporting declarations across three files and five calculation logs. The spectral, physical and control arguments remain written proofs. The published figure analysis was separately replayed against the source PDF. There are no new laboratory observations or independent referee results in this edition.

The [public project](https://github.com/thantiklermcirony/bounded-observer) and [profile](https://github.com/thantiklermcirony) are through R362. R363–R400 are local research drafts. The single-theory goal remains open. There is a sharper description of where an observer's ability to learn can come from and how to test it. A derivation of all of nature, including the physical origin and experience of observers, remains outstanding.
