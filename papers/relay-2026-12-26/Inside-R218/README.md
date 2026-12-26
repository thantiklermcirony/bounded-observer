# What one field can tell an observer about the rest

**Daniel John Murray · The Bounded Observer · R218 · 26 December 2026 · Research in progress**

[Try the example](index.html) · [Minimum count](Single.md) · [Workable test](Beyond.md) · [Replay](Checks.md)

Suppose you can touch only one part of a world. How much of the rest can you recover by sending signals through it? Can you tell when your account of that world is complete?

**For one family of wave equations, the number of readings needed to learn a two-field law is smaller than the number needed to check that no additional field can change its predictions.** Some larger systems pass every possible test through this channel. The observable law can be complete even when the underlying field count remains undecidable from this channel.

## Start with the example

Two hidden waves have opposite changes to the shapes of their propagation regions. Their combined effect on the first three spatial orders cancels. A fourth spatial moment taken along a diagonal detects them. Looking down either axis misses them completely. Change the hidden waves so only one combination ever participates and the entire extra component disappears from the instrument's record.

[Rotate the measurement](index.html) · [Read the calculation](Example.md)

## How many readings?

| Scalar reports | What the written derivation establishes |
|---|---|
| **21** | In a coupled two-field family, recover both drifts, both spatial forms and three mass and mixing parameters up to the unobservable sign of the coupling. This count is minimal for smooth reports on an open set. |
| **22** | Also certify all future linear responses through that field against arbitrary finite field counts in the larger class. Requires fixed speed and spectral bounds including a positive lower mass bound and a compact nondegenerate candidate range. We prove existence of fixed combining weights. This count is minimal under the regularity and interior hypotheses. |
| **24** | Explicit polynomial integrals implement the same exact test without a known positive lower mass bound. A uniform finite-error estimate uses that bound. This is the version to implement first. |
| **31** | Keeping the extra directional readings separate makes a failure easier to locate. A synthetic three-field example passes 30 of them exactly. |

These are linear integrals over a calibrated finite aperture and time intervals. An integral can encode a real number at ideal precision. The counts do not measure the number of raw samples, bits or physical sensors. All waves start from zero and a supplied observer drives and reads the same field. The enlarged class has constant diagonal wave operators, real symmetric positive mass matrix, finite dimension, a lab time and three spatial coordinates. No common propagation geometry is assumed.

## Papers in dependency order

1. [Twenty-one readings from one accessible field](Windows.md) establishes the inverse experiment and its minimum count.
2. [Three more readings](Beyond.md) tests a larger class using positivity and invariant subspaces. Section 5 explains the 24-report design.
3. [Finite tolerance](Accuracy.md) controls later predictions for bounded bandwidth and duration independently of field count. It includes a counterexample as the lower mass bound disappears.
4. [One additional scalar](Single.md) compresses the three tests under calibrated range restrictions and proves why 21 can be fooled.
5. [The one diagonal](Example.md) gives numerical data and a replayable example.

## Why this came out of the clock question

The preceding clock result required each field to carry its own reply. Does attaching an instrument only to the slower field enforce that restriction? **No.** Coupling can take a signal into the faster field and back. A receiver can detect a return from a remote object before the slower field alone could complete that trip.

6. [Two wave speeds from one field](Front.md) derives the early signal twice. Its leading size is proportional to the coupling squared and to the cube of time since the faster arrival.
7. [A two-way echo](Protocol.md) constructs finite source and receiver regions, a remote sign and an actual return through the equations. An optional extension adds moving matter and recoil. Source and detector hardware remain supplied.
8. [What weak coupling costs](Limit.md) bounds even adaptive readings with finite gain and forcing. At fixed duration the advantage over guessing can collapse as fast as the square of the coupling or faster.

## What remains open

The clock theorem keeps its independent-path premise. Coupling only to one field at the apparatus cannot justify it. The new result explains how to test a particular linear response law, conditional on a source, sensors, calibration and an equation family. A world containing its own measuring apparatus would have to supply those resources and meet the precision demands. We have neither derived this family from boundedness nor shown that it governs nature.

The [verification record](Checks.md) distinguishes generated numerical examples and 22 partial Lean statements from the main analytical proofs. The measurement count and the number of Lean statements are unrelated. No physical observation or independent peer review is claimed.
