# R263 · What survives a meeting?

**Daniel John Murray · Bounded Observer · Local research edition · 27 December 2026 UTC**

[Open the interactive demonstration](index.html) · [Proof](Meet.md) · [Interpretation and tests](Readout.md) · [Replay instructions](Checks.md)

## The question

A receiver in R262 knew where to be on every tick. Can two waves make a record if neither of them has been told where to go?

In a one-dimensional quantum walk, yes. Give each wave its own reversible dynamics. When they first meet, exchange the pair for a local tag. The likelihood of leaving a tag depends on their speeds through **the difference in rapidity**. This is the velocity coordinate used in special relativity. It comes out of a ratio between the incoming flux and the amount of the wave in the one channel that can write the tag.

Change both speed labels in a way that preserves every such comparison. The allowed relabellings are precisely the one-dimensional velocity boosts on the comparison domain. Ask whether those same transformations preserve the full speed range of a fixed walk. Only the identity survives. This separates a symmetry in what is recorded from a symmetry of the physics making the record.

## Read in order

1. [Where two freely moving waves first make a record](Meet.md) derives the joint time and place distribution, the collection threshold for every input polarization and the role of unequal wave settings.
2. [What a first record reveals about motion](Readout.md) reverses the launch order, recovers the free velocity law outside a known strip and identifies the symmetry and its limit. The [entangled calculation](reverse.txt) and [packet control](packets.txt) are simulations.
3. [Who stores the first encounter?](Archive.md) builds an autonomous reversible finite detector and proves its local storage cost in the specified architecture. Too little memory releases the pair.
4. [How wide must a freely moving clock be?](Clock.md) bounds both endpoint localization and mean coverage. A marker made of the same free waves spreads. [A moving receiver with no timed switches](Head.md) shows what an extra guided control can do and where its records expire.
5. [Formal source](Record.lean), [dependency reports](Record-log.txt), [checks](Checks.md) and [inventory](SHA256SUMS.txt) separate the machine-checked algebra from the analytic proofs and numerical evidence.

## What this settles

The two-body model has a calculable response without prescribing the receiver trajectory. Its records contain enough information to test a distribution of relative motion. The calculation assumes a homogeneous line, quantum evolution, a shared tick, same-parity launches, independent motion before contact and blank, distinguishable outputs. It leaves open why the same material should supply the motion, timing, memory and coupling. A finite device needs a resource budget and an inspection time.

R225 asked when an exactly silent region in a smooth continuum has a quadratic boundary. R263 begins with a discrete line and permits substantial differences between an available path, appreciable probability and recorded information. It gives no derivation of the continuum hypotheses of R225 or of a universal spacetime. The empirical tests are proposals. This research remains open to outside review.
