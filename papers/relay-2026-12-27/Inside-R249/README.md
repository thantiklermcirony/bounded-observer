# From one site to one readable memory

**Daniel John Murray · Bounded Observer · R249 · 27 December 2026 UTC · Research draft for independent review**

[Try the device](index.html) · [Read the construction](Apparatus.md) · [Main theorem](Deadline.md) · [Run the checks](Checks.md)

Imagine a messenger that spreads across a wide front, travels on two possible routes, then gathers itself back into a single receiving station. Nobody switches the gates as it goes. The messenger's position is also the clock. If the reading succeeds, an unknown qubit reaches one local memory with its correlations intact. Otherwise that memory is blank.

## What changed since R248?

In the earlier experiment the signal started wide, advanced by externally counted ticks and finished across an entire region. This model starts at one site, evolves continuously under a fixed Hamiltonian and leaves the answer at one site for a specified interval. We count the space and the additional time this requires.

**In the 256-step example any one inspection from time 336 through 577 gives at least 99.2657% probability of an intact message.** That statement covers the entire interval between the samples. It is a conditional mathematical guarantee. No device was built.

| Question | Answer within the model |
|---|---|
| [Who runs the clock?](Clock.md) | The carrier moves along a finite path, including backward hops. Two entrance couplings control how closely its arrival follows the earliest useful front. |
| [How fast can a record be read?](Deadline.md) | At fixed reliability between zero and one, the extra time over the leading propagation time grows as the square root of the number of flight layers. Splitting it evenly between preparation and collection is asymptotically optimal for the unwrapped flight. |
| [How was the 99% claim checked?](Finite.md) | An integer enclosure controls the whole time interval. Independent smaller simulations evolve the receiver and half of an entangled pair directly. |
| [How much machinery is hidden in the example?](Space.md) | The original layout has over 232 million possible positions. Changing the transverse boundaries allows a layout with under 140 million at over 99% reliability. In the stated class at least 128.8 million are necessary. |
| [Can the same machine reset?](Clock.md) | A second, slower choice of clock returns the uninspected machine exactly. It erases the destination record when it returns the message. |

## Why this matters for the programme

Successful transport at a fast front can survive local preparation and local readout. The observer pays for those abilities through the width of the apparatus, its calibration, the time allowed and which histories it must keep distinct. A stable fast body has yet to follow from the communication result.

The local law is specified by hand, including an array, a continuous time parameter, phase relations, spatially programmed couplings and a single initial excitation. It allows a fast path and slower escaping paths. It establishes that these particular operational requirements leave room for different routes. The fastest speed of our universe, the origin of the local law and the ability to manufacture these instruments within that law all remain open.

**The next physical question** is whether an initially blank finite device can be prepared and used repeatedly when the escaping histories can return. The current lower bound keeps them distinct. Any alternative must specify the dynamics of those returns and what survives a second use.

[Sixteen formal steps](Record.lean) · [Formal and numerical scope](Checks.md) · [Inventory](SHA256SUMS.txt)