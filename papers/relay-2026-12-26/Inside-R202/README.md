# R202 · When can a hidden reaction be detected?

**Daniel John Murray · The Bounded Observer · 26 December 2026 · Research in progress**

[Try the detector](index.html) · [Main argument](Opening.md) · [Combined Lean proof](Joint.lean) · [Checks and limits](Checks.md)

When two new particles can first be produced, older reactions may slow down. The total signal can look practically unchanged. Can the threshold still tell us how energy and momentum fit together?

**Yes, under a precise condition on the dynamics and the measurements.** The result concerns a family of alternative laws that passed the earlier observer comparisons. It explains when a physical signal can rule those alternatives out, including cases where radiation fills the region below the threshold.

## Three results to inspect

1. **The signal can move to the other side.** In [the example](index.html), just above threshold the gain of the new channel offsets almost exactly the loss in the old one. Just below threshold the total bends sharply. [The general argument](Opening.md) compares both sides without assuming a particular shape for this bend.
2. **More than half is enough in a reciprocal system.** Count the independent ways the sources excite the opening. If this number exceeds half the independent new loss directions, the response cannot hide the change under the stated conditions. The count is a matrix rank. [The theorem](Rank.md) specifies how it relates to measurements.
3. **Exactly half can fail completely.** In [a reversible model](Hidden.md) a source feeds two new channels, yet its entire response is identical to that of a simpler system without them. Measuring this same source for longer cannot resolve the ambiguity. An independent source can.

## How this bears on the framework

R200 found directional modifications of the ordinary energy law that survive comparisons of velocity records and elastic collisions. R201 showed that if an ordinary pair threshold can be identified, these modifications cannot cancel between the two particles. R202 asks what forces the required threshold even when it lies inside a continuum.

Suppose the minimum energy $B(k)$ to produce the pair at total momentum $k$ gives a varying value of $B(k)^2-|k|^2$. An observer comparing settings with the same invariant mass could cross the opening by changing momentum. The assumed local field spectrum requires an analytic signal along almost every such comparison. Under the response and access conditions, opening a channel forces a failure of that analyticity. Both requirements can hold together only if the value is constant. The resulting energy is $B(k)=\sqrt{m^2+|k|^2}$. R201's positive average then fixes each participating particle's law up to the permitted origins and scales.

One input describes what a local field can record. The other describes a coupled system where a new physical channel opens. A full application must show that the **same instrument and system** realize both.

## Reading order

| Question | Read |
|---|---|
| How does a coupled system force a threshold to show itself? | [Opening](Opening.md) and [Loop.lean](Loop.lean) |
| Which measurements suffice? | [Rank](Rank.md) and [Ports.lean](Ports.lean) |
| What defeats an incomplete observer? | [Hidden channels](Hidden.md) |
| How precise must four readings be in one worked model? | [Finite bands](Bands.md) |
| What if electric attraction creates many levels close together? | [Coulomb response](Coulomb.md) |
| What do published measurements show? | [Two CMD-3 studies](Signals.md) |
| How do the joint result and the individual laws connect? | [Opening §4](Opening.md), [Joint.lean](Joint.lean) and [Average.lean](Average.lean) |
| How can the calculations be checked? | [Reproduction guide](Checks.md) |

The experimental papers document channel changes. Their scans do not supply the inclusive fixed-mass comparison. The counterexamples, finite-band curves and matrix tests are mathematical models. The formal checks use explicit hypotheses about analyticity, limits, kinematics and the possible constituent laws. Neither finite memory alone nor these tests selects the particle content, masses, forces or gravitational dynamics of our universe.
