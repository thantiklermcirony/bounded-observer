# What survives a return?

**Daniel John Murray · R475 · 31 December 2026 · Local research draft**

[Plain-language guide](../Where-we-stand-R475.md) · [Interactive experiment](Compare.html) · [All 24 studies](../R452-R475.md)

We keep the three-state interaction in [R474](../Draft-R474/Main.md) and change the initial state. The carrier can return to the incident side with the source and mirror restored while a record survives in the phase between two configurations.

| Question | Where to look |
|---|---|
| How can two cells hold an answer that neither reveals alone? | [Main paper](Main.md) and [interactive comparison](Compare.html) |
| Is there an exact frequency that changes the detector phase? | [One-cell reflection](Root.md), with a certified root and bandwidth estimates |
| Will it work on a finite ring, and can we read it repeatedly? | [Finite certificate](Finite.md), with the two 257-tick windows |
| How close can two separate detectors get to two perfect records? | [Serial reflection bound](Order.md), including a saturating example |
| What does that bound imply for a single signed cell in front? | [Single-site cost](Local.md) |

The finite pair starts entangled. Two independent detectors in the serial theorem start in a product state. The finite examples have a prepared pulse and a chosen reading interval. The serial result assumes lossless one-channel reflection at a given frequency. The proofs distinguish these settings.

## Replay

Use the prepared [R452 Lean environment](../Draft-R452/README.md) with Python 3.11.9 and NumPy 2.3.3. Keep the folders together. The first command checks digests, local links and saved Lean axiom reports. The second replays all five calculations and rebuilds both Lean files with warnings as errors. Floating-point transcripts can be sensitive to library versions. Open the interactive page locally in a browser.

~~~text
python -B verify.py
python -B verify.py --numeric --lean PATH_TO_PREPARED_FORMAL
~~~

[Verifier](verify.py) · [Manifest](SHA256SUMS.txt) · [Rebuild record](../R475-replay.txt)

| Source | Check |
|---|---|
| [Repeat.lean](Repeat.lean) | [10 statements](Repeat-log.txt) including preservation of the projected overlap through a sequence of reads |
| [Relation.lean](Relation.lean) | [18 statements](Relation-log.txt) on sign labels, coupling, decision bounds and scalar consequences of the serial inequality |
| [root.py](root.py) | [Integer and rational enclosures](root.txt) for the one-cell stationary device |
| [prepare.py](prepare.py) | Shared generation of exact integer initial packets |
| [finite.py](finite.py) | [Integer time evolution](finite.txt) with error, overflow and discarded-mass bounds |
| [direct.py](direct.py) | [Full physical simulations](direct.txt) including off-diagonal terms, both seams and the lone intervening flip |
| [access.py](access.py) | [Floating-point diagnostics](access.txt) for missing cells, repeated reads and the central tick of the large ring |
| [order.py](order.py) | [Tests](order.txt) of the product-state bound, its optimum and five-site construction |

Lean covers selected steps. The transfer and operator arguments and correspondence between the integer calculations and the physical model are written proofs. The controls that prepare and read the apparatus are supplied. The examples are synthetic and have no laboratory validation.
