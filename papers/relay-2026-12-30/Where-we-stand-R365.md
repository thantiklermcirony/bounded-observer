# Can an observer discover distance by asking a question?

**Daniel John Murray · Local research overview through R365 · 29 December 2026**

[Read the new paper](Draft-R365/Distance.pdf) · [Try the comparison](Draft-R365/index.html) · [Proof guide](Draft-R365/README.md) · [Reproduction record](R365-replay.txt) · [Full programme through the previous study](Where-we-stand-R364.md) · [Public edition through R362](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/docs/programme-overview.md)

## The idea in human terms

Two clocks agree every morning. That tells us almost nothing about whether they still communicate. Give one of them a new bit of information the other could not have known and see when and how the other can report it.

In the small world studied here the answer can be precise. A perfect message needs a minimum interaction across each boundary. If every link costs the same and the interactions can be timed separately, the minimum total charge measures the number of links on a shortest route. An observer could define this distance without drawing axes or assuming a Euclidean ruler.

There is a second route to distance. With a fixed generator, identified qubits and fast local controls, compare the earliest effect of changing a bit on a remote reading. For sufficiently small times the best possible signal scales as time to the power of the number of links. At one link the leading scale is linear, at two quadratic, at three cubic. The coefficient depends on the apparatus. A passive measurement can stay completely silent on a genuinely connected system. Page 7 of the paper gives the argument and page 8 gives an example.

## What was actually settled

| Question | Result | Essential condition |
|---|---|---|
| Could the two dials just be following an old script? | [A fresh local intervention](Draft-R365/Challenge.md) defeats a disconnected printer. With a fair fresh bit, a disconnected device gets 32 consecutive answers right with probability at most one in 4,294,967,296. | Freshness must hold for the joint state of the entire receiving apparatus, conditional on the preceding history. |
| How much contact is enough? | Through one relay, a perfect bit costs π/2 with timed control and π/√2 with [one constant generator](Draft-R365/ConstantRelay.md). | Cost means the sum of integrated interaction norms in units of ℏ. Free local actions and prior entanglement are allowed. A direct channel changes the problem. |
| Can the clock supply the control internally? | [An explicit finite relay](Draft-R365/Switch.md) approaches the unequal-strength switched limit. A finite constant device cannot attain that limit on a specified open range of durations. | The local clock's bandwidth and initialization must be supplied. The approximation uses larger resources as precision grows. |
| Is reading between ticks free? | [The subdivision theorem](Draft-R365/Resolution.md) forces at least eight dimensions for four cycling labels if a halfway reading must always preserve the original answer. Repeated halving doubles the minimum each time. | Identical reversible substeps, sharp readings, perfect cyclic advance on every input and no disturbance of that advance by inserted readings. |
| Can a global energy minimum guarantee that a mass is visible? | [A counterexample](Draft-R365/Boundary.md) hides a source throughout an arbitrarily large interior with bounded total excess. | A further local energy or boundary law is needed to guarantee visibility by this route. |

The four-dimensional halfway example has an especially simple check. If the device always advances correctly when left alone, reading it halfway through reduces its success to exactly 37.5%. This is a prediction in a defined finite model. It is not a general claim about time, human attention or reality changing when someone looks at it.

## What would count as evidence?

The [128-trial design](Draft-R365/Test.md) specifies hardware constraints, a cutoff, an error allowance and the result that would challenge one explanation. Its cutoff of 124 correct is meaningful only with independent information about the generator, cost and timing. The calculations are synthetic. No such hardware test has taken place. The programme still needs a result that selects between physical descriptions which differ under operations actually available in nature.

The [31 Lean declarations](Draft-R365/README.md) cover parts of the proof, including a conditional comparison theorem. The operator arguments linking the chosen model to these statements and the complete optimality proofs are written mathematics. The work is awaiting independent review. These counts are separate from all earlier proof registers.

## What remains central to a theory of everything?

The [founding comparison law](https://github.com/thantiklermcirony/bounded-observer/blob/15f96dfe326a6c7d63c5ea7a9b3cbd4dfca117fe/papers/one-law-2026-12-17/THE_ONE_LAW.md) supplies a route to finite matrices. [R363](Draft-R363/Boundaries.md) identifies when specified controls can belong to separate parts. [R364](Draft-R364/Interaction.md) constrains the dynamics of those parts from one ordered record. R365 now connects a fresh intervention to the cost and distance of communication.

What remains supplied is crucial. We name the local parts and give the observer access to them. We choose a Hamiltonian or a class of allowed interactions. The new distance theorem does not show why there are three large spatial dimensions, a universal propagation speed or a common spacetime for every probe. The model does not select matter, fundamental constants, gravity, cosmic history, the origin of living observers or the nature of subjective experience.

**The next decisive question is whether the inferred distance survives when control is restricted to operations the participating observers can build and verify themselves.** If two physically different networks still agree on every internally available comparison, the framework must identify what they share and which extra operation would reveal the difference. That is the route from a useful model of observation to a claim about the world.
