# R196 · The first exit for a moving clock

**Daniel John Murray · The Bounded Observer · Main physics · 26 December 2026 · Ongoing research**

[Interactive calculation](index.html) · [Main paper](Transport.md) · [Combined formal result](Transport.lean) · [How to check it](Checks.md)

If clocks are made of different kinds of matter, why should they agree about the fastest speed? Imagine one clock can outrun another. Giving some of its momentum to the slower material might save enough energy to create two new particles. Does that inevitably disturb the clock?

**Sometimes the clock can hide.** We built an exact example which carries a clock, passes another moving device and gives it a message despite cheaper alternatives. The outgoing waves cancel. This rules out an inference from persistence and communication alone.

**Sometimes it cannot hide.** A whole curve of possible exits can make that cancellation impossible. We prove this for finitely many displaced copies of a common nonvanishing source, including repeated scattering among those profiles. A separate test uses a clock adjustment. In the stated class, sharp readings linked this way across species at arbitrarily high momenta force a common limiting speed and drift. That implication fits the earlier reconstruction of spatial geometry from waves.

**One place to see the difference.** Open the [interactive calculation](index.html) at momentum 1.8. Splitting the momentum equally would keep the channel closed. Let the outgoing particles share it optimally and the channel is already open. The exact first opening in that example is 1.723064542. These numbers belong to a model with chosen units and speeds.

## Read in this order

| Question | Result |
|---|---|
| [How does a sharp clock constrain different kinds of matter?](Transport.md) | Two alternative routes to a common speed, the finite inequality and a worked comparison. |
| [Where does the first exit open?](Opening.md) | Exact threshold for unequal rest energies, including visibility at the edge in one dimension. |
| [Can a clock keep working anyway?](Carrier.md) | Protected quantum motion and an autonomous exchange with a moving target. |
| [What distinguishes two local arrangements?](Range.md) | With equal coupling, moving an emission site changes whether destructive interference can hide the line. |
| [Can an entire curve cancel?](Shell.md) | A single reading suffices in one continuum class. A compactly supported derivative source defeats a wider claim. |
| [What can a clock adjustment establish?](Window.md) | Spectral gap criterion, finite sweep bound and exact probe count for a finite visible environment. |
| [What if the rest changes too?](Drift.md) | A necessary bound from one reference reading and an exact decision for unrestricted changes within two norm bounds. |
| [What can we compare with measurements?](Bench.md) | A reconstruction from a published superconducting circuit. The measured shift checks scale only. |
| [Does the failure require quantum interference?](Protection.md) | Two classical moving walls retain a readable order above the energy minimum. |
| [Does radiation erase the message?](Signal.md) | A receiver can recover a bit after large recoil. Phase information is more fragile in a specified alternative encoding. |
| [Could a work limit force the earlier minimum?](Access.md) | A conditional construction including a battery, a compensator, a finite time window and a weak-link failure. |

## What changed since R195

R195 allowed the clock energy to approach a minimum on an unbounded sequence of momenta. That assumption was enough to align different species. Here the minimum premise can be replaced by actual restrictions on the interaction and on the spectral reading. The underlying positive coherent dynamics, gapped free dispersion, common momentum calibration, availability of the relevant channels, graph connectivity and sufficiently persistent **sharp** readings still carry physical content.

The strongest remaining question is whether a real material clock can have the special cancellations that our counterexamples need, across momenta and under the operations required to build and read it. The next test should constrain those operations using the same conserved current that supplies the interaction. Neither calling a source local nor declaring a record reliable resolves it.

This package gives a conditional step toward common matter geometry. It supplies no full derivation of physical dynamics or gravity, and no experimental confirmation of the programme. The [verification record](Checks.md) separates formal statements, analytical proofs, numerical replays and plotted data.
