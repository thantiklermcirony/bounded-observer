[All studies](../../ORDER.md) · [Original source](../../collection/Finite-Memory/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html)

# What a bounded observer pays for a reliable bit

**Bounded Observer · Chapter 15 · 21 December 2026 · Ongoing research**

[Compare three readers](../../collection/Finite-Memory/index.html) · [Main result](Threshold.md) · [Reproduce](Checks.md) · [Previous chapter](../Live-Relay/README.md)

The last experiment sent light through a model universe and let that light change the geometry. This time the observer must keep a usable answer. How much space must remain available to tell two messages apart?

**The decisive detail is what the reader tries to measure.** A qubit that turns by an angle proportional to the received field is sensitive to small fluctuations even when the message is already clear. A qubit that stops turning once the sign is clear can tolerate those fluctuations. It also disturbs the field differently. Counting the reader's outgoing radiation changes which designs pass.

## One question, three readers

The sender chooses plus or minus with equal probability. The receiver gets one closed pulse train. The beam must retain at least half its initial transverse circumference at a fixed deadline. Use the same signal family, optical budget and timing, allowing each design its own signal amplitude and control. In units of $4\pi G_{\rm N}\hbar$ with light speed one, here is the initial transverse area for **99.9% success**.

| Reader | Area | What the number means |
|---|---:|---|
| [Linear qubit](Meter.md) | at least 2,105 | Lower bound for every allowed timing profile and coupling of this design |
| [Qubit responding to the sign](Threshold.md) | about 33.48 | Constructed example assuming coherent access to the whole interval |
| [Sequential pointer](Pointer.md) | about 59.17 | Constructed example using a continuous pointer, a short delay and a final sign test |
| Any decision based on the same single quadrature | at least 32.69 to rounding | The optical and Gaussian bounds combined |

These are mathematical and simulated comparisons. The area is the cross-section of a model beam. It is neither the surface of the reader nor a measured universal limit on memory. A quadrature here means one weighted sum of the arriving field.

Write $\epsilon$ for the allowed error and $\mathcal A$ for area in the units above. As the error tends to zero, the minimum for the linear qubit satisfies $\epsilon\mathcal A\to2.11144$ approximately. The larger class of decisions based on the same quadrature admits the sharper law $\mathcal A/\log(1/\epsilon)\to6.84588$ approximately. Even granting access to all the input modes, no reader can do better than logarithmic growth in order for the given pair of coherent inputs and preparation budget. The exact coefficient for that broader problem is unknown. [Threshold](Threshold.md) gives both the lower bound and the constructions.

## How the pieces fit

| Question | Result |
|---|---|
| How strong can a signal be if its return also gravitates? | [Cycle](Cycle.md) proves a sharp optimum for multiple windows, with a quantitative bound on deviations from the optimal waveform. |
| Could a late reader see something when the local field has vanished? | [Route](Route.md) computes the phase and travel time on a compact transverse circle. It treats the charge as a test probe. |
| Can a strong information measure still leave no usable sign? | [Ceiling](Ceiling.md) gives a peak-focusing threshold in one example and proves that the sign advantage vanishes at the unrestricted thin-pulse optimum. |
| How much energy must a local reader leave behind? | [Local](Local.md) proves a lower bound for an apparatus-only decision with one untouched exterior interval. A qubit reaches the required energy order. |
| Can a physical system retain the sign after the collision? | [Material](Material.md) gives conservation on timelike material lines after the gate. The collision result is local. A separate homogeneous branch with a prepared field gives unlimited proper storage time. |
| What failed? | Ignoring the linear reader's radiation misses the required radius. A sharper threshold can increase the total cost. Omitting the clock's response in the material model breaks a gravitational constraint. All three controls are retained. |
| What was checked? | [Verification guide](Checks.md), [Lean statements](../../collection/Finite-Memory/Stored.lean) and [axiom report](../../collection/Finite-Memory/Stored-log.txt). |

## What this says about a theory of nature

The useful distinction is between a restriction imposed by an instrument and one that survives changing the instrument. A claim that a bit always costs inverse error fails here. A weaker restriction survives every reader granted the specified inputs and preparation budget. It follows from a quantum overlap and a geometric constraint taken together.

The calculation assumes Einstein focusing, the Maxwell field, a quantum vacuum, topology, and an optical stress prescription. The spatial coordinates on the transverse torus are a model choice. The argument neither selects these laws from boundedness alone nor establishes that Euclidean geometry is generally mistaken. No particle spectrum, coupling constants, biological emergence or subjective experience follow from this result.

**Next discriminating question.** Can a device with fixed finite internal dimension, one chronological pass, a physical clock and a specified limit on delayed field storage attain logarithmic cost while paying for the control system in the same spacetime? The whole-interval qubit and the continuous pointer each relax a different part of that demand. A model satisfying it, or a lower bound excluding it, would distinguish internal memory from hidden access to a second system.

No empirical confirmation, claim of priority or complete theory of nature is asserted.
