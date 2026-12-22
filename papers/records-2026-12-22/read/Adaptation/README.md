[All studies](../../ORDER.md) · [Original source](../../collection/Adaptation/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# How a record changes the next prediction

**Daniel John Murray’s Bounded Observer programme · 22 December 2026 · Ongoing research**

[Try the experiment](../../collection/Adaptation/index.html) · [Main argument](Learn.md) · [The calibration theorem](Merge.md) · [Laboratory data](Replay.md) · [Verification](Checks.md)

An observer should be able to change what a signal means in light of previous experience. That is a more demanding test than keeping the signal itself.

**We constructed a physical example that passes a limited version of this test.** Give a travelling wave four pairs of cues and answers. Keep the numbers of positive and negative cues and answers fixed. Change only which answer goes with which cue. The very same fresh cue now produces opposite predictions. Pair them evenly and the forecast becomes neutral.

The [previous example](../Correction/README.md) retained an earlier signal but had a fixed linear response to a new one. Here we use a different sector of the same matrix field. The order of internal rotations matters. It lets the field itself form a measure of agreement between each cue and its answer, although neither incoming wave contains that agreement. A reference pulse measures the prediction **before** the corresponding answer arrives. All pulses contribute to gravity.

## What this closes

* **Association.** The [update law](Learn.md) gives a mathematically explicit memory that changes a later response. Its action depends on the history of pairings. The answer to a new cue is available as a local physical comparison, including through a [combination of curvature readings](Geometry.md).
* **Physical consistency within the model.** The [finite wave calculation](Transfer.md) bounds the difference between the ideal answer and the full classical dynamics below 0.005 for the specified preparations. One construction keeps the initial gravitational data identical across sign choices. The clock and the incoming record are part of those dynamics.
* **Exact versus approximate memory.** For the specified raw readout an exact average of $n$ binary examples requires and can be achieved with $\lceil n/2\rceil$ rotation frequencies. A fixed nonzero error allowance permits a bound independent of history length, with the calibration selected for that length. [Derivation and scope](Merge.md)

## Where reality pushed back

We applied the original rule to ordered laboratory records from [Hensen et al., first Delft experiment](https://doi.org/10.4121/uuid:6e19e9b2-4a2d-40b5-8dd3-a660bf3c0a31). **A simple average scored better.** Working backwards from that failure led to two simultaneous rotations that recover the average exactly on the ideal four-example grid. The same comparison also favored the average in [the second experiment](https://doi.org/10.4121/uuid:53644d31-d862-4f9f-9ad2-0b571874b829).

| Offline test | Predictions | Blank | Original rule | Average, reproduced by two channels |
|---|---:|---:|---:|---:|
| First experiment | 229 | 1.0000 | 0.7850 | 0.7664 |
| Second experiment alone | 268 | 1.0000 | 0.8677 | 0.8349 |

Lower mean squared error is better. Some groups did worse than the blank estimate. Each prediction uses prior pairs, the two settings and one outcome from the new trial to estimate the other. The results concern a retrospective statistical task. They neither explain Bell correlations nor establish that the apparatus realizes our gravitational model. [Full comparison, controls, attribution and reuse conditions](Replay.md)

## Where this stops

The learner has a serious failure. Feed it a constant stream of perfect agreement and its first answer becomes stronger, then weaker, then wrong. Its internal angle keeps turning. After eight agreements the response is neutral and after nine it points in the wrong direction. The ideal rotations also preserve differences between full states. They do not automatically forget an incorrect initial calibration.

The [cost](Cost.md) matters as much as the formula. Along the signal path in one construction, the local clocks after four examples run at roughly $10^{-25}$ of the initial rate. The more accurate version pays even more. Reading such small signals reliably is an open physical problem. The laboratory replay used an external rolling buffer. This travelling record has no automatic reset.

The most consequential unresolved question is whether a **single localized system** can decide which information to retain, let obsolete information leave in physically accounted outgoing degrees of freedom, and keep making useful predictions without consuming an ever-growing clock budget. The present examples supply the code, the teacher, the reference pulses and the initial state. They demonstrate finite supervised association, not autonomous discovery of the code or a conscious observer.

This draft assumes Einstein gravity and a specified comparison field. The universal dynamics, selection of observed matter, emergence of life and subjective experience, and decisive tests of the physical framework remain open. [Earlier synthesis of the wider project](../Whole/README.md)
