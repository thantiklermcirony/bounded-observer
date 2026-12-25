[All studies](../README.md) · [Original source](../../../papers/signal-2026-12-25/Inside-R129/README.md) · [Interactive collection](https://thantiklermcirony.github.io/bounded-observer/records.html#signal)

# R129 · How much can one visible line reveal?

**Daniel John Murray · Bounded Observer · 25 December 2026 · Working research edition**

[Offline experiment](https://thantiklermcirony.github.io/bounded-observer/records/Inside-R129/index.html) · [Proofs and replay](Checks.md)

A limited observer can sometimes infer an entire system from one moving energy. The decisive assumptions are which components can affect the probe, which changes can be repeated and how precisely differences can be measured.

## 1. The strongest result

Touch one end of a hidden chain and vary the strength of that touch in known proportions. Track a single energy. The gain of the control and the length of the chain can both be unknown.

| What the observer knows before changing the load | Exact positive settings needed for an $n$-site chain |
|---|---:|
| The starting line is the highest | $2n$ |
| The starting line moves inside a verified gap, with higher energies possible | $2n+1$ |

These counts assume a rank-one probe, a positive common gain, a known initial energy and an irreducible real nearest-neighbour chain with positive couplings. They are sharp against longer chains when no size cap is imposed. For general operators the same data identify the part accessible to the probe, up to a change of basis. The [top-line proof](Edge/README.md), [local-gap extension](Edge/Gap.md) and [Lean formalization](Edge/Lean.md) give the conditions.

The [example](../../../papers/signal-2026-12-25/Inside-R129/Edge/check.txt) recovers three sites and two energies outside the observed band. A six-site rival matches the first five shifts exactly. Its sixth prediction differs by only about $1.7\cdot10^{-7}$. A seventh setting defeats a different rival with a level above the gap. Finite precision cannot bound the total invisible weight without additional assumptions.

## 2. A second route to the square-root test

The earlier comparison could be imitated if a weak calibration stopped tracking the strong load. Here the observer reads a ratio of occupancies instead. No weak replica of a source is used.

1. The [stationary four-light device](Meter/README.md) marks two regions. Its [propagation estimate](Meter/Proof.md) covers reflections and the boundary conditions, with a common launch at the unloaded end.
2. The [inversion and synthetic experiment](Readout/README.md) allow imperfect unknown reporting. Before combining two switches, the square root predicts a normalized reciprocal from 1.938630 to 2.062525. A logarithmic response predicts 2.069763 to 2.224669. The simulated combined reading lies between 1.939865 and 2.061974. A shared dropout can counterfeit the occupancy ratio exactly.
3. A [finite clock-shift test](Clock/README.md) recovers the same ratio without the lights. It needs access to individual energy ranks and repeatable scalar controls. Resolving the ranks may be harder than measuring the shifts.
4. An [alternative six-reading theorem](Cube/README.md) identifies a positive inverse-power exponent with an unknown offset of the specified form. It requires three repeated uses of a switch, known phase orientation and a common calibration. A changing step defeats it.

A response test can distinguish functional forms within a model. The [kinetic rival](Rival/README.md) explains why this still does not fix universal dynamics. It preserves all observed stationary histories on a prescribed finite menu while changing the operator. A new signed load can separate that particular rival. A separate inverse test counts hidden levels from several visible lines in one experiment. These are different access assumptions from the endpoint theorem.

## 3. IDA · What if the goal changes?

In the [voluntary-goal comparison](Intent/README.md) the reported success rate among people still wanting to return rises from 9/16 to 11/16. The very same observations permit a loss of 1/6 or a gain of 1/2 among those who would keep their original goal either way. The paper proves a sharp criterion, gives a case where a pre-assignment observation resolves the sign, and shows how missing outcomes remove the guarantee. No human measurements were used.

## What is still missing

The chain result reconstructs dynamics under a specified coupling law. The four-light construction prescribes the gravitational and quantum dynamics and then tests what an internal reader could infer. A bridge between them would require an internally realizable single-channel probe, a justified energy gap or bound and a finite precision budget. A recurrence derived from a spectral measure does not by itself identify physical space, particle content or a fundamental kinetic law. The behavioural result has separate evidence requirements.
