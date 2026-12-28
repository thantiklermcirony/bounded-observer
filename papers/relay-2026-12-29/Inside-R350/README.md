# Two bits predict a change to a whole network

**Daniel John Murray · Bounded Observer · R350 · 29 December 2026 · Ongoing research**

[Try all 20 markings](index.html) · [Six-page paper](Echo.pdf) · [Read the proof](Echo.md) · [Programme overview](Overview.md) · [Checks](Checks.md)

Four sites have six links. Someone marks three of them. You can send a signal through one marked bond and flip signs on the marks. You do not know how the marked bonds meet. Can you predict a property of the whole network **before anyone changes its weights**?

In this model the answer fits into two bits. Double the marked weights and the sum of the products of weights over all spanning trees will change from 16 to one of the following values.

| Marked bonds | First bit | Second bit | Predicted sum |
|---|---:|---:|---:|
| Triangle | 1 | 0 | 49 |
| Star | 0 | 1 | 50 |
| Path | 1 | 1 | 51 |

The same circuit handles all 20 possible markings. It returns the signal to its starting bond after 108 ticks and leaves the bits available. The [direct calculation](shape.py) compares each returned code to a separate enumeration of the trees. [All 480 ideal runs agreed](shape.txt). The display calculates the compressed formulas. Reading the diagnostic bars during the actual coherent sequence would change the experiment.

## What made the difference

At the selected time a star sends a signal back with one sign and a triangle with the opposite sign. Looking at the bond alone gives the same certain return. One vertex can supply a reference that moves according to the same dynamics. To use it the observer needs an extra operation mixing that bond and the vertex coherently. If only stars and triangles are possible, the observer has the answer at tick nine. Paths spoil that shortcut. Two longer comparisons remove the restriction.

- [R349](../Inside-R349/Port.md) asks what return probabilities at one opening determine. Its [network inverse](../Inside-R349/Local.md) adds sign changes elsewhere.
- [The R349 supplement](../Tally-R349/Answer.md) proves why bond signs and quarter turns alone cannot perfectly separate a star and a triangle in one final return test. It gives an exact test using an extra calibrated phase. A [second solution](../Tally-R349/README.md) stores a statistical total.
- [R350](Echo.md) uses one vertex inside the network instead of choosing a phase to match the port probability. The controlled bond-to-vertex mixing is new. It lies outside the earlier impossibility proof.

## Scope

The model assumes a particular finite wave generator, known half period, coherent mixing, addressable signs, a prepared launch, a sequencer and two blank bits. Only four sites work for the exact opposite scalar returns of the particular complete-graph schedule proved in section 6. That is a statement about this family of networks and this schedule. It does not select the dimension of physical space.

The next question is whether the same interactions that propagate the signal can supply the mixer, timing and available memory, with all their physical costs included. [Review what the project still needs](Overview.md).
