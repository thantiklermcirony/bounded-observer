# R288 · What one qubit can remember

27 December 2026 UTC · Daniel John Murray’s Bounded Observer programme · Local research edition

[Interactive comparison](index.html) · [Main theorem](Boundary.md) · [Blind test design](Calibration.md) · [Evidence and replay](Checks.md)

Two devices respond identically to the signal normally used to study them. Each can remember the past. Can a finite observer still tell which one is present?

**Yes, if the observer can intervene in the right way.** In a specific five-level example, one retained control qubit distinguishes the alternatives with certainty after 315 ideal contacts. No strategy can do so sooner. At 315 contacts fresh probes, even with classical feedback, succeed at most 54.43% of the time for equally likely devices.

## Three results with different assumptions

| Question | Result | Where to look |
|---|---|---|
| How much can a single input-output relation tell us? | Two candidate input questions predict one output bit. Their angle and the permitted mismatch determine an exact worst-case decision limit up to the first perfect decision. Hidden memory may change throughout. | [Boundary proof](Boundary.md) |
| Can we attain the limit with real resource accounting? | For one specified phase fault, 315 contacts are necessary and sufficient at every positive ladder width. At width four or above one retained control qubit suffices. | [Decision](Decision.md) · [Full circuit](echo.py) · [Smaller widths](Split.md) |
| How much of a device can a short test certify? | For the five-level reflection a test on two adjacent input-output pairs fixes all finite responses at zero population failure under stationarity and causality. One pair is insufficient. Error grows with the number of future contacts. | [Process proof](Intervention.md) · [Length reduction](Length.md) |

The [original larger reader](Reader.md) keeps 50 logical dimensions at width four. Its construction still matters because it allows a different final intervention. The [short proposed experiment](Calibration.md) includes calibration and 100 blind decisions. No hardware data have been collected.

## What the programme gains

R287 concerned what a stationary device emits when left to a prescribed input. R288 lets a finite observer send something back. A measurable relation between two binary questions can replace a specification of the hidden machinery for one decision task. When the permitted errors erase the angular separation, the very same process can satisfy both descriptions. This supplies an explicit obstruction as well as a construction.

The work assumes the quantum formalism, ordered contacts and control of a declared interface. The 315-contact example also assumes known alternatives and stable phases. The calibration theorem has a different scope from identification of a whole process. Its sharp error formula does not transfer automatically. Full process estimates remain numerically conservative. No spacetime geometry, particle content, subjective experience or universal dynamics follow from these results alone.

The arguments are paper proofs with selected formal steps and computations. [Lean](Record.lean) checks 35 statements. [See exactly which claims were tested](Checks.md). No external review or experimental confirmation is implied.