# A mark in the field

**Daniel John Murray · R474 · Local research draft · 31 December 2026**

[Plain-language guide](../Where-we-stand-R474.md) · [Interactive experiment](Record.html) · [All 23 studies](../R452-R474.md)

Can the material that sets the motion of a wave also record the result of its passage? After preparing the system, we repeat one unitary step. No reader chooses the intervening operations.

| Where to start | Result and boundary |
|---|---|
| [The device](Main.md) | A three-state field on a ring carries five correlated indications of a single input. A doubled ring describes the full motion from the chosen launch. Retracing a crossing erases its mark. |
| [The first echo](Echo.md) | The earliest return of information to a point in a prescribed field can be exceedingly weak. |
| [Transmission](Resonance.md) | An arrangement of signed cells gives an exact transmitting frequency for one input and exponentially decreasing transmission for the other. Small changes of frequency can spoil it. |
| [Finite probabilities](Finite.md) | Integer calculations and an error bound certify both read windows. The 7,180-site ring gives joint success above 97% at any one of 513 ticks. |
| [A second design](Strip.md) | One stationary bit distinguishes the two specified R473 profiles above 99.3% on a line with periodic boundary conditions. A three-dimensional version has a weaker bound and an extended detector. |

Open [Record.html](Record.html) offline to change the input and explore the frequency response. The finite bounds are precomputed. The two designs have different preparations, fields and readouts. In the first the source can change. In the second the source is fixed and the bit has a specially chosen location. Neither device establishes permanent storage.

For the context, see [the finite record problem](../Draft-R452/README.md), [the four exchanges](../Draft-R472/Walk.md) and [the controlled reader](../Draft-R473/Local.md). The tick, geometry, signed starting pattern and calibrated packet are supplied. These are results about explicit models.

## Reproduce the study

Keep the review folders together. From this directory the first command checks the file digests, links and recorded Lean reports. The second replays all six calculations and compiles both Lean sources with warnings as errors. Use Python 3.11.9, NumPy 2.3.3 and the prepared [R452 Lean environment](../Draft-R452/README.md). The floating-point transcripts may depend on library versions.

~~~text
python -B verify.py
python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL
~~~

[Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Rebuild record](../R474-replay.txt)

| Source | What the check covers |
|---|---|
| [Memory.lean](Memory.lean) | [14 statements](Memory-log.txt) about the signs, inverse steps, seam, readout and erasure |
| [Mirror.lean](Mirror.lean) | [16 statements](Mirror-log.txt) about matrix cancellation, transmission and error bounds |
| [echo.py](echo.py) | [14 point returns](echo.txt) with two kinds of phase difference |
| [direct.py](direct.py) | [Full state comparisons](direct.txt) for both small devices |
| [chain.py](chain.py) | [Depth, incident frequency and spin tests](chain.txt) |
| [strip.py](strip.py) | [Integer interval bounds](strip.txt) for both spin sectors |
| [prepare.py](prepare.py) | Shared integer input generator for the two finite calculations below |
| [finite.py](finite.py) | [One-bit readout](finite.txt) for two equal-cost profiles |
| [packet.py](packet.py) | [Five-cell readout](packet.txt) for two signs and two packet widths |

Lean covers selected steps. The operator arguments, scattering analysis and connection between the integer programs and the unitary evolution are written proofs for review. No laboratory data enter the study.
