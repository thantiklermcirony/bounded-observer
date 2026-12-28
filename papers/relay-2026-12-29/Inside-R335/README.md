# What three observers can tell from the order of their readings

**Daniel John Murray · Bounded Observer · R335 · 28 December 2026 · Local research draft**

[Try the experiment](index.html) · [Read the full programme overview](Overview.md) · [Follow the proof](Deadline.md) · [Check the files](Checks.md)

Imagine three people who can see just one number each. At an agreed moment they send those numbers to a recorder who keeps only their order. Can the recorder tell whether the instruments were working together after the settings were chosen?

**Sometimes even this spare record rules out every isolated quantum explanation in the specified model.** What matters is when the recorder looks, which settings the instruments could have known, and which records are kept together.

## A concrete result in twelve ticks

[Open the demonstration](index.html), expand **When does a separate explanation fail?** and select 4, 5, 11 and 12. Each button runs the same feedback mechanism twice with opposite arrangements of the dials. The mechanism exchanges signals from the start.

| When we read the device | Who can imitate all its rankings using only local settings? |
|---|---|
| Before feedback through tick 4 | Three isolated sites using shared random instructions. |
| Ticks 5 through 11 | Shared random instructions fail. A quantum pair and shared randomness suffice. |
| Tick 12 and every later tick | Even arbitrary shared quantum states fail under the isolation and scalar readout assumptions. |

This [classification](Deadline.md) holds throughout a range of large-to-small ratios from 1,500 to 1,600 with a specified launch. We found this range by exploring the model. The result at ratio 512 still has one undecided tick. We are comparing exact probability distributions across repeated trials. A single observed order cannot identify a mechanism.

## What made the result possible

1. **Find what isolated sites can do.** In six comparisons of mixed settings shared random instructions win at most 83.33% of the time. A [Bell pair](BellPair.md) can reach 90.24%. The [cycle of six comparisons](Cycle.md) and [consistency of the remaining orders](Anchor.md) give a quantum upper bound of 93.1424% including ties. The true maximum lies between the construction and the bound. Unchanged remote pair statistics alone permit a [perfect score](Seven.md).
2. **Keep the calibration fixed.** The angular family assigns middle probabilities by triangle angles, with pair lengths squared $a^2+b^2+2Iab$. If the instruments know the two possible scales in advance, every pair admits a quantum implementation exactly for $0\le I\le1/\sqrt2$. If one fixed source and three local rules must work at every positive triple, the [exact boundary falls to one half](Scales.md). A [proposed extension](Information.md) examines the cost of manufacturing a fresh apparatus for every finite list.
3. **Build a mechanism that can cross the bound.** [Three channels exchanging a common signal](Motion.md) generate the tangent angular law from scalar gains. No target probabilities are required by the update. One phase per port and coherent addition select $I=1$ under the common-coefficient assumption. A different coupling can give a different law.
4. **Use time to test it.** A mechanism making two updates per tick has the same initial and final rankings as one making a single update. Intermediate records distinguish them. The [timing test](Deadline.md) predicts a reversed pair of rates from the middle probabilities alone.
5. **Check what the boundary count misses.** A [single edge flip and successive refinements](Edges.md) preserve a square bound on every disk, yet force an unbounded range of calibrated sizes.

These are mathematical results and simulations. We have neither built a physical apparatus nor established that nature uses this feedback rule. The limits on isolated instruments are consistent with ordinary quantum mechanics. The construction uses communication, an internal phase plane, a clock and calibrated gains. Explaining those resources inside one physical theory remains central to the programme.
