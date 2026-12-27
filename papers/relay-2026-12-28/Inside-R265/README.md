# Which clock does a record keep?

**Daniel John Murray · The Bounded Observer · R265 · 27 December 2026 UTC**

[Interactive experiments](index.html) · [Two-tick theorem](Clock.md) · [Long-distance theorem](Phase.md) · [Reproduce](Checks.md)

Two signals arrive at a receiver. A separate apparatus takes over their memory until inspection. If the meeting time is missing, can the receiver repair the state anyway?

In this model the answer is equivalent to one consistency condition. Every direction of motion must advance each internal state in the same way, up to an overall phase. Once the memory takes over, it must continue that joint update in its own writing basis. A successful two-tick test then guarantees perfect recovery on every later path. A second route, starting with long-distance wave propagation, gives the same condition within its domain.

Here “recover” means restoring an arbitrary quantum state, including its correlations with an inaccessible reference. An ordinary arrival counter cannot certify that.

## The two ways in

| What is accessible | Result | Read |
|---|---|---|
| Counts at specified sites and times | A bright arrival and two intended cancellations test local transport. A circuit of a ring adds a global ambiguity. | [Traffic](Traffic.md) |
| Small local errors | The full amplitude error after aligning frames has a quadratic bound. | [Stability](Stability.md) |
| The stored label and the fact of a hit | Three histories in two ticks suffice to test the common update for stationary links. A finite accuracy estimate is included. | [Clock](Clock.md) |
| A fixed number of messages per hit | The set of possible remaining rotations determines when exact recovery is possible. Its dimension sets the high-accuracy cost in the distance limit. | [Phase](Phase.md) |
| One rotation axis | One timing bit guarantees at least 81.83% conditional Bell recovery. Two give at least 95.01%. | [Readout](Readout.md) |
| Seven old qubits from a specified state | Losing timing information can reverse which delivery scheme is better. Ten physical qubits protect seven arbitrary qubits against a shared unknown phase. | [Sectors](Sectors.md) |

## Why this changes the earlier comparison

R263 calculates where two freely moving waves first meet. Its [spectral proof](Meet.md) and [finite detector](Archive.md) are included. R264 assumed that successful delivery carries the same quantum state regardless of arrival time. R265 isolates the physical requirement behind that assumption.

Take a delivery probability of $8/9$ for each piece. The entries are approximate Bell probabilities for the fixed R264 state, including failures. The change between rows leaves the arrival statistics within each column untouched.

| Clock arrangement | Separate deliveries | One shared delivery |
|---|---:|---:|
| Memory follows flight | 93.29% | 90.78% |
| Frozen memory, hidden irrational phase in the long-distance limit | 36.04% | 85.30% |

A shared unknown time preserves relative phases between strings of the same weight. Independent unknown times destroy those coherences. Knowing the collection rate says little about what can actually be recovered.

## Limits and a way to challenge the result

A controlled device can compare the same three count frequencies under matched and frozen storage. For the balanced launch, one qubit flipping phase by half a turn every tick predicts a conditional score of one with matched storage and at most two thirds with frozen storage and no timing channel. A reproducible excess over the latter after excluding tag leakage and calibration error would challenge the stated apparatus model. This is a proposed test, with no physical data here.

The model assumes quantum evolution, a discrete step, a line or specified ring, a particular first-meeting detector and fixed access rules. The clock theorem also assumes stationary links, a fixed writing operation and a fixed storage update. Position-dependent transport is allowed in the traffic tests. The results impose no universal speed, time dilation, particle spectrum or law of gravity. A clock could even do nothing at all. The next question is what an actual moving clock would read if its internal motion affected propagation.

[Lean source](Record.lean) · [Dependency report](Record-log.txt) · [Verification scope and attribution](Checks.md)
