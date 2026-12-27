# What can a small boundary hide?

**Daniel John Murray · The Bounded Observer · R260 · 27 December 2026 UTC · Ongoing research**

[Try the two experiments](index.html) · [Reproduce the checks](Checks.md) · [Lean source](Record.lean)

Imagine a long row of rooms behind a small entrance. The size of the entrance alone does not tell you how many rooms lie behind it. Now ask what has to hold the row up, what an observer can read, and whether there is time to send that reading outside. Those questions put different limits on the same picture.

R259 counted how much information could be hidden from a specified receiver. Here we ask when gravity actually constrains the physical arrangement. We assume classical spherical Einstein gravity in the geometric calculations. This is a test of an application of the programme. The observer axioms have yet to select those field equations.

## Three results to read first

1. **Held in place.** [A simultaneous support bound](Support.md) covers a spherical stack of loads whose radial supports end on one physically restricted outer shell. Increasing the proper length forces the squared radius to grow by at least $9/40$ of the increase in squared height. A load bound survives in a second geometry constructed with the support mass removed. Actual release requires a separate energy balance.
2. **Allowed to fall.** [A family of hidden interiors](Hidden.md) has the same exterior mass for arbitrarily many cells. With twelve cells there are 2,048 different interior profiles and a single common outer cell. Even light cannot carry a new reading across that last cell before the surface crosses the horizon. The initial state already contains a long, highly redshifted region. We have yet to show how to build one from dilute matter.
3. **Checked by clocks.** [The four-station test](Echo.md) converts three echo delays, four relative clock readings and four sphere sizes into a lower bound on a weighted pressure integral. A positive answer rules out purely radial support there under the stated equations. In a simulated charged geometry the bound stays positive with finite errors. This is an internal check using generated data.

## What is being counted?

| Proposed inference | Conclusion under the inputs here |
|---|---|
| A packet lowered gently always adds at least $\pi$ to area divided by four | Fails in the exact test prescription. The sharp uniform floor is about 2.728 under its size conditions. [Derivation](Packets.md) |
| Radially separated layers always have a large mass cost | The bound weakens as proper mass approaches half the layer width. A prepared family shows why. [Layers](Packets.md) |
| A single charge costs enough, so a pair must cost twice as much | Fails for an attractive quantum dimer. A sector test identifies the missing hypothesis. [Binding](Binding.md) |
| A static stack of $N$ packets has a linear cost | At least $9\pi N/20$ in the specified mass comparison if their joint capped height moment is at least $N/2$. [Support](Support.md) |
| Many ideal profiles imply as many independent quantum records | Open. Resolution, physical preparation, detector disturbance and accessibility are separate. [Hidden](Hidden.md) |

## What would decide the next step?

A physical claim about a shrinking boundary needs a specified history, a receiver, and a count of distinguishable states in their control. The calculations show why a count of particles or the exterior mass by itself cannot supply all three. An immediate test is to allow transverse stresses within the supporting apparatus and ask whether the four-station data still enforce a finite length bound. A separate test is whether preparation from an initially dilute state already excludes the hidden profiles.

[Verification scope and source files](Checks.md) · [Inventory](SHA256SUMS.txt)
